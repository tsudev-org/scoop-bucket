# STATE.md - Trạng thái project `scoop-bucket`

> Agent đọc file này ở đầu mỗi phiên và cập nhật ở cuối mỗi phiên.
> Quy trình: `.standards/docs/AGENT_PROTOCOL.md`. Kế hoạch: `docs/PLAN.md`.

## Hàng đợi task (làm từ trên xuống)

- [ ] Phase TM9: gộp PR chính, kiểm excavator xanh (docs/PLAN.md)
- [ ] 👤 [OWNER] Phase TM9b: duyệt PR workflow/NOTICE/TRADEMARKS (cổng `Bảo vệ bản quyền`, tài khoản `nguyentrangtinhsu`)
- [ ] Phase TM9c: chờ `contact.tsumind.com`, `sound.tsumind.com`

## Đang thực hiện

| Task | Agent | Bắt đầu |
| --- | --- | --- |
| Phase TM9 | scoop-bucket-c5 | 18:32 04/12/2026 |

## Đã hoàn thành (mới nhất trên cùng)

- 04/12/2026 - Đồng bộ bộ quy ước v13.28.0; đổi tên gói sang TsuMIND (HD-0007, DP-0006); thêm `tsutmylink` (HD-0004);
  thêm `.gitignore`, `logs/LOCKS.md`, `docs/PLAN.md`, `allowlist-legacy.txt`; commit `logs/handover/` (phiếu CT0).

## Quyết định quan trọng

- 04/12/2026 - Đổi tên gói thẳng, xoá manifest tên cũ (không giữ cầu nối): NAMING_CONVENTION.md mục 21.1 (chưa có người
  dùng thật) thắng PACKAGING.md mục 2.2 mà phiếu DP-0006 dẫn.
- 04/12/2026 - Dòng có chữ `trademark`/`Copyright` và `.github/workflows/` chỉ đổi qua PR riêng chờ chủ sở hữu (cổng
  `Bảo vệ bản quyền` không phân biệt hoa/thường, chặn cả dòng liên kết `TRADEMARKS.md`).

## Sự cố bảo mật

- (chưa có)
