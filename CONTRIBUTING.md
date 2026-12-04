# Đóng góp cho `tsumind-org/scoop-bucket`

Cảm ơn bạn quan tâm. Repo này là Scoop bucket của các app/tool TsuMIND: manifest trong `bucket/`, danh mục máy đọc
`catalog.json` và công cụ trong `tools/`.

## Báo lỗi, đề xuất

- **Lỗi cài đặt/cập nhật gói** (sai mã băm, sai URL, gói không cài được, `checkver` hỏng): mở Issue bằng mẫu
  [Báo lỗi](https://github.com/tsumind-org/scoop-bucket/issues/new/choose). Ghi tên gói, phiên bản, lệnh đã chạy và thông báo lỗi.
- **Lỗi của chính ứng dụng**: báo ở repo của sản phẩm đó (liên kết trong `README.md`).
- **Lỗ hổng bảo mật**: KHÔNG mở Issue công khai, làm theo [`SECURITY.md`](SECURITY.md).
- **Đề xuất** (thêm gói, đổi cách hoạt động): mở Issue mô tả nhu cầu trước khi gửi PR lớn.

Người bảo trì đọc mọi Issue và phản hồi trong vài ngày làm việc.

## Gửi thay đổi (pull request)

1. Tạo nhánh từ `main`, mỗi PR một việc.
2. Manifest mới/sửa theo quy ước đóng gói
   [`PACKAGING.md`](https://github.com/tsumind-org/tsumind-standards/blob/main/docs/PACKAGING.md): ghim SHA-256 lấy từ
   `SHA256SUMS` của Release sản phẩm (không chép tay), có `checkver` + `autoupdate`.
3. Sinh lại danh mục: `python3 tools/catalog.py` (CI từ chối nếu `catalog.json` lệch `bucket/`).
4. Chạy test trên máy: `python3 tools/catalog.py --check` và `python3 -m unittest discover -s tools -p 'test_*.py'`.
5. Commit theo dạng `type(scope): mô tả`; mở PR vào `main`.

### Điều kiện để PR được nhận

- Mọi check CI xanh: `catalog.json` khớp `bucket/`, test Python, kiểm tên, **cài thử thật mọi gói trên Windows**, CodeQL.
- **Chính sách test**: thay đổi hành vi của `tools/` hoặc của bước lọc dữ liệu trong excavator PHẢI kèm ca test trong cùng PR;
  sửa lỗi PHẢI kèm test hồi quy tái hiện lỗi đó.
- Có ít nhất một phê duyệt của người bảo trì. PR chạm `LICENSE`, `NOTICE`, `.github/workflows/` hoặc cấu hình cổng bản quyền cần chủ
  sở hữu phê duyệt (check `Bảo vệ bản quyền`, xem `AGENTS.md`).

## English

**Reporting bugs.** Package installation or update problems (wrong hash, broken URL, failing `checkver`) go to
[GitHub Issues](https://github.com/tsumind-org/scoop-bucket/issues/new/choose) using the bug report form; reports in English or
Vietnamese are welcome. Bugs in an application itself belong in that product's repository. Security issues: see
[`SECURITY.md`](SECURITY.md), never a public issue.

**Contributing.** Branch from `main`, one change per pull request. Manifests follow the TsuMIND packaging rules (SHA-256 taken from
the product release's `SHA256SUMS`, `checkver` and `autoupdate` present). Regenerate the catalog with `python3 tools/catalog.py` and run
`python3 -m unittest discover -s tools -p 'test_*.py'` before pushing.

**Acceptance requirements.** All CI checks green (catalog in sync, Python tests, naming check, real install test of every package on
Windows, CodeQL); **test policy**: any behaviour change in `tools/` or in the excavator's input filtering MUST come with a test in the
same pull request, and every bug fix MUST add a regression test; at least one maintainer approval. Changes to `LICENSE`, `NOTICE`,
workflows or the license protection gate configuration need the owner's approval.
