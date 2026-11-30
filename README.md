# Scoop bucket chính thức của tsudev

Cài các app/tool [tsudev](https://tsudev.com) trên Windows bằng [Scoop](https://scoop.sh) - không cần quyền quản trị.

```powershell
scoop bucket add tsudev https://github.com/tsumind-org/scoop-bucket
scoop install tsudev/tsudev-trafficmonitor
```

| Gói | Sản phẩm | Lệnh |
| --- | --- | --- |
| `tsudev-trafficmonitor` | [tsudev-trafficmonitor](https://trafficmonitor.tsudev.com) - tốc độ mạng, CPU, RAM trên thanh tác vụ (x64, x86, ARM64) | `scoop install tsudev/tsudev-trafficmonitor` |
| `tsudev-files` | [tsudev Files](https://files.tsudev.com) - chuyển đổi tệp ngoại tuyến 260+ định dạng (lệnh `tsudev-files`) | `scoop install tsudev/tsudev-files` |
| `tsuswico` | [Tsu Swico](https://swico.tsudev.com) - kiểm tra bản quyền Windows/Office, cấu hình máy (lệnh `tsuswico`, `swico`; tên cũ `tsudev-swico` vẫn cập nhật, nên chuyển) | `scoop install tsudev/tsuswico` |
| `tsucwico` | [Tsu Cwico](https://cwico.tsudev.com) - rà quét và gỡ bỏ phần mềm Windows chuyên sâu, bản dòng lệnh (lệnh `cwico`) | `scoop install tsudev/tsucwico` |
| `tsucontact` | [Tsu Contact](https://contact.tsudev.com) - chuyển danh bạ CSV sang vCard (.vcf), ngoại tuyến (lệnh `tsucontact`; tên cũ `tsudev-contact` vẫn cập nhật, nên chuyển) | `scoop install tsudev/tsucontact` |
| `lotus-share` | [Lotus Share](https://lotus.tsudev.com) - gửi tệp trong mạng nội bộ, không cần Internet (tên cũ `tsudev-lotus` vẫn cập nhật, nên chuyển) | `scoop install tsudev/lotus-share` |

Cập nhật: `scoop update *`. Gỡ: `scoop uninstall <gói>`.

## Danh mục máy đọc

[`catalog.json`](catalog.json) (schema 1, cùng dạng `https://pkg.tsudev.com/catalog.json`) liệt kê mọi gói trong
bucket: phiên bản, kiến trúc, lệnh, gói thay thế khi đổi tên (`replacedBy`), lệnh cài. Website `*.tsudev.com` và
`install.ps1` của tsudev.com đọc tệp này lúc build qua
`https://raw.githubusercontent.com/tsumind-org/scoop-bucket/main/catalog.json`. Sinh bằng `python3 tools/catalog.py`;
CI từ chối nếu tệp cũ, `excavator` sinh lại cùng commit cập nhật manifest.

## Bảo mật

- Mọi manifest ghim **SHA-256** của tệp tải về. Mã băm lấy từ `SHA256SUMS` của chính Release trên `tsumind-org`,
  không chép tay; Scoop từ chối cài nếu tệp không khớp.
- Workflow `excavator` kiểm Release mới mỗi 6 giờ, **cài thử thật** trên Windows trước khi cập nhật manifest.
- Quy ước đóng gói: [`tsudev-standards/docs/PACKAGING.md`](https://github.com/tsumind-org/tsumind-standards/blob/main/docs/PACKAGING.md).
- Báo lỗ hổng: theo `SECURITY.md` của repo sản phẩm tương ứng, không mở Issue công khai.

## Giấy phép

Repo này (manifest, `catalog.json`, công cụ): [Apache-2.0](LICENSE). Bản phân phối lại phải giữ `NOTICE` (điều 4(d)).
Mỗi ứng dụng giữ giấy phép của sản phẩm gốc. Tên và logo tsudev là nhãn hiệu, không nằm trong giấy phép: xem
[TRADEMARKS.md](https://github.com/tsumind-org/tsumind/blob/main/TRADEMARKS.md). PR chạm `LICENSE`, `NOTICE` hoặc xoá dòng
bản quyền cần chủ sở hữu phê duyệt (check `Bảo vệ bản quyền`, xem `AGENTS.md`).
