# Labs — Site Reliability Engineering cho dịch vụ AI

Bộ lab thực hành cho buổi **Ngày 25 — Site Reliability Engineering cho dịch vụ AI**. Mỗi lab là một ví dụ minh họa một nhóm kỹ thuật giúp agent AI chạy ổn định ở production: cấu hình 12-factor, health probe, graceful shutdown, retry có jitter, API gateway, horizontal scale, tracing, log có cấu trúc và che PII.

Mọi ví dụ dùng **mock LLM** (`utils/mock_llm.py`), nên **không cần API key LLM thật**. Riêng lab `langfuse/` cần key của Langfuse.

> **Bài cá nhân · K5 · Track 2 · Day25. Hạn nộp:** 23:59 GMT+7 ngày học Day25 theo lịch lớp/LMS. Thông tin đặt tên và nộp bài ở [SUBMISSION.md](SUBMISSION.md); cách chấm ở [RUBRIC.md](RUBRIC.md).

---

## Cấu trúc repo

```
.
├── localhost-vs-production/   # 12-factor: develop/ (anti-pattern) vs production/ (chuẩn)
├── scaling-reliability/       # Health/readiness, graceful shutdown, stateless + Redis + Nginx
├── api-gateway/               # API key → JWT, rate limiting, cost guard
├── opentelemetry/             # Tracing với OpenTelemetry + Jaeger
├── langfuse/                  # LLM tracing với Langfuse (@observe)
├── jitter.py                  # Retry với exponential backoff + full jitter
├── structured-logs.py         # Log JSON với structlog + correlation_id (contextvars)
├── pii-scrubbing.py           # Che PII: regex + Microsoft Presidio
├── utils/mock_llm.py          # Mock LLM dùng chung (mỗi lab có bản sao trong utils/ riêng)
├── guide/index.html           # Hướng dẫn trực quan chạy offline
├── RULES.md · RUBRIC.md       # Quy định làm bài và rubric 100 điểm
├── SUBMISSION.md              # Tên repo, deadline và checklist nộp
├── report/individual/         # Mẫu báo cáo cá nhân
├── tests/                     # Regression và kiểm tra tài liệu offline
├── verify_frozen.py           # Verifier hash bằng standard library
└── FROZEN.sha256              # Hash source, docs, tests và guide
```

## Lab gắn với phần nào của bài giảng

| Phần bài giảng | Lab | Chứng minh điều gì |
|---|---|---|
| 1 · SLIs, SLOs, error budget | `opentelemetry/` | Trace tách latency theo từng bước (tool call, LLM call) để tìm bottleneck |
| 1 · SLIs, SLOs, error budget | `langfuse/`, `pii-scrubbing.py` | Trace metadata model/token/cost đã bỏ nội dung prompt/response; demo PII scrubbing và giới hạn của nó |
| 2 · Resilience | `localhost-vs-production/` | Config từ env, không hardcode secret, có `/health`, `/ready`, log JSON |
| 2 · Resilience | `scaling-reliability/develop/` | Liveness/readiness probe; SIGTERM không làm mất request đang xử lý |
| 2 · Resilience | `jitter.py` | Retry có trần, exponential backoff và full jitter |
| 2 · Resilience | `api-gateway/` | Chặn sớm bằng auth (401), rate limit (429), validation (422), cost guard (402) |
| 3 · Load, chaos, capacity | `scaling-reliability/production/` | Scale ngang 3 instance sau Nginx, session lưu ở Redis |
| 4 · Incident response | `structured-logs.py` | Lần theo một request bằng `correlation_id` khi điều tra sự cố |

---

## Yêu cầu

- **Python 3.10+** (nên dùng Python 3.11 để khớp Docker demo)
- **Docker** và **Docker Compose** — cho `scaling-reliability/production/` và Jaeger (`opentelemetry/`)
- **Tài khoản Langfuse** — chỉ cho `langfuse/`

### Windows PowerShell

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
# Từ root, cài dependency đúng lab trước khi chạy:
pip install -r localhost-vs-production\production\requirements.txt
```

### macOS / Linux

```bash
cd <thu-muc-lab>
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
> Hầu hết các lab chạy ở cổng **8000** — chạy lần lượt từng lab, tắt lab trước rồi mới chạy lab sau. Mở [hướng dẫn HTML offline](guide/index.html) để xem luồng thực hành; kiểm tra hash bằng `python verify_frozen.py`.

---

## Kiểm tra hồi quy

```powershell
py -m compileall -q .
py -m unittest discover -s tests -v
py verify_frozen.py
```

Bộ test tự động khóa lỗi reset daily budget. Lab Docker/Jaeger/Langfuse vẫn cần chạy theo hướng dẫn riêng; test cú pháp không thay thế kiểm tra end-to-end.
## Chạy nhanh từng lab

### 1. `localhost-vs-production/` — 12-factor

```powershell
# Bản kiểu localhost
Set-Location localhost-vs-production\develop
py app.py

# Bản production
Set-Location ..\production
Copy-Item .env.example .env
# App tự nạp .env; giữ ENVIRONMENT=development để dùng mock.
py app.py
Invoke-RestMethod http://localhost:8000/health
Invoke-RestMethod http://localhost:8000/ready
```

Với `ENVIRONMENT=production` mà thiếu `AGENT_API_KEY`, `config.py` sẽ không cho app khởi động (fail fast).

### 2. `scaling-reliability/` — probe, graceful shutdown, horizontal scale

**Bước 1 — health check và graceful shutdown (`develop/`):**

```bash
cd scaling-reliability/develop
python app.py                      # ghi lại PID trong log

# Terminal khác: gửi 2 request (mỗi cái ~3 giây) rồi SIGTERM sau 0.5 giây
curl -s -X POST "http://localhost:8000/ask?question=hello" &
curl -s -X POST "http://localhost:8000/ask?question=hello" &
sleep 0.5 && kill -SIGTERM <PID>
wait
```

Kết quả mong đợi: cả 2 request đều trả `200`, server chỉ tắt sau khi xử lý xong.

**Bước 2 — stateless + Redis + Nginx (`production/`):**

```bash
cd scaling-reliability/production
docker compose up --build --scale agent=3

# Terminal khác
python test_stateless.py
```

Kết quả mong đợi: trường `served_by` đổi giữa các request (instance khác nhau), nhưng history hội thoại vẫn đủ vì session nằm trong Redis.

### 3. `jitter.py` — retry với exponential backoff + full jitter

```bash
python jitter.py
```

Công thức: `backoff = min(max_delay, base_delay × 2^attempt)`, thời gian chờ thực tế là `random(0, backoff)`. Demo chạy 3 tình huống: service sập liên tục (hết lượt retry thì raise), service phục hồi sau 3 lần lỗi, và service chạy bình thường ngay lần đầu.

### 4. `api-gateway/` — auth, rate limit, cost guard

```bash
# Basic: API key
cd api-gateway/develop
AGENT_API_KEY=my-secret-key python app.py
curl -H "X-API-Key: my-secret-key" -X POST -H "Content-Type: application/json" \
     -d '{"question":"hello"}' http://localhost:8000/ask      # 200
curl -X POST -H "Content-Type: application/json" \
     -d '{"question":"hello"}' http://localhost:8000/ask      # 401

# Advanced: JWT + rate limit + cost guard
cd api-gateway/production
python app.py
```

Tài khoản demo: `student / demo123` (10 request/phút) và `teacher / teach456` (100 request/phút). Lấy token qua `POST /auth/token`, rồi gửi 20 request liên tiếp tới `/ask`: từ request thứ 11 trở đi bị chặn với `429`. Lệnh đầy đủ nằm trong `api-gateway/README.md`.

Thứ tự các lớp bảo vệ:

```
Request → Auth (401) → Rate limit (429) → Validation (422) → Cost guard (402) → Agent (200)
```

### 5. `opentelemetry/` — tracing với Jaeger

```bash
docker run -d --name jaeger \
  -e COLLECTOR_OTLP_ENABLED=true \
  -p 16686:16686 -p 4317:4317 -p 4318:4318 \
  jaegertracing/all-in-one:latest

cd opentelemetry
python3 oltp.py
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"query": "Thời tiết Hà Nội thế nào?"}'
```

Mở http://localhost:16686 → chọn service `ai-agent-service` → **Find Traces**. Trace gồm root span `POST /chat`, `tool.execute` và `llm.generate` (gắn thuộc tính `gen_ai.*`).

### 6. `langfuse/` — LLM tracing

Tạo `langfuse/.env`:

```env
LANGFUSE_PUBLIC_KEY="pk-lf-..."
LANGFUSE_SECRET_KEY="sk-lf-..."
LANGFUSE_BASE_URL="https://us.cloud.langfuse.com"
```

```bash
cd langfuse
python3 langfuse-integration.py
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"query": "Thời tiết Hà Nội thế nào?", "user_id": "u_7842"}'
```

Xem trace trên Langfuse: `chat_agent_endpoint` → span `tool_execution` và generation `llm_generation` (model, token).

### 7. `structured-logs.py` — log JSON có correlation_id

```bash
pip install structlog
python structured-logs.py
```

Hai request chạy đồng thời, mỗi dòng log JSON tự mang `correlation_id`, `user_id`, `feature` nhờ `contextvars` — kể cả log trong hàm con.

### 8. `pii-scrubbing.py` — che PII

```bash
pip install presidio-analyzer presidio-anonymizer
python -m spacy download en_core_web_lg   # model NLP mặc định mà Presidio dùng
python pii-scrubbing.py
```

So sánh hai kết quả: chỉ dùng regex sẽ che được email, số điện thoại, CCCD, thẻ tín dụng nhưng bỏ sót tên người; pipeline hybrid (regex + Presidio) bắt được cả tên.

---

## Checklist hoàn thành

- [ ] `/health`, `/ready` trả đúng; SIGTERM không làm rơi request đang xử lý
- [ ] Retry trong `jitter.py` dừng đúng sau `max_attempts`, thời gian chờ có jitter
- [ ] Vượt quota nhận `429`; vượt budget nhận `402`
- [ ] 3 instance sau Nginx, session vẫn liền mạch qua Redis
- [ ] Trace có `tool.execute` và `llm.generate` kèm thuộc tính `gen_ai.*`, không lưu prompt/response thô
- [ ] Log JSON có `correlation_id`, không còn PII hay secret

## Quy định bài nộp

- [Quy định và an toàn](RULES.md)
- [Rubric 100 điểm](RUBRIC.md)
- [Quy cách repo, deadline và nộp bài](SUBMISSION.md)
- [Mẫu báo cáo cá nhân](report/individual/TEMPLATE.md)
- [Hướng dẫn trực quan offline](guide/index.html)
- [Kiểm tra hash FROZEN](FROZEN.sha256)
## Lưu ý về secrets

- File `.env` và `.env.*` đã nằm trong `.gitignore` — **không commit** key thật. Dùng `.env.example` làm mẫu.
- `api-gateway/production/auth.py` chỉ dùng JWT secret mẫu trong development; `ENVIRONMENT=production` sẽ fail-fast nếu `JWT_SECRET` rỗng hoặc còn giá trị mẫu.
- Rate limiter và cost guard trong `api-gateway/` lưu in-memory để dễ demo; khi chạy nhiều instance cần chuyển sang Redis.

## Windows PowerShell notes

Các khối lệnh `bash` ở trên dùng cú pháp macOS/Linux. Trên Windows, dùng `Set-Location` thay `cd`, `py` thay `python3`, và `Invoke-RestMethod` hoặc `curl.exe` thay `curl` alias của PowerShell. Riêng graceful shutdown, nhấn **Ctrl+C** trong cửa sổ server; không dùng `Stop-Process` vì đó là kết thúc cưỡng bức.

Ví dụ chạy API Gateway Basic trong cửa sổ PowerShell:

```powershell
Set-Location api-gateway\develop
$env:AGENT_API_KEY = "my-secret-key"
py app.py
```

Ví dụ gọi API từ cửa sổ khác:

```powershell
$headers = @{ "X-API-Key" = "my-secret-key" }
$body = @{ question = "hello" } | ConvertTo-Json
Invoke-RestMethod -Method Post -Uri http://localhost:8000/ask -Headers $headers -ContentType "application/json" -Body $body
```
