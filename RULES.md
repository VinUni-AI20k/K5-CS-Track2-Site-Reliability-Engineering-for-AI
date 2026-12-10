# Quy định làm bài · Day25 SRE cho dịch vụ AI

## Hình thức

- **Bài cá nhân.** Mỗi học viên fork repo riêng, tự chạy demo và nộp báo cáo bằng repo cá nhân.
- Không nộp chung một repo nhóm; không cần `TEAM.md`.
- Có thể trao đổi cách debug, nhưng bằng chứng và phần giải thích trong báo cáo phải phản ánh công việc của chính học viên.

## Phạm vi và dữ liệu

- Các LLM trong lab là mock. Chỉ lab `langfuse/` gửi trace tới dịch vụ Langfuse; dùng project lớp hoặc tài khoản cá nhân theo hướng dẫn của coach.
- Không commit API key, password, `.env`, token JWT, thông tin đăng nhập Langfuse hoặc dữ liệu thật có PII.
- Dùng dữ liệu giả lập của repo. Không đưa nội dung nhạy cảm vào Jaeger/Langfuse.
- Giữ code mẫu và file có trong `FROZEN.sha256` nguyên trạng. Nếu muốn thử sửa, sao chép bản thử vào `submission/experiments/` và ghi lại thay đổi; không sửa bản nguồn rồi nộp như kết quả gốc.
- Không dùng output mẫu trong README làm bằng chứng của máy mình. Chụp/lưu output do chính bạn chạy.

## Môi trường và an toàn

- Python 3.10 trở lên; khuyến nghị 3.11. Docker Desktop cần bật cho lab Redis/Nginx và Jaeger.
- Langfuse là dịch vụ ngoài và cần key; các lab còn lại chạy bằng mock, không cần key LLM.
- Dùng `FROZEN.sha256` để kiểm tra tính toàn vẹn file hướng dẫn và code mẫu trước khi làm/nộp.