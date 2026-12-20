# Skill trong repo này

## Skill là gì

Trong nghiên cứu này, **skill là một đoạn văn bản tiếng Anh** được chèn vào lời nhắc hệ thống (system prompt) của agent lập trình trước khi agent bắt đầu sửa lỗi. Skill không phải mã, không phải trọng số model, không phải công cụ mới. Agent, model, bài và bộ test giữ nguyên; chỉ đoạn văn bản này thay đổi.

Chỗ chèn nằm trong file cấu hình agent của gskill, `mini.yaml` ở commit 8c7b697 ([nguồn](https://raw.githubusercontent.com/gepa-ai/gepa/8c7b697a71977980afc7537dac0881e784eef99f/src/gepa/gskill/gskill/mini_swe_agent_config/mini.yaml); bản chụp `data/sources/gskill_mini_yaml.json` trên nhánh `sources-snapshots`):

```text
system_template: You are a helpful assistant that can interact with a computer.
  Here are some of the skills you learned while working with similar problems.
  {{ skills }}            <- nội dung skill được chèn vào đây
  ...
instance_template: Please solve this issue: {{task}}
```

- Nhánh **có skill**: `{{ skills }}` được thay bằng nội dung một file `.txt` trong `gskill/`.
- Nhánh **không skill**: `{{ skills }}` được thay bằng chuỗi rỗng.
- Với bài không có mô tả lỗi, `{{task}}` cũng rỗng.

## Ví dụ: skill gskill học được trên Jinja

File: [`gskill/jinja_best_skills.txt`](gskill/jinja_best_skills.txt) (2.675 ký tự, 393 từ). Đây là skill dùng ở thí nghiệm chính. File có 5 mục:

| Mục | Nội dung (tóm tắt; nguyên văn trong file) |
| --- | --- |
| 1. Interaction Format & Hallucinations | Mỗi lượt đúng một khối lệnh bash; không tự bịa kết quả của môi trường. |
| 2. Debugging Unknown Issues (Empty Problem Statements) | Khi bài không có mô tả: "Run `git log -n 5` to identify suspicious recent commits (e.g., "Bug Patch"), then use `git show <commit_hash>` to see what was altered." |
| 3. Testing and Verification | Viết `reproduce.py`; chạy `PYTHONPATH=src python3 -m pytest tests/` sau mỗi lần sửa. |
| 4. Repository-Specific Knowledge (Jinja2) | Lỗi về gấp hằng thường nằm ở `src/jinja2/nodes.py`; cách cài `as_const`, `raise Impossible()`. |
| 5. Code Editing Patterns | Sửa mã bằng script Python thay vì `sed`; xem lại bằng `git diff`. |

Mục 2 là chỗ nghiên cứu quan tâm. Trên SWE-smith, mỗi bài được tạo bằng một commit tên "Bug Patch" chèn lỗi vào mã đúng. Commit đó vẫn còn trong lịch sử git mà agent đọc được. Dòng `git log` trong skill chỉ agent tới đúng commit đó: commit này chứa cả diff của lỗi.

## gskill học skill như thế nào

gskill ([GEPA](https://github.com/gepa-ai/gepa), thư mục `src/gepa/gskill`, commit 8c7b697) được dùng nguyên vẹn, không sửa mã. Vòng học:

1. Bắt đầu từ skill rỗng.
2. Agent (mini-swe-agent 1.17.5, model Gemini 3.1 Flash-Lite) giải 3 bài huấn luyện với skill hiện tại.
3. Model viết skill (Gemini 3.1 Pro) đọc skill và vết chạy của 3 bài, rồi đề xuất bản sửa.
4. Bản sửa được giữ nếu tổng điểm trên 3 bài cao hơn, theo hàm chấm của gskill.
5. Dừng khi hết ngân sách 600 lượt chạy agent, rồi trả về bản tốt nhất (`best_skills.txt`).

Trên Jinja: 606 lượt chạy agent, giữ 9 bản skill. Bài chia theo seed 42: 200 huấn luyện, 50 kiểm định, 100 kiểm tra. Bài kiểm tra không dùng khi học. Không người nào viết dòng nào vào skill. Chi tiết và số liệu: `docs/preregistration_main.md` §25.

## Các thư mục

| Thư mục / file | Là gì | Dùng ở đâu |
| --- | --- | --- |
| `gskill/jinja_best_skills.txt` | Skill gskill học trên Jinja, môi trường gốc (còn lịch sử git) | Thí nghiệm chính (C, C10, 100 bài kiểm tra) |
| `gskill/jinja_no_history.txt` | Bản trên bỏ đúng 1 dòng: dòng `git log` / `git show` của mục 2 | Ablation (§29) |
| `gskill/jinja_clean_best_skills.txt` | Skill học lại trong môi trường một commit (không còn commit "Bug Patch"); không có chữ "git" nào | §30 |
| `gskill/jinja_x1ship_best_skills.txt`, `gskill/jinja_x1lf_best_skills.txt` | Hai lượt học lại: môi trường gốc và môi trường một commit | §47 (ghi chú 47-8) |
| `gskill/bleve_best_skills.txt` | Skill gskill học trên Bleve (Go) | Mở rộng sang repo thứ hai |
| `own/` | Skill viết tay cho giai đoạn thiết kế ban đầu (đối chứng dương, đối chứng âm) | Pilot cũ; không dùng cho kết quả chính |
| `swe_skills_bench/` | Skill của SWE-Skills-Bench (giấy phép MIT, xem `LICENSE`) | Pilot ngoài cũ; không dùng cho kết quả chính |

Mọi skill trong `gskill/` được chép đúng từng byte từ output của gskill. Workflow chấm kiểm lại bằng `cmp` trước khi chạy.
