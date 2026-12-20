# Báo cáo Thực tập 2 (CO5109)

Mã nguồn LaTeX của báo cáo Thực tập 2. Mọi con số là macro trong `numbers.tex`, sinh từ `paper/numbers.tex` của repo.

## Dựng lại

Chạy ở thư mục gốc của repo, tại commit chứa thư mục `report_tt2/` này. So với commit số liệu `84267acfd476bfbb3dddaf673e7c8c5937ffb05c`, commit đó chỉ thêm tài liệu, `report_tt2/`, kiểm tra tự động và tham số `--rev` của `verify_archive.py`; mã và file kết quả dùng để sinh số liệu không đổi. Mọi nhánh được ghim bằng SHA đầy đủ, không dùng tên nhánh (tên nhánh có thể trỏ tới commit khác về sau):

```
git fetch origin trial data-snapshots raw-archive
git worktree add ../trial 97cd0a5c9d69b45b95a978dc872ad91ac6f90e91
mkdir -p rows
git show 718202966d9c167e9e4ed4a4b0fd8a52ee5c048a:data/instances/swesmith_pallets__jinja.jsonl > rows/swesmith_pallets__jinja.jsonl
git show 718202966d9c167e9e4ed4a4b0fd8a52ee5c048a:data/instances/swesmith_blevesearch__bleve.jsonl.gz > rows/swesmith_blevesearch__bleve.jsonl.gz
python scripts/make_numbers.py --trial ../trial --rows rows
python scripts/verify_archive.py --rev 5c33ec3963e37ee991936f7b90d17647f4a4af50
python report_tt2/to_vi_numbers.py paper/numbers.tex report_tt2/numbers.tex
```

Sau đó biên dịch bằng XeLaTeX (`latexmk -xelatex main.tex`), kèm `refs.bib` (chép từ `paper/refs.bib`), cùng hai file của mẫu báo cáo của trường: `hcmut-bigdata.sty` và `images/hcmut-logo.png`.

**Thư mục này không tự chứa hoàn toàn.** Hai file mẫu của trường **không** được commit vì không có giấy phép phân phối lại; người dựng lại PDF phải tự cung cấp hai file này (lấy từ mẫu báo cáo của trường). Mã băm của chúng được ghi trong `MANIFEST.sha256` để đối chiếu.

`to_vi_numbers.py` chỉ đổi dấu chấm thập phân sang dấu phẩy, và đổi `yes`/`no` thành `có`/`không`. Chuỗi phiên bản như `2.4.6` giữ nguyên.

## Kiểm ngày 13/12/2026

- Chạy lại lệnh trên với các SHA đã ghim: `paper/numbers.tex` giống hệt từng byte (SHA-256 `3c6c644e…`), `numbers.tex` của báo cáo cũng giống hệt.
- `verify_archive.py --rev 5c33ec3963e37ee991936f7b90d17647f4a4af50`: 644 lô, 0 chỗ không khớp.
- `MANIFEST.sha256` ghi mã băm của các file nguồn và của PDF đã gửi.

## Sửa sau khi nộp (20/12/2026)

- Bìa của `main.tex`: tên đề tài đổi thành "Rò rỉ lịch sử git trong SWE-smith và skill do gskill tự học", phụ đề "Một nghiên cứu có đối chứng"; tên ban đầu ("Gatekeeper -- Kiểm soát khi đánh giá skill học được của agent lập trình") ghi chữ nhỏ bên dưới. Lý do: tên ban đầu rộng hơn điều đã đo (A173, L97). Thân báo cáo và mọi con số không đổi.
- `MANIFEST.sha256` vẫn ghi bản **đã nộp**: dòng `main.tex` ứng với `main.tex` tại commit `6189edb66664fef08c8149bf41f88597be430444`, và dòng PDF là PDF đã nộp. PDF có bìa mới chưa được dựng: môi trường này không có XeLaTeX và hai file mẫu của trường.
