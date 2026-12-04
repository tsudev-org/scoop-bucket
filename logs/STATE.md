# STATE.md - Trạng thái project `scoop-bucket`

> Agent đọc file này ở đầu mỗi phiên và cập nhật ở cuối mỗi phiên.
> Quy trình: `.standards/docs/AGENT_PROTOCOL.md`. Kế hoạch: `docs/PLAN.md`.

## Hàng đợi task (làm từ trên xuống)

- [ ] 👤 [OWNER] Phase TM9b: duyệt PR workflow/NOTICE/TRADEMARKS (cổng `Bảo vệ bản quyền`, tài khoản `nguyentrangtinhsu`)
      - PR #40 ĐÃ DUYỆT + GỘP 04/12/2026 (workflow, liên kết nhãn hiệu, check-naming CI); chỉ còn `NOTICE` chờ chủ sở hữu quyết
- [ ] Phase TM9d: PR #42 đã gộp; còn kiểm bước `git push` của excavator (checkout v7) ở lượt đầu tiên có bản mới
- [ ] Phase RQ1: cảnh báo Scorecard #1, #6 chờ ruleset ADR-0011 (phiên điều phối); hồ sơ OpenSSF (HH1)
- [ ] Nâng cổng bản quyền theo `.standards/templates/ban-quyen` (phiếu DUY1R) - PR riêng chờ chủ dự án
- [ ] Phase TM9c: chờ `contact.tsumind.com`, `sound.tsumind.com` (04/12/2026 19:15: chưa có DNS)

## Đang thực hiện

| Task | Agent | Bắt đầu |
| --- | --- | --- |

## Đã hoàn thành (mới nhất trên cùng)

- 04/12/2026 - Phiếu LO-0009 xong: PR #48 (chủ sở hữu duyệt) gộp; excavator lọc dữ liệu Release trước khi cài thử.
- 04/12/2026 - Gộp PR #40, #42 (chủ sở hữu duyệt đúng commit đầu nhánh, cổng `Bảo vệ bản quyền` chạy lại đạt); CI `main` và excavator xanh.
- 04/12/2026 - Phase TM9 xong: PR #39 gộp, cài thử 9/9, excavator xanh; phiếu HD-0004, DP-0006 HOÀN THÀNH; HD-0007 chờ PR #40; phiếu WEB-0004 gửi website chính.
- 04/12/2026 - Đồng bộ bộ quy ước v13.28.0; đổi tên gói sang TsuMIND (HD-0007, DP-0006); thêm `tsutmylink` (HD-0004);
  thêm `.gitignore`, `logs/LOCKS.md`, `docs/PLAN.md`, `allowlist-legacy.txt`; commit `logs/handover/` (phiếu CT0).

## Quyết định quan trọng

- 04/12/2026 - Đổi tên gói thẳng, xoá manifest tên cũ (không giữ cầu nối): NAMING_CONVENTION.md mục 21.1 (chưa có người
  dùng thật) thắng PACKAGING.md mục 2.2 mà phiếu DP-0006 dẫn.
- 04/12/2026 - Dòng có chữ `trademark`/`Copyright` và `.github/workflows/` chỉ đổi qua PR riêng chờ chủ sở hữu (cổng
  `Bảo vệ bản quyền` không phân biệt hoa/thường, chặn cả dòng liên kết `TRADEMARKS.md`).

## Sự cố bảo mật

- (chưa có)
