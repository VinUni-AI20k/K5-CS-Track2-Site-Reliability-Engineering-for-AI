# Rubric · Day25 SRE cho dịch vụ AI

**Tổng: 100 điểm chính.** Mỗi tiêu chí cần có bằng chứng do học viên tự chạy và giải thích ngắn trong báo cáo cá nhân. Thiếu key/API ngoài không làm mất điểm Langfuse nếu nộp phần chuẩn bị và minh chứng giới hạn theo mục 6.

| Phần | Điểm | Bằng chứng và tiêu chí đạt |
|---|---:|---|
| 1. Localhost → production / 12-factor | 15 | So sánh develop/production; chỉ ra ít nhất 4 anti-pattern; chứng minh config từ `.env`/environment, fail-fast khi thiếu key trong production, `/health` và `/ready`. |
| 2. Health, graceful shutdown, Redis scale | 20 | `/health` và `/ready` phân biệt đúng; SIGTERM khi request đang chạy; 3 agent sau Nginx; Redis bắt buộc trong Compose; test xác nhận nhiều instance và đủ 10 message history. |
| 3. Retry và full jitter | 10 | Chạy đủ 3 tình huống; giải thích trần retry, exponential cap và khoảng jitter; không retry vô hạn. |
| 4. API Gateway | 15 | Chứng minh API key/JWT, role admin, validation, 429, quota 402; giải thích giới hạn in-memory khi scale và secret phải đổi. |
| 5. OpenTelemetry + Jaeger | 12 | Trace có request root và span tool/LLM; chỉ ra latency; không ghi PII/prompt thô vào trace. |
| 6. Langfuse | 10 | Trace có tool span và generation; giải thích model/usage; che secret; nếu thiếu quyền truy cập dịch vụ thì nộp cấu hình đã che key và mô tả cách xác minh. |
| 7. Structured logs | 8 | Hai request đồng thời có correlation ID tách biệt; log JSON parse được; không ghi nội dung nhạy cảm. |
| 8. PII scrubbing | 10 | So sánh regex và hybrid; chạy ít nhất một ví dụ có email/điện thoại/CCCD giả; ghi rõ giới hạn ngôn ngữ/NER và không khẳng định bộ lọc bắt hết PII. |
| **Tổng** | **100** | |

## Mức đánh giá mỗi phần

- **Đạt đủ:** có output/link/screenshot của lần chạy thật, đúng tiêu chí và giải thích được kết quả.
- **Đạt một phần:** có chạy nhưng thiếu một minh chứng hoặc phần giải thích.
- **Chưa đạt:** chỉ chép output mẫu, không có bằng chứng, hoặc kết luận trái với output.

Rubric không cộng điểm theo việc hoàn thành nhanh. Giảng viên có thể hỏi ngắn về một minh chứng trong repo để xác nhận học viên hiểu số liệu và failure mode.