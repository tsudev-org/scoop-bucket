# PHIẾU HD-0004 - Thêm gói Scoop `tsutmylink` (Tsu Tmy LINK, bản đầu 26.12.0401)

- **Mã phiếu**: HD-0004
- **Từ**: phiên tsutmylink (`agent-tsutmylink`, P8 M8), 04/12/2026 - **Đến**: phiên kế tiếp của `scoop-bucket`
- **Trạng thái**: HOÀN THÀNH
- **Ưu tiên / hạn**: vừa - trước 11/12/2026 (website sản phẩm chỉ in lệnh Scoop khi gói có trong `catalog.json`)
- **AKB**: không

## 1. Bối cảnh

Tsu Tmy LINK (repo `TsuTmyLINK/tsutmylink`, tổ chức khách, Public) công bố bản Windows đầu tiên **`v26.12.0401`** ngày 04/12/2026:
https://github.com/TsuTmyLINK/tsutmylink/releases/tag/v26.12.0401. Chủ dự án duyệt tên gói Scoop **`tsutmylink`** và mã winget
`tsumind.TmyLINK` ngày 04/12/2026. Giấy phép **độc quyền TsuMIND** (`LICENSE` ở gốc repo, không OSI). Tệp Windows **chưa ký
Authenticode** (chi phí 0); kiểm chứng bằng `SHA256SUMS.txt` (ký Sigstore) + `gh attestation verify`.

## 2. Việc cần làm

- [x] Thêm `bucket/tsutmylink.json` từ tệp đính kèm Release `tsutmylink_26.12.0401_scoop.json` (sinh bởi
      `packaging/tools/sinh_manifest.py`, ghim SHA-256 của chính tệp):
  - `version` `26.12.0401`, `homepage` `https://tmylink.tsumind.com`, `bin` `tmylink.exe`, lối tắt `Tsu Tmy LINK`.
  - `64bit.url` `https://github.com/TsuTmyLINK/tsutmylink/releases/download/v26.12.0401/tsutmylink_26.12.0401_windows-x64-portable.zip`,
    `hash` `d554663430d7ebbdfe082f716835de5bc405f6ec7340411c82cac177df5ad123` (trùng dòng trong `SHA256SUMS.txt` của Release).
  - Chỉ **x64** (ADR-0009 mục 2.2.1: Windows 11 ARM chạy bản x64) - không khai `arm64`/`32bit`.
  - Thư mục Release ở GỐC zip (không `extract_dir`). Dữ liệu ở `%APPDATA%\TsuMIND\Tsu Tmy LINK` - ngoài thư mục Scoop ⇒ không cần `persist`.
  - `checkver` theo API `releases/latest` (regex tên tệp portable); `autoupdate.hash` lấy từ `SHA256SUMS.txt` (`$sha256\s+$basename`).
  - Đề xuất: `license` dạng object `{"identifier": "Proprietary", "url": "https://github.com/TsuTmyLINK/tsutmylink/blob/main/LICENSE"}`
    theo quy ước bucket (tệp sinh chỉ ghi chuỗi `Proprietary`) - nếu bucket đã có khuôn khác thì theo bucket.
- [x] Sinh lại `catalog.json` + README (tên hiển thị "Tsu Tmy LINK"); CI/excavator cài thử thật (`scoop install` → chạy → gỡ).
- [x] Điền "Kết quả", nhắn một dòng cho phiên tsutmylink. Khi gói vào `catalog.json`, phiên tsutmylink chạy `npm run kenh:cai` để trang
      Tải về in lệnh `scoop bucket add tsumind https://github.com/tsumind-org/scoop-bucket` + `scoop install tsumind/tsutmylink`.

## 3. Bằng chứng

- Release: https://github.com/TsuTmyLINK/tsutmylink/releases/tag/v26.12.0401 (workflow Phát hành xanh 9/9, run 47175581848).
- Kiểm ngoài CI 04/12/2026: `sha256sum -c SHA256SUMS.txt` 5/5 OK; `gh attestation verify ... --repo TsuTmyLINK/tsutmylink` đạt (signer
  `release.yml@refs/tags/v26.12.0401`).
- Hồ sơ kênh: `docs/certification/winget-scoop.md` mục 3 của repo tsutmylink.

## 4. Bài học rút ra

- Manifest Scoop sinh cùng lúc dựng bản phát hành (ghim SHA-256 từ chính tệp) và đính kèm Release ⇒ bucket chỉ chép, không tính lại băm.
- Repo ở tổ chức khách (`TsuTmyLINK`) vẫn đi chung bucket `tsumind`; `checkver` trỏ đúng tổ chức của repo, không mặc định `tsumind-org`.

## 5. Kết quả

- 04/12/2026, PR #39 (đã gộp): `bucket/tsutmylink.json` chép từ `tsutmylink_26.12.0401_scoop.json` (tệp này khớp `SHA256SUMS.txt`). `license` viết dạng object `Proprietary` + URL; có thêm `notes` về việc chưa ký Authenticode và cách `gh attestation verify`.
- CI `Cai thu that moi goi`: `'tsutmylink' (26.12.0401) was installed successfully!`. Gói đã có trong `catalog.json` (kho `tsumind`) ⇒ phiên tsutmylink chạy `npm run kenh:cai` được rồi.
- Phiên tsutmylink không chạy lúc đóng phiếu, nên chưa nhắn được; phiếu này là nguồn sự thật.
