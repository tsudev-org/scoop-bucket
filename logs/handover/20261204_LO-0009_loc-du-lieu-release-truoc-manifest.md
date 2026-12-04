# PHIẾU LO-0009 - Kiểm việc lọc phiên bản và mã băm của Release trước khi sinh manifest

- **Mã phiếu**: LO-0009
- **Từ**: bộ quy ước `tsumind-standards` - **Đến**: `scoop-bucket`
- **Thời điểm**: 04/12/2026
- **Trạng thái**: ĐANG XỬ LÝ (PR chờ chủ sở hữu duyệt vì chạm workflow)
- **Ưu tiên**: cao (bảo mật chuỗi cung ứng)
- **Căn cứ**: `PACKAGING.md` v1.6.0 mục 4 điểm 2, phiếu `KN-0019`, bản vá mẫu `tsumind-org/homebrew-tap#20`

## 1. Bối cảnh

Công cụ của homebrew-tap từng chèn thẳng `tag_name` của Release vào cask Ruby. Chưa kiểm `scoop-bucket` có lỗi tương tự hay không.

## 2. Việc

- [x] Tìm mọi chỗ chèn phiên bản, tên tệp, URL hoặc mã băm lấy từ Release vào manifest, script hay gói.
- [x] Lọc: phiên bản khớp trọn `[0-9][0-9A-Za-z.-]{0,63}`, mã băm khớp trọn `[0-9a-f]{64}`; sai thì dừng, không ghi. Thêm test ca chèn mã.
- [x] Không có chỗ nào thì ghi rõ đã kiểm tệp nào.

## 3. Kết quả (phiên nhận điền)

- **Không có lỗi chèn mã như homebrew-tap.** Đã kiểm `checkver`/`autoupdate` của cả 9 tệp `bucket/*.json` (regex chỉ nhận ký tự an toàn cho phiên bản, thẻ, tên tệp), `tools/catalog.py`, `.github/workflows/excavator.yml`, `ci.yml`.
- **Đã có từ PR #44**: `tools/catalog.py` dừng khi `version`, `hash`, `url` sai khuôn.
- **Siết thêm**: mã băm khớp trọn `[0-9a-f]{64}` (bỏ nhận chữ hoa, tiền tố `sha256:`); excavator lọc TRƯỚC khi cài thử (trước đây sau); thêm `tools/test_catalog.py` với ca chèn mã, chạy trong CI.
- **Ngày**: 04/12/2026
