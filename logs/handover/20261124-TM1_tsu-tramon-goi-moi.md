# PHIẾU YÊU CẦU - Gói Scoop cho Tsu Tramon (đổi tên tsudev-trafficmonitor)

- **Mã phiếu**: 20261124-TM1
- **Từ**: phiên tsudev-trafficmonitor (tsudev-trafficmonitor-48), 24/11/2026 - **Đến**: phiên kế tiếp của `scoop-bucket`
- **Trạng thái**: MỞ

## 1. Thay đổi phía sản phẩm (24/11/2026)

- Repo `tsudev-org/tsudev-trafficmonitor` → **`tsudev-org/tsutramon`** (tên cũ chuyển hướng; bất khả xâm phạm).
- Thẻ theo khuôn V1: **`v26.11.2401`** (không còn `V*-vn`). Website `https://tramon.tsudev.com`.
- Tệp mới: `tsutramon_<v>_windows-{x64,x86,arm64ec}.zip`; thư mục gốc trong zip **`TsuTramon/`**, exe **`TsuTramon.exe`**.
- Bản 26.11.2401 phát hành KÈM bản sao tên cũ `tsudev-trafficmonitor_26.11.2401_{x64,x86,arm64ec}_Lite.zip` (cùng byte, có
  trong SHA256SUMS.txt) - nhưng nội dung zip ĐÃ là `TsuTramon/TsuTramon.exe`. Từ bản sau sẽ bỏ tên cũ.

## 2. Hiện trạng manifest `bucket/tsudev-trafficmonitor.json`

`checkver.regex` `V([\d.]+)-vn` KHÔNG khớp thẻ `v26.11.2401` ⇒ excavator đứng ở 26.11.1202 (không gãy, nhưng không lên bản
mới). Nếu chỉ sửa regex mà giữ `extract_dir: tsudev-trafficmonitor` + shortcut `tsudev-trafficmonitor.exe` thì cài GÃY.

## 3. Đề xuất (theo mẫu tsudev-contact → tsucontact)

1. Thêm `bucket/tsutramon.json`: `version` 26.11.2401, homepage `https://tramon.tsudev.com`, license Anti-996
   (`https://github.com/tsudev-org/tsutramon/blob/HEAD/LICENSE`), 3 kiến trúc `.../tsutramon/releases/download/v$version/tsutramon_$version_windows-{x64,x86,arm64ec}.zip`,
   `extract_dir: TsuTramon`, `shortcuts: [["TsuTramon.exe","Tsu Tramon"]]`, `persist`/ghi chú như cũ (nếu có),
   checkver `https://api.github.com/repos/tsudev-org/tsutramon/releases/latest` regex `v([\d.]+)`, hash `$baseurl/SHA256SUMS.txt`
   (kèm `regex` theo tên tệp vì SHA256SUMS có nhiều dòng).
   Hash 26.11.2401: x64 `31c5d70c69a0d3e587f72212ed380beb66ab502523f93fb7a96d08785beec780`,
   x86 `372bc87bffa924175e62f343e94a795bc1ec211bab704c8e4f711904af8b5aa8`,
   arm64ec `44f203c8e0a4c6161cb10aea6bcc65109473ec9e338de7304c5783c3728044aa`.
2. `bucket/tsudev-trafficmonitor.json` thành gói chuyển tiếp: mô tả "[Tên cũ, dùng tsutramon]", `notes` hướng dẫn
   `scoop uninstall tsudev-trafficmonitor; scoop install tsudev/tsutramon`, cùng URL/hash/`extract_dir`/shortcut mới như mục 1
   (giữ tên gói). Người dùng cũ: dữ liệu ở `%AppData%` tự di trú lần chạy đầu (bản app lo).
3. `catalog.json` + README: tên "Tsu Tramon", homepage mới. CI cài thử thật cả hai gói.
4. Lưu ý: tsudev.com `install-scripts.yml` cài thử `tsudev-trafficmonitor` - giữ gói chuyển tiếp chạy được.

## 4. Kết quả xử lý

- (chưa)
