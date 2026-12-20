# Gatekeeper: đánh giá skill học tự động khi benchmark để lộ thông tin về lỗi

[![CI](https://github.com/dinhthithuthuyduphong-bot/gatekeeper/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/dinhthithuthuyduphong-bot/gatekeeper/actions/workflows/ci.yml)

Nghiên cứu **đánh giá skill học tự động của agent lập trình khi benchmark vô tình để lộ thông tin về lỗi**.

## Skill là gì (đọc trước)

Skill là **một đoạn văn bản** được chèn vào lời nhắc hệ thống của agent trước khi agent sửa lỗi. Công cụ gskill (GEPA, commit 8c7b697, dùng nguyên vẹn) tự viết đoạn văn bản này qua nhiều vòng thử và sửa.

- **Ví dụ thật:** [`docs/skills/gskill/jinja_best_skills.txt`](docs/skills/gskill/jinja_best_skills.txt), skill gskill học được trên repo Jinja (393 từ, 5 mục).
- **Chèn vào đâu, học thế nào, các file skill khác là gì:** [`docs/skills/README.md`](docs/skills/README.md).
- **Chỉ một nghĩa này được dùng cho kết quả chính.** Các file sau thuộc thiết kế ban đầu và pilot cũ, **không phải** skill của kết quả chính: `configs/skills/*.json` (skill viết tay và đối chứng dùng để thử bộ chấm), `docs/skills/own/`, và lớp `Skill` dạng JSON trong `src/gatekeeper/skill.py`.

## Nghiên cứu hỏi gì

Mỗi bài của SWE-smith được tạo bằng cách chèn lỗi vào mã đúng qua một commit "Bug Patch", rồi xóa các test dùng để phát hiện lỗi qua commit "Remove F2P Tests". Các commit này vẫn nằm trong lịch sử git mà agent đọc được. Skill học trên Jinja có dòng bảo agent chạy `git log` khi bài không có mô tả lỗi, tức là đọc đúng commit chứa lỗi.

1. **RQ1:** bao nhiêu phần mức cải thiện của skill phụ thuộc vào các commit đó?
2. **RQ2:** sự phụ thuộc đó hình thành như thế nào trong quá trình học?
3. **RQ3:** hiện tượng có lặp lại ở repository, agent và công cụ học khác không?

Cách đo: cùng bài, cùng agent, so hai môi trường (lịch sử gốc và một commit) trong cùng một lần chạy; kiểm định bằng e-process đăng ký trước. Báo cáo đầy đủ: `report_tt2/` (nguồn LaTeX). Bản đăng ký trước và mọi ghi chú thực thi: [`docs/preregistration_main.md`](docs/preregistration_main.md).

| File | Dùng để |
| --- | --- |
| [`TODO.md`](TODO.md), mục "★ Tình hình hiện tại" | Trạng thái mới nhất của mọi hướng |
| [`docs/skills/README.md`](docs/skills/README.md) | Skill là gì, ví dụ, các file skill |
| [`docs/preregistration_main.md`](docs/preregistration_main.md) | Thiết kế, quy tắc quyết định, kết quả từng thí nghiệm |
| [`docs/audit_pilot.md`](docs/audit_pilot.md), [`docs/lessons_learned.md`](docs/lessons_learned.md) | Lỗi đã gặp và bài học |

## Thiết kế ban đầu (11/2026, không còn là hướng chính)

Phần dưới mô tả thiết kế ban đầu của repo: một bộ "gatekeeper" chỉ cho skill chạy trên repo đích khi có bằng chứng thống kê. Trong thiết kế này skill có dạng JSON ⟨π, D, I, P, K⟩ (`src/gatekeeper/skill.py`), khác với skill văn bản của gskill ở trên. Mã e-process (`src/gatekeeper/eprocess.py`) vẫn được dùng cho phép kiểm định của nghiên cứu hiện tại; phần còn lại giữ để tái lập lịch sử.

### Cấu trúc repo (thiết kế ban đầu)

```
docs/                       Tài liệu gốc (PDF) + tài liệu dự án
  theory/corrections.md     Lý thuyết đã sửa: Theorem 4′, 7′, Prop. 9, định nghĩa, metric
  baselines.md              Baseline: giữ / loại / cách chạy
  preregistration.md        Bản nháp pre-registration (✅ đề xuất / ❓ cần quyết / ⏳ chờ pilot)
src/gatekeeper/             Code lõi, không cần LLM
  eprocess.py               Betting e-process cho H0: STR(S, s) > -θ, tính trong log-space
  alpha_ledger.py           Sổ phân bổ α: ô (skill, scope), composite, re-admission
  skill.py                  Schema skill ⟨π, D, I, P, K⟩ (JSON)
  scope.py                  Fingerprint repo (D), predicate (I), scope screen
  footprint.py              Footprint K bằng phân tích read/write AST, kiểm tra giao nhau
  admission.py              Algorithm 1, composite, phân bổ trial, retirement, certificate
  loss.py                   Loss chuẩn hoá (F + wR)/(1 + w)
  baselines.py              B1, B2, B8, B9
  runlog.py                 Log trial chạy tiếp được khi lỗi + theo dõi chi phí
  analysis.py               σ_T², σ_S², số trial, power, cluster bootstrap, BH, harm–coverage
  simulate.py               Mô phỏng Monte-Carlo
  composition_example.py    Phản ví dụ chạy được cho Theorem 7
  splits.py                 Split theo repo, đếm task mỗi scope
  paper_checks.py           Tính lại mọi con số trong paper
tests/                      pytest (chạy trong GitHub Actions)
scripts/
  run_simulations.py        → results/simulation.json
  confseq_crosscheck.py     Đối chiếu với confseq
  build_report.py           → report/index.html
  fetch_benchmarks.py       Metadata SWE-bench, Verified, SWE-Gym, SWE-bench-Live, SWE-smith (chạy trong CI)
  check_citations.py        Tra arXiv + DBLP cho mọi trích dẫn (chạy trong CI)
  check_anonymity.py        Quét rò rỉ danh tính trước khi nộp
  make_split.py             Split train/test theo repo → data/splits/
  design_table.py           Số trial theo số ô và θ → results/design_table.json
  power_table.py            Power của endpoint chính → results/endpoint_power.json
  analyze_sskb.py           Pilot ngoài trên SWE-Skills-Bench → results/sskb_analysis.json
  harness_smoke.py          Paired trial gold/empty qua harness SWE-bench chính thức (chạy trong CI)
data/                       Snapshot từ workflow Data snapshots (benchmarks/, splits/, citations.json)
  external/swe-skills-bench/ Dữ liệu paired thật (MIT) dùng làm pilot ngoài, xem SOURCE.md
results/                    Kết quả máy sinh ra (JSON)
report/index.html           Báo cáo HTML (không sửa tay)
.github/workflows/
  ci.yml                    Lint + test + mô phỏng + confseq + report
  data.yml                  Tải metadata benchmark + trích dẫn → nhánh data-snapshots
  harness.yml               SWE-bench harness trên 5 task Verified → nhánh harness-snapshots
```

## Chạy trên máy

Cần Python ≥ 3.10 (khuyến nghị 3.11).

```bash
python -m venv .venv && . .venv/bin/activate
pip install -e ".[dev]"

ruff check . && ruff format --check .            # lint
pytest --cov=gatekeeper --junitxml=results/junit.xml
python scripts/run_simulations.py                 # -> results/simulation.json
python scripts/build_report.py                    # -> report/index.html
```

Đối chiếu với `confseq` (tuỳ chọn): bản PyPI cần thư viện C++ Boost và chỉ build được trên Python ≤ 3.10.

```bash
sudo apt-get install libboost-dev
pip install confseq && python scripts/confseq_crosscheck.py
```

## GitHub Actions

Mỗi lần push hoặc mở PR, workflow `ci.yml` sẽ:

1. **test** (Python 3.11 và 3.12): ruff, pytest với coverage ≥ 80%, mô phỏng đầy đủ (kiểm tra sai loại I ≤ α).
2. **confseq-crosscheck** (Python 3.10 + Boost): đối chiếu quyết định admit với `confseq`.
3. **report**: gom kết quả, sinh `report/index.html`, đính kèm làm artifact `gatekeeper-report` của lần chạy.

CI **không** chạy agent LLM hay hàng nghìn trial Docker: những việc đó chạy trên máy riêng, kết quả JSON commit vào `results/` để CI phân tích.

## Quy trình làm việc

1. Lấy việc tiếp theo trong `TODO.md`, theo thứ tự phase.
2. Làm, push, đọc log GitHub Actions, sửa đến khi xanh.
3. Tick `[x]` trong `TODO.md` và ghi bằng chứng (commit, link log CI, file) vào **Nhật ký tiến độ**.
4. Sinh lại report. Thông báo đã xong, rồi sang việc tiếp theo.

## Benchmark

Task và test chỉ lấy từ benchmark có thật, được công nhận rộng: SWE-bench, SWE-bench Verified, SWE-Gym, SWE-bench-Live, SWE-smith (tập đã công bố), BugsInPy. Test chính thức giữ nguyên. Chi tiết ở `TODO.md`, mục 6.1.

## Người thực hiện

@thuthuy. Tên "Gatekeeper" và mã dự án FSE-2027-13 (proposal P14) là của thiết kế ban đầu.
