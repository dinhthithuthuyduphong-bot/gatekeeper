# Báo cáo Thực tập 1 (CO5107)

Phạm vi: chạy lại gskill trên Jinja, đọc lịch sử Git của 1086 bài SWE-smith, bốn phép so sánh thăm dò trên 100 bài. Phép thử trên 70 bài, C10 và agent khác thuộc báo cáo Thực tập 2 (`report_tt2/`). Quan hệ giữa hai báo cáo được ghi ở mục 1.4 của báo cáo.

## Dựng lại (ở thư mục gốc của repo)

```
python report_tt1/make_extra.py report_tt1/extra.tex
python report_tt2/to_vi_numbers.py paper/numbers.tex report_tt1/numbers.tex
sed -E 's/^( *title = )\{(.*)\},$/\1{{\2}},/' paper/refs.bib > report_tt1/refs.bib
cd report_tt1 && latexmk -xelatex main.tex
```

Logo của trường (`images/BK.png`) không được commit vì không có giấy phép phân phối lại; thiếu file này thì bìa vẫn dựng được, chỉ không có logo.
