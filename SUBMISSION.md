# Nộp bài · Day25 SRE cho dịch vụ AI

## Loại bài và tên repo

**Bài cá nhân · K5 · Track 2 · Day25.** Fork repo đề bài và đặt tên repo cá nhân theo mẫu:

```text
K5-CS-Track2-DAY25-HoVaTen-MSSV-Site-Reliability-Engineering-for-AI
```

Dùng tên không dấu, không khoảng trắng; thay `HoVaTen` bằng họ tên viết liền, `MSSV` bằng mã học viên. Không đổi `Track2`, `DAY25` hoặc phần chủ đề. Ví dụ minh họa: `K5-CS-Track2-DAY25-NguyenVanAn-20241234-Site-Reliability-Engineering-for-AI`.

Báo cáo cá nhân đặt tại `report/individual/MSSV_HoTen.md`, ví dụ `report/individual/20241234_NguyenVanAn.md`. Không đưa MSSV thật vào repo mẫu chung; mỗi học viên tạo file này trong fork cá nhân.

## Deadline (GMT+7)

Hạn nộp là **23:59 GMT+7 ngày học Day25 theo lịch lớp/LMS**. Ngày học lấy từ lịch lớp, không lấy ngày clone hoặc ngày sửa repo. Nếu có thông báo gia hạn hoặc hạn khác từ coach trên LMS, thông báo đó được ưu tiên.

## Sản phẩm cần nộp

```text
<repo-fork>/
  README.md
  RULES.md
  RUBRIC.md
  SUBMISSION.md
  report/individual/MSSV_HoTen.md
  submission/
    evidence/          ảnh/log đã loại bỏ key và PII
    experiments/       bản thử nghiệm nếu có sửa code mẫu
```

Báo cáo phải dẫn tới bằng chứng cho 8 phần trong `RUBRIC.md`, nêu lệnh đã chạy, môi trường/phiên bản, kết quả quan sát, một failure mode và giới hạn của từng demo. Có thể dùng Markdown và ảnh trong `submission/evidence/`; không commit database, log chứa dữ liệu thật hoặc ảnh có token.

## Trước khi nộp

1. Mở `guide/index.html` offline và đọc `RULES.md`.
2. Chạy `python verify_frozen.py`; xử lý nếu có file sai hash.
3. Hoàn thành các demo khả thi; ghi rõ lab nào bị chặn do thiếu Docker/GPU/tài khoản Langfuse.
4. Điền và kiểm tra link trong `report/individual/MSSV_HoTen.md`.
5. Chạy kiểm tra test/cú pháp được nêu trong README; không chép output mẫu làm kết quả cá nhân.
6. Kiểm tra diff/secret, commit và push lên fork; tự nộp link repo trên LMS trước deadline.

Không commit `.env`, `JWT_SECRET`, API key, password, bearer token hoặc dữ liệu PII. `FROZEN.sha256` chỉ xác nhận file nguồn còn nguyên, không chứng minh các bước chạy đã hoàn thành.