# Báo cáo cá nhân · Day25 SRE

- Họ tên:
- MSSV:
- Repo fork:
- Python / OS:
- Docker Engine (nếu dùng):

> Không đưa secret, token, PII hoặc dữ liệu người dùng thật vào báo cáo.

## 1. Localhost → production
- Lệnh và output:
- Anti-pattern đã nhận diện:
- Cấu hình/health đã xác minh:

## 2. Health, graceful shutdown, scale
- Lệnh và output:
- `/health` vs `/ready`:
- Instance IDs và history verification:
- Điều gì xảy ra khi Redis unavailable:

## 3. Retry và jitter
- Ba tình huống:
- Vì sao backoff có trần:

## 4. API Gateway
- API key/JWT, role, 429, 402:
- Giới hạn khi chạy nhiều instance:

## 5. OpenTelemetry + Jaeger
- Link/ảnh trace đã che dữ liệu:
- Bottleneck và span dùng để kết luận:

## 6. Langfuse
- Link/ảnh trace đã che key:
- Nếu không truy cập được, ghi blocker và cách xác minh dự kiến:

## 7. Structured logs
- Hai correlation ID và output JSON:
- Cách kiểm tra không lẫn context:

## 8. PII scrubbing
- Input giả lập và kết quả regex/hybrid:
- Giới hạn ngôn ngữ/model:

## Failure mode và kết luận
- Lỗi/giới hạn đã gặp:
- Bạn sẽ theo dõi tín hiệu nào trước trong production, và vì sao:

## Bằng chứng
- Liệt kê đường dẫn trong `submission/evidence/` và lệnh tạo ra từng bằng chứng.