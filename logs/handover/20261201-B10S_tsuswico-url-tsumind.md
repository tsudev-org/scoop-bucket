# Phiếu B10S - Scoop `tsuswico` + `tsudev-swico`: URL `tsumind-org`, homepage `swico.tsumind.com`

- **Từ**: phiên tsuswico-e1 (repo `tsuswico`, TM7b B10), 01/12/2026
- **Gửi**: phiên điều phối / phiên làm `scoop-bucket` (P8-T04 `TSUMIND_MIGRATION.md`)
- **Căn cứ**: `tsuswico/docs/adr/0004-kenh-cap-nhat-va-goi-tsumind.md` mục 2.4
- **Trạng thái**: MỞ

## 1. Việc cần làm

Trong `bucket/tsuswico.json` VÀ `bucket/tsudev-swico.json` (giữ cả hai, slug `tsuswico` đã đúng D-16 - không đổi tên thêm):

1. `url`, `checkver.url`, `autoupdate.url`: `tsudev-org/tsuswico` → `tsumind-org/tsuswico` (asset và `hash` không đổi).
2. `homepage`: `https://swico.tsudev.com` → `https://swico.tsumind.com` (đã phục vụ, P1-T40 đạt 01/12/2026).
3. `tsudev-swico.json` `notes`: giữ nội dung trỏ sang `tsuswico`; nếu bucket đổi tên (`tsumind-org/scoop-bucket` vẫn
   là tên repo, tên bucket cục bộ `tsudev` trong lệnh hướng dẫn) thì đổi theo quyết định chung của cả hệ.

Ghi chú: mọi manifest khác trong bucket cũng còn `tsudev-org` ⇒ nên làm một PR cho cả hệ, không lẻ từng gói.

## 2. Kiểm chứng

- `scoop checkver` / CI `excavator` đọc được bản mới nhất `v26.11.2201` từ URL mới; hash khớp `SHA256SUMS.txt`.
- Báo lại repo `tsuswico` (`logs/STATE.md`) khi xong.
