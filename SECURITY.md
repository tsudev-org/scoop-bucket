# Chính sách bảo mật - `tsumind-org/scoop-bucket`

## Phạm vi

- **Thuộc repo này**: manifest trong `bucket/` (URL tải, mã băm SHA-256, lệnh cài), `catalog.json`, công cụ `tools/`, workflow
  `excavator` (tự cập nhật manifest). Ví dụ: manifest trỏ tới tệp không phải bản phát hành chính thức, mã băm không khớp, dữ liệu
  Release bị chèn vào manifest.
- **Không thuộc repo này**: lỗ hổng trong chính ứng dụng - báo theo `SECURITY.md` của repo sản phẩm tương ứng (liên kết trong
  `README.md`).

## Cách báo

KHÔNG mở Issue công khai. Dùng báo cáo riêng tư của GitHub:
<https://github.com/tsumind-org/scoop-bucket/security/advisories/new>

Ghi: gói/tệp bị ảnh hưởng, cách tái hiện, tác động bạn thấy.

## Cam kết phản hồi

- Xác nhận đã nhận trong **72 giờ**; đánh giá ban đầu trong **7 ngày**.
- Mức nghiêm trọng/cao (vd. manifest phát tán tệp độc hại): gỡ hoặc sửa manifest ngay khi xác minh, chậm nhất **14 ngày**.
- Sau khi sửa: công bố GitHub Security Advisory và ghi công người báo (nếu đồng ý).

## Biện pháp đang có

- Mọi manifest ghim SHA-256; mã băm lấy từ `SHA256SUMS` của Release sản phẩm, Scoop từ chối cài khi không khớp.
- `excavator` lọc dữ liệu Release trước khi ghi manifest và cài thử thật trên Windows trước khi cập nhật.
- Action ghim SHA, CodeQL, OpenSSF Scorecard, secret scanning + push protection, Dependabot.

## English summary

Report vulnerabilities in this bucket (manifests, hashes, `catalog.json`, `tools/`, the excavator workflow) **privately** through
GitHub private vulnerability reporting: <https://github.com/tsumind-org/scoop-bucket/security/advisories/new>. Do not open a public
issue. Vulnerabilities in an application itself go to that product's repository. We acknowledge reports within 72 hours, give an
initial assessment within 7 days and fix or remove an affected manifest within 14 days for critical/high issues, then publish a
GitHub Security Advisory.
