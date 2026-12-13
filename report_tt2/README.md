# Báo cáo Thực tập 2 (CO5109)

Mã nguồn LaTeX của báo cáo Thực tập 2. Mọi con số là macro trong `numbers.tex`, sinh từ `paper/numbers.tex` của repo.

## Dựng lại

Chạy ở thư mục gốc của repo:

```
git worktree add ../trial origin/trial
mkdir -p rows
git show origin/data-snapshots:data/instances/swesmith_pallets__jinja.jsonl > rows/swesmith_pallets__jinja.jsonl
git show origin/data-snapshots:data/instances/swesmith_blevesearch__bleve.jsonl.gz > rows/swesmith_blevesearch__bleve.jsonl.gz
python scripts/make_numbers.py --trial ../trial --rows rows
python scripts/verify_archive.py
python report_tt2/to_vi_numbers.py paper/numbers.tex report_tt2/numbers.tex
```

Sau đó biên dịch bằng XeLaTeX (`latexmk -xelatex main.tex`), kèm `refs.bib` (chép từ `paper/refs.bib`), cùng hai file của template trường: `hcmut-bigdata.sty` và `images/hcmut-logo.png`.

Hai file template **không** được commit vì không có giấy phép phân phối lại. Mã băm của chúng được ghi trong `MANIFEST.sha256`.

`to_vi_numbers.py` chỉ đổi dấu chấm thập phân sang dấu phẩy, và đổi `yes`/`no` thành `có`/`không`. Chuỗi phiên bản như `2.4.6` giữ nguyên.

## Kiểm ngày 13/12/2026

- Chạy lại lệnh trên tại commit `84267acf`: `paper/numbers.tex` giống hệt từng byte.
- `verify_archive.py`: 644 lô, 0 chỗ không khớp.
- `MANIFEST.sha256` ghi mã băm của các file nguồn và của PDF đã gửi.
