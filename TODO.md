# Gatekeeper (FSE-2027-13) – Review & Todo list

> **Đây là kim chỉ nam của dự án.** Mỗi lần xong một việc: tick `[x]`, ghi ngày + link commit/log vào cột "Bằng chứng" của mục [Nhật ký tiến độ](#nhật-ký-tiến-độ), cập nhật `report/index.html`. Việc nào chưa có bằng chứng (file, log CI, số đo) thì chưa được tick.

> **Quy tắc nghiên cứu bắt buộc (từ 03/11/2026): `docs/research_rules.md`.**
> - R1: mọi đề xuất phải có lý do và nguồn công bố, đã đọc bản gốc.
> - R2: mọi con số và khái niệm phải được chứng minh, nếu không thì thay thế.
> - R3: review mã trước khi thực thi (`docs/review_log.md`).
> - R4: mọi lỗi ghi vào `docs/audit_pilot.md` và `docs/lessons_learned.md`.
> - R5: không đổi quy tắc sau khi thấy dữ liệu.

Ký hiệu người làm: 🤖 = làm được ngay trong repo + GitHub Actions · 👤 = bạn phải tự làm (đọc, họp, quyết định) · 💰 = tốn tiền (API, GPU, máy CPU).

---

## ★ Tình hình hiện tại (cập nhật 13/12/2026)

> **Mục này là điểm vào cho mọi phiên mới.** Hook khởi động phiên in ngày cập nhật của mục này. Mỗi khi một việc dưới đây đổi trạng thái, sửa mục này trong cùng commit, và chép sang nhánh kia (`main` ↔ `claude/gatekeeper-13-research-nxytoh`). Chi tiết từng việc nằm ở file được dẫn; mục này chỉ tóm tắt.

**Đích:** EASE 2027 (tóm tắt 15/01/2027, bài 22/01/2027). **Quy tắc viết bài:** `docs/ease_writing_rules.md` (R-98, 25/11); R-99 (25/11) đã chọn tên bài, figshare + CC-BY 4.0/MIT, khai báo AI trong phương pháp, CCS. **Track:** research track EASE 2027 (@thuthuy 26/11); dự phòng nếu bị từ chối: `docs/plan_fallback_venues.md`. **Gói tái lập:** figshare, link riêng tư đã vào bài (26/11, R-109); `ease_pdf_check.py` PASS. **Trước khi nộp, việc của @thuthuy:** để repo công khai `-gatekeeper-p6` ở chế độ private trong lúc review (R-100, A160); đăng ký tóm tắt trước 15/01/2027 và nộp bài trước 22/01/2027 (AoE). Đóng băng thí nghiệm xác nhận: 01/12/2026 (đề xuất, Q2 chờ @thuthuy). Danh sách sửa bài: `docs/todo_ease_revision.md`.

### Trạng thái 13/12/2026: báo cáo Thực tập 2 sửa theo góp ý của thầy (R-116)

- Nguồn báo cáo ở `report_tt2/` (main.tex, script đổi dấu thập phân, MANIFEST.sha256). Đã sửa ba điểm P1 (đăng ký trước, khoảng bootstrap mô tả, kết quả chưa đạt ngưỡng) và P2 (Hình 1 hai nhánh, định nghĩa D, tái lập, cỡ chữ); 0 USD (A168, L92). Hai vòng phản biện của bạn đọc cùng ngày: tách hai loại bảo đảm (A169, L93); SHA đầy đủ, sửa tiền tố raw-archive, tách Flash khỏi nhóm ngược chiều, preflight [report hashes] (A170, L94). Góp ý vòng hai của thầy: giới hạn của bảng thời gian đăng ký, estimand của C ở Bảng 1, lệnh tái lập ghim SHA và `verify_archive.py --rev` (A171, L95). Thầy cho chốt TT2 sau vòng này.
- Việc còn lại cho paper EASE: rà câu bootstrap và câu về kết quả âm theo L92.

### Trạng thái 04/12/2026: đã sửa theo góp ý của thầy (R-114)

- **Góp ý của thầy 04/12** (bản build từ `0c11f556`): AR01–AR06 đã sửa bằng câu chữ, 0 USD (R-114, A167, L91). Bảng phản hồi từng ý gửi @thuthuy (file Word). Bản mới: commit ghi trong bảng phản hồi.
- **Chờ @thuthuy quyết (có phí hoặc việc của người):** lặp cùng job trên 100 task (power khoảng 0,28, khoảng 6,06 USD; khuyên không chạy); người chấm thứ hai cho nhãn "relied on"; lượt học mới với log chỉ ghi nối; kiểm ngữ nghĩa bản vá. Câu "an author reviewed…" đã sửa theo xác nhận của @thuthuy (R-115, 08/12). Chưa có người chấm thứ hai. Còn chờ: báo lỗi `verify_with_patch`.

### Trạng thái 26/11/2026: bản gửi thầy review đã chốt

- **R-112 (01/12):** rà soát toàn bài tìm chỗ bịa hay sai. Đã sửa manifest của gói (thiếu C10 và C10R) và nhãn Hình 2; bản gửi thầy nên dùng `38d73ff`. Gói tái lập mới phải tải lại lên figshare. **Chờ @thuthuy xác nhận** câu "an author reviewed the registrations, the code and the generated numbers".
- **Bản gửi thầy (trước R-112):** commit `86b3ed6` (R-111; @thuthuy 26/11: "Ok tôi sẽ chốt bản này gửi thầy review"). Gói Overleaf có README dẫn tới commit này. Từ nay sửa bài chỉ theo góp ý của thầy, ghi R-xxx như mọi lượt.
- **Chờ @thuthuy quyết:** có báo lỗi bộ chấm `verify_with_patch` của gskill cho maintainer không, và có ghi một câu về việc này trong bài không (R-111). Hạn: trước 15/01/2027.
- **Trước khi nộp:** dựng lại gói figshare một lần cuối từ bản đã chốt (gói hiện tại ứng với `cc3e64c`; từ đó `make_numbers.py` có thêm 2 macro, R-111), tải lên figshare, rồi kiểm link bằng cửa sổ ẩn danh. Mời thầy làm collaborator của repo private.

### Trạng thái 22/11/2026: mọi thí nghiệm có phí đã xong

| Việc | Kết quả | Ghi chú |
| --- | --- | --- |
| C10R (§44) | A − C: E = 9.028 (ngưỡng 40), bác bỏ | đã vào bài |
| X2′ (§46) | `chroot` 20/34 có skill so với Docker 15–17/34 | 47-8, 47-9; đã vào bài |
| X1′ (§47) | Học lại: gốc có chỉ dẫn lịch sử, một commit không (2/2 so với 0/2 tính cả lượt cũ); +0,54 và +0,25 | 47-8, 47-9; đã vào bài |
| C4′ (§40) | gpt-oss bác bỏ (E = 169,4 ≥ 120); nano E = 86,7; Haiku ngược chiều | `kaggle/preregistration_s40.md` 40-27; đã vào bài |
| §38, A′ | Không model khác hãng nào qua Holm; A′ không bác bỏ | 38-6 đến 38-11; đã vào bài |
| W7 (§45) | **Không bác bỏ:** G ở A 30/31, ở B 11/12, p = 0,485 ("Không tách được rò rỉ với thói quen"). Hậu kiểm: quy tắc nhắc commit gây lỗi ở 23/31 issue A, 0/12 issue B | 45-9, 45-10; đã vào bài |

**Chi đã dùng:** Vertex 29,72 / 35 USD cho X2′ + X1′. Kaggle tháng 11 khoảng 61,9 / 100 USD (C4′ 17,54; W7 pool A 13,26; pool B 5,40).

**Việc tiếp theo:**
1. ~~Sửa LaTeX~~ **Xong 22/11** (@thuthuy: "Chỉnh sửa latex"; R-91): X1′, X2′, C4′, §38/A′, W7 trong `paper/main.tex`; 9 trang kể cả tham khảo.
2. Q2 của §47 (0 USD), `history_audit` của X2′ cho bài.
3. **X3′ (§49) xong 25/11** (ghi chú 49-3): người và máy đồng thuận 104/104 ở Q1–Q3; agent dựa vào diff ở 76/96 trace có diff; đã vào bài. Còn: X4 (người ngoài đọc chứng minh), A4 (gói tái lập), A5 (khai báo AI), G1 (27 ghi chú PDF).

### Tổng hợp thí nghiệm còn lại và chi phí (18/11/2026; lịch sử, đã chạy xong)

**Tiền thật (Vertex): tổng chi mới ≤ 35 USD, cả hai lượt học lại trên Vertex** (@thuthuy 18/11: "oke nâng trần lên 35 đô"; ghi chú 47-3, thay 47-1 và 47-2). Bắt đầu **21/11** (@thuthuy 18/11: "chỉnh kế hoạch, việc làm trên vertex AI sẽ bắt đầu vào ngày 21/11"). Trần 10 USD của project không chặn (@thuthuy 18/11: "Liên quan gì, gg xài nhiêu tính nhiêu"), nên các khâu chạy nối tiếp ngay khi khâu trước xong và qua cảnh báo (ghi chú 47-6); bảng dưới giữ thứ tự, ngày chỉ là muộn nhất:

| Ngày | Việc | Dự kiến (USD) | Trần riêng (USD) |
| --- | --- | --- | --- |
| 21/11 | §46 X2′ (hai nhánh, 34 task) + §47 học gốc nửa 1 | 0,862 + 6,364 = 7,226 | 1,863; học 14,50 cả hai nửa |
| 22/11 | §47 học gốc nửa 2 | 5,890 | (trong 14,50) |
| 23/11 | §47 học một commit nửa 1 | 5,138 | 14,50 cả hai nửa |
| 24/11 | §47 học một commit nửa 2 | 5,852 | (trong 14,50) |
| 25/11 | §47 chấm năm nhánh cùng lúc | 7,052 | 10,491 |
| | **Tổng** | **31,158** | chặn cộng dồn 35,00 |

**Cảnh báo rủi ro (ghi chú 47-4):** sau mỗi khâu có phí, `scripts/x1_alerts.py` kiểm A1 lỗi hạ tầng, A2 chạm hạn mức hay thanh toán, A3 thiếu lượt, A4 dự báo chốt chặn sẽ chặn khâu chấm, A5 kết quả Q1 ngoài dự kiến. Có cảnh báo thì chuỗi dừng và Claude hỏi @thuthuy ngay.

**Biên trước khâu chấm hẹp:** khâu chấm cần phần còn lại ≥ 10,491, tức số đã chi trước nó ≤ 24,509; dự kiến 24,106 (biên 0,403 USD). Nếu ba khâu trước tốn hơn dự kiến quá 0,40, chốt chặn dừng trước khâu chấm và Claude báo @thuthuy số còn thiếu.

**Hạn mức Kaggle (miễn phí):**

| Việc | Dự kiến | Trần | Trạng thái |
| --- | --- | --- | --- |
| C4′ (3 agent × 4 nhánh × 136 task = 1.632 lượt) | khoảng 11 USD hạn mức (ước tính thô từ 6 lượt của C6: 0,0052 USD mỗi lượt Haiku; nano khoảng 2,1 lần, oss khoảng 0,85 lần theo giá token ở ghi chú 40-1) | 2,0 mỗi phiên, 12 mỗi agent | Chờ @thuthuy chạy `c4p_cell.py` |
| W7 bước học (XRepoSkill) | cận trên thô 20–23 USD hạn mức | **Chưa duyệt**; xin sau khi đo 3 cặp | Chờ chạy thử 0 USD |
| ~~§48 X1′-LF trên Kaggle~~ | — | — | **Rút lại 18/11** (ghi chú 47-3): lượt học một commit chạy trên Vertex |

**Hạn mức Kaggle tháng 11:** đã dùng khoảng 25,69 USD; trần 100 USD mỗi tháng (@thuthuy 18/11). Dự kiến C4′ 11 + W7 20–23 ≈ 57–60 USD tổng cả tháng; tổng các trần (C4′ 36 + W7 chưa đo) có thể vượt 100; mọi phiên kiểm "đã dùng trong tháng + trần của phiên ≤ 100", việc không vừa thì sang tháng 12.
| Hạn mức tháng 11 | đã dùng khoảng 25,7; cộng hai việc trên tối đa khoảng 60 trên 100 | | |

**0 USD:** X3′ (kiểm toàn bộ 52 trace, cần một người gán nhãn); X4 (một người biết thống kê đọc chứng minh cuối pool); các việc viết bài (để sau).

### Kết quả đã có

| Việc | Kết quả | Chiều với paper | File |
| --- | --- | --- | --- |
| C10 (§43) | A − C bác bỏ: n = 45, E = 76,2; pool 34 task cố định không bác bỏ (E = 26,65), nên câu chữ dùng giả thuyết không hẹp hơn | ủng hộ | `docs/preregistration_main.md` §43 |
| C10R (§44), xác nhận | Pool 70 task cố định, đủ 8 nhánh: E = 9.028 (ngưỡng 40); A có skill 41/70, A không skill 0/70; B − D −0,014; C − D +0,021. Mức tăng đến từ diff trong lịch sử, không từ câu chữ commit | ủng hộ, đã kiểm định | §44, `results/c10r_analysis.json` |
| §38 (5 model viết skill) | Không model khác hãng nào qua Holm (p nhỏ nhất 0,0076 > 0,00625). Model của gskill: 0,94 so với 0,29. Haiku, Grok viết dòng lịch sử bất kể rò rỉ (phép so không có thông tin) | giới hạn phạm vi: cơ chế chỉ nói cho model của gskill | `kaggle/preregistration_s38.md` 38-6 đến 38-9 |
| §38 A′ (đổi tên "Bug Patch") | Không bác bỏ (p = 0,5). 11/18 skill vẫn chỉ tới commit theo tên mới | khớp C10: tên commit không phải nguồn của chỉ dẫn | 38-10, 38-11 |
| C6 (Kaggle, cách ly `chroot`) | Đạt: cổng C5 đạt, 6/6 lượt, exposure 0; Haiku giải 5/6 | điều kiện để chạy C4′ | `kaggle/preregistration_s40.md` 40-9 |
| W5 | Đã sửa câu chữ: skill dùng task SWE-smith; A/A dùng issue thật của SWE-bench và SWE-bench-Live (R-79) | sửa điểm yếu | `docs/feasibility_w5_w7.md` |
| W7-b, lượt Flash một commit (§45) | 34/34 task, Flash giải k = 12 (5 + 7). Ngưỡng k ≥ 5 đạt, nên phép thử chính của W7 sẽ chạy. Có lịch sử, cùng agent giải 31/34 (mô tả, không phải phép thử đã đăng ký) | cùng chiều, mô tả | §45 ghi chú 45-1, 45-2 |

### Đang chờ @thuthuy (chạy trên Kaggle)

1. **C4′: xong 21/11** (`kaggle/preregistration_s40.md` ghi chú 40-27). Phép thử chính, 70 task không mô tả, ngưỡng họ 120: **gpt-oss bác bỏ** (E = 169,4; skill giúp 23 task ở môi trường gốc, 0 ở một commit); nano cùng chiều, E = 86,7, không bác bỏ; Haiku ngược chiều (tự tìm ra rò rỉ). Chi tiết vận hành từng phiên: ghi chú 40-10 → 40-26.
2. **Chạy thử W7: xong 18/11** (pool A: 62 cặp trên 31 issue, mọi bước chạy; ghi chú 45-3). Tiếp theo: **khối đo** (khối 0, `MAX_CHUNKS = 1`, `DRY_RUN = False`) trần 6,10 USD hạn mức (@thuthuy duyệt 18/11). **Khối 0 xong 19/11** (ghi chú 45-4): 0,5585 USD, 14 lệnh gọi, 5 ứng viên; dự kiến discover pool A 11,54, pool B khoảng 4,47 USD. A147: bước kiểm trần thay bằng kiểm từng lệnh gọi. Bước đo thứ hai xong 19/11 (ghi chú 45-5): cộng dồn 1,8444 USD; 15 ứng viên trên 9 cặp. **Trần bước học đã duyệt 19/11: pool A 14,640, pool B 6,376 (dự kiến 18,12).** **Pool A xong 21/11** (ghi chú 45-9): 13,26 USD; quy tắc đọc lịch sử ở 30/31 issue; 5 quy tắc qua judge nhắc git log/show, lift khoảng 0,93–0,96, không quy tắc nào bị bước kiểm n-gram của XRepoSkill bắt. **Chờ pool B** (ô `w7_learn_B_cell.py`, notebook mới, không input): phép thử chính bác bỏ nếu pool B có ≤ 8/12 issue có quy tắc đọc lịch sử. Bước học đầy đủ chạy sau C4′.

### Việc tiếp theo của Claude, theo thứ tự

> **Thứ tự từ 18/11** (@thuthuy: việc viết bài để sau; ưu tiên điểm yếu thực nghiệm và lý thuyết). Đối chiếu đầy đủ với review và CFP: `docs/plan_vs_review.md`.

**Bậc 1, thực nghiệm (làm trước):**
1. C4′: phân tích theo `kaggle/preregistration_s40.md` (40-5, 40-8) khi có dữ liệu.
2. **X2′ và X1′ trên Vertex: xong 21/11** (ghi chú 47-8, 47-9; 29,72 / 35 USD). Học lại: môi trường gốc lại có chỉ dẫn đọc lịch sử, mức tăng +0,54 (67 so với 13), 22/34 task không mô tả; môi trường một commit lại không có, mức tăng +0,25, 0/34 task không mô tả; skill một commit ở môi trường gốc 0/34. X2′: chroot ngang hoặc hơn Docker (20 so với 15–17 có skill).

**Bậc 2:**
4. **X3′, kiểm định bộ theo dõi trace** bằng nhãn độc lập (ghi chú trang 8 của PDF); tìm nguồn cho cỡ mẫu và chỉ số đồng thuận, rồi đăng ký.
5. W7: khi có kết quả chạy thử, kiểm từng bước, đếm cặp, đo một khối 3 cặp, rồi xin trần bước học. Bước học chỉ chạy nếu còn hạn mức sau bậc 1 (Q10). Phân tích theo §45.
6. 👤 Nhờ người biết thống kê đọc chứng minh cuối pool.

**Bậc 3, viết bài (làm sau):**
7. ~~Đưa §38, A′, C4′, W7 vào bài~~ **Xong 22/11** (R-91; X1′, X2′ cũng vào). §39 chưa đưa vào.
8. D10, A5 (khai báo AI), G1 (27 ghi chú PDF), G4, các ghi chú về hình và bảng.
9. Gói tái lập ẩn danh (A4) và dựng lại trên máy sạch (F4): làm sau, nhưng bắt buộc trước khi nộp.

### Quyết định đang chờ @thuthuy

- **Q8, Q9: đã quyết 18/11, sửa cùng ngày:** Vertex ≤ 35 USD với cả hai lượt học trên Vertex (ghi chú 47-3), Kaggle ≤ 100 USD mỗi tháng. Trần 10 USD của project không chặn (@thuthuy 18/11: "Liên quan gì, gg xài nhiêu tính nhiêu"; ghi chú 47-6). Không còn chờ gì ngoài ngày 21/11.

- Trần hạn mức Kaggle cho bước học W7 (sẽ xin kèm số đo).
- Q1 xác nhận EASE 2027 trong `CLAUDE.md`; Q2 mốc đóng băng; Q3 tên bài (bỏ chữ "Certifying"?); A5 nội dung khai báo AI; A4 đưa gói tái lập ra ngoài (`docs/todo_ease_revision.md` §9).

### Đã chi (để đối chiếu trần)

| Mục | Đã chi | Trần | Nơi |
| --- | --- | --- | --- |
| C10 | 6,01 USD | 10,83 | Vertex (credit Google Developer Program) |
| C10R | 6,81 USD | 12,64 | Vertex |
| W7-b Flash một commit | 3,659 + 3,978 = 7,637 USD | 3,827 + 4,386 | Vertex |
| §38 | 20,06 USD hạn mức (Kaggle báo cộng dồn) | 40 | Kaggle |
| §38 A′ | 1,30 USD hạn mức | 2,1 | Kaggle |
| C6 | 0,0314 USD hạn mức | 0,5 | Kaggle |

Token của W7-b: lượt đầu 14,56 triệu vào (11,57 triệu từ cache), 0,145 triệu ra; lượt sau 15,90 triệu vào (12,35 triệu từ cache), 0,104 triệu ra.

---

## ★ Kế hoạch sau tái định vị (@thuthuy chọn 05/11/2026: "chọn hướng sửa to do list làm tăng sức mạnh paper")

**Định vị:** quản lý vòng đời thư viện skill cho coding agent, với FWER theo từng (skill, scope), bảo đảm cho skill ghép, và so sánh trực tiếp các quy tắc nhận/thu hồi đã công bố trên lần chạy agent thật (`docs/novelty_review.md`, `docs/paper_argument.md`). Ý tưởng lõi anytime-valid đã có ở Qu et al. 2026, nên **không** tuyên bố là "đầu tiên".

### Ưu tiên 1: tăng sức mạnh, miễn phí
- [x] 🤖 **Thu hồi hai bước** (e-SR báo động nhanh → cách ly → e-process xác nhận trên dữ liệu mới, α chia theo 6/(π²k²)): đăng ký §15. **Chỉ kiểm trên plasmode**, không có lần thu hồi trên agent thật (`results/two_stage_retirement.json`, `docs/preregistration_main.md` §15).
- [ ] 🤖 Vì sao agent thất bại cả khi có bản vá đúng (T4). **Đang làm ở §26m:** FAIL_TO_PASS qua nhưng một số PASS_TO_PASS hỏng do môi trường; theo endpoint F, T4 là +0,65 so với +0,55. Đang chấm lại bản vá gốc 3 lần (`results/harness_gold.json`).
- [x] 🤖 **Đóng T4:** admit ở trial 20; +0,55 [0,35; 0,75]; nằm trong vùng dự đoán D-M6; 42,2 triệu token vào, 0,23 triệu token ra; dữ liệu gốc trên `raw-archive` (`docs/preregistration_main.md` §14).
- [ ] 🤖 **Phân tích "agent thất bại vì sao"** trên 344 trajectory nhánh không skill của E2 (thăm dò): tìm kiểu thất bại phổ biến mà một skill **thật** (không phải đối chứng) có thể sửa, kèm δ ước tính. Đây là đòn bẩy lớn nhất về ý nghĩa thực tế.
- [ ] 🤖 **T2:** cài e-detector của Qu et al. để so sánh cách thu hồi một cách công bằng.

### Ưu tiên 2: tăng sức mạnh, tốn tiền (@thuthuy quyết, mỗi mục có ước tính đo được trước)
- [ ] 👤💰 **Model thứ hai:** lặp lại cấu trúc nhiễu, T4 và phép kiểm kiểu E2 (`docs/model_switch_checklist.md`).
- [ ] 👤💰 **Skill thật có δ lớn** (nếu phân tích ở ưu tiên 1 tìm được): đăng ký trước, rồi chứng nhận trên task mới.
- [ ] 👤💰 (tùy chọn) Ô MemGovern bản gốc (khoảng 20 USD, đã duyệt); xreposkill thêm 200 task (khoảng 26 USD).

### Ưu tiên 3: bắt buộc để nộp, miễn phí
- [ ] 🤖 Viết lại paper theo định vị mới: related work dựa trên 15 nguồn đã lưu; threats to validity; thay mọi số "dự kiến" bằng số đo.
- [ ] 🤖 Sửa `refs.bib`, kiểm từng trích dẫn; bảng và hình sinh tự động (`build_report.py`).
- [ ] 🤖 Cập nhật `docs/number_provenance.md` và `docs/glossary.md` cho các số mới.
- [ ] 👤 Nhờ một người biết thống kê đọc phần chứng minh.
- [ ] 🤖 Đóng gói artifact, ẩn danh. 👤 Thu hồi khóa `0cf3193a`.

### Bỏ, kèm lý do (không làm nữa; các mục tương ứng ở §7 coi như đã đóng)
- **Phase 4** (benchmark SkillShift-SE: 25 repo, 52 skill lỗi thời, sinh skill, fault-injection, mutation score): không kham nổi, không cần cho định vị mới.
- **Phase 6** (8 hệ thống trên mọi cặp, B8/B9, phân vùng A/B/C, 6 ablation, đường harm–coverage trên cặp thật): không kham nổi (hơn 540–1.180 USD ở δ = 0,109; bất khả thi ở δ khoảng 0,03; `docs/pilot_postmortem.md`). Thay bằng T1–T3 trên nhiễu thật.
- **Phase 2/3** (tái hiện số của XRepoSkill, MemGovern, gskill trên tập task của họ; email tác giả GSE; port ASI): ngoài phạm vi; phần đối chiếu XRepoSkill đã có (C2).
- **Phase 5b** (mô hình định tuyến GBT): không có dữ liệu skill có tác dụng để huấn luyện.
- **Phase 1, "Chốt FWER hay FDR":** đã giải quyết: giữ FWER, so với FDR (e-BH) ở T1.

## 0. Kết quả review bản 1 (đọc trước)

Bản 1 nhìn chung **đúng và kỹ**: mình tính lại mọi số trong bảng kiểm tra, các lỗi toán, mô phỏng và link GitHub. Phần lớn đúng. Nhưng có **1 vấn đề chặn**, các chỗ sai/thiếu R1–R14 cần sửa, và todo list thiếu phần hạ tầng code.

### 0.1 Venue: **ASE 2027** (@thuthuy chốt ngày 01/11/2026)

- Hạn FSE 2027 (02/10/2026) đã qua → đổi sang **IEEE/ACM ASE 2027**. Giữ mã "FSE-2027-13" làm ID dự án.
- **Hạn nộp ASE 2027 chưa công bố / chưa tra được.** Các năm trước ASE Research Track có hạn vào **cuối tháng 5**. Lịch dưới đây giả định **~29/05/2027**; phải xác nhận trên trang chính thức ngay khi có (👤).
- Còn khoảng **7 tháng**, ngắn hơn ước lượng 9–12 tháng cho người mới, nên mọi phase bị nén và có **3 cổng dừng** (G1–G3). Lỡ một cổng thì chuyển mục tiêu sang **ICSE 2028 / FSE 2028**, không cố nộp bản thiếu.
- Template ASE: IEEE/ACM conference format (kiểm tra số trang và yêu cầu double-blind trong CfP ASE 2027).

**Lịch ngược từ hạn nộp (giả định 29/05/2027):**

| Mốc | Hạn | Nội dung | Cổng |
| --- | --- | --- | --- |
| M0 | 15/11/2026 | Vertex AI thiết lập xong (`docs/vertex_setup.md`); Pilot dry run xanh; đọc 5 paper đầu | |
| M1 | 15/12/2026 | **R15 mini-pilot**: 3–5 skill × 30 cặp trên Verified với Gemini Flash; đo hiệu ứng thật và chi phí/cặp | **G1**: có skill với \|STR\| ≥ 0,1? Không → thu hẹp / đổi hướng |
| M2 | 15/01/2027 | Pilot Phase 3 đầy đủ, power analysis, chốt θ / α / FWER, pre-register | **G2**: go/no-go theo R4 |
| M3 | 28/02/2027 | Benchmark v1 đóng băng (Phase 4), Gatekeeper đầy đủ (5b), baseline XRepoSkill chạy được | |
| M4 | 15/04/2027 | Phase 6 xong: RQ1–RQ4, 3 lần × 2 backend (Gemini Pro + Flash) | **G3**: endpoint chính đạt? Không → báo cáo trung thực hoặc lùi venue |
| M5 | 15/05/2027 | Bản nháp đầy đủ, 2 người đọc, artifact | |
| M6 | ~29/05/2027 | Nộp ASE 2027 | |

### 0.1b Kết quả G1 và hướng đi (03/11/2026)

> **Tình trạng các giai đoạn (03/11/2026, @thuthuy hỏi):**
> - **G1** (A, B1–B3, C) là thử nghiệm và thăm dò; kết quả của nó đã được dùng để chọn hướng đi.
> - **Bước xác nhận của G1, E1 và E2** là **thí nghiệm xác nhận đã đăng ký trước**, không phải "pilot" theo nghĩa thử bỏ đi. Chúng là bằng chứng thực nghiệm chính của các khẳng định hiện tại.
> - **Thí nghiệm chính** (Phase 6) chưa bắt đầu. Các ô của E1/E2 sẽ là đoạn đầu của nó, nối tiếp qua e-process (L27), **với điều kiện** bản đăng ký trước của thí nghiệm chính được commit **trước khi** phân tích E1/E2.

- **G1 FAIL** (`docs/g1_verdict.md`). validation-error: sàng lọc C cho −0,062, xác nhận trên seed mới cho +0,031, CI 95% [−0,057; +0,120], p = 0,83. Tín hiệu **không lặp lại** ("lời nguyền người thắng"). Không có bug làm sai số liệu (rà soát §4). Trần 100 bước phạt nhánh skill (A22).
- Theo quy tắc đăng ký trước (Bổ sung 4): **chứng nhận theo từng (skill, scope) với θ nhỏ là không khả thi**, vì δ = 0,02 cần ≥ 576 task cho mỗi ô, trong khi scope lớn nhất chỉ có 157.
- **Hướng của paper** (@thuthuy: "làm điều tốt nhất cho paper, research đủ mạnh"):
  1. **Claim an toàn:** sàng lọc ngây thơ nhận skill vì nhiễu; kiểm định xác nhận kiểu Gatekeeper chặn được. Có bằng chứng thực nghiệm từ G1 và E1.
  2. **Claim chứng nhận:** gộp scope theo skill, chỉ nhắm hiệu ứng lớn (δ ≈ 0,1).
  3. **Đóng góp đo lường:** nhiễu của agent, phương sai, cỡ mẫu cần thiết, tương tác trần bước × skill, cách xử lý biến cố xen giữa theo ICH E9(R1).
  4. **Bằng chứng ngoài:** SWE-Skills-Bench (3.920 cặp đã công bố).
- **E1** (`docs/preregistration_e1.md`): 3 skill × 40 task ngẫu nhiên từ SWE-bench đầy đủ × 3 seed (41, 51, 61), step_limit 250, trần 40 USD.
- [ ] 🤖 E1: chọn pool → kiểm định pool → xuất dữ liệu → chạy → phân tích theo quy tắc đã khóa
- [ ] 🤖 Phân tích ngoài trên SWE-Skills-Bench theo cùng khung (sàng lọc so với xác nhận, tách dữ liệu): rà lại `scripts/analyze_sskb.py` (nhãn split-half đang nhiễu)
- [ ] 👤 Chuyên gia thống kê rà các định lý đã sửa (4′, 7′, Prop. 9)
- [ ] 🤖 Viết lại phần giới thiệu và đóng góp của paper (`paper/main.tex`) theo hướng trên

### 0.2 Những gì bản 1 đúng (đã kiểm chứng lại)

| Nội dung | Cách kiểm | Kết quả |
| --- | --- | --- |
| 13 dòng kiểm tra số học (Table 1–3, abstract) | Tính lại tay | Đúng hết |
| B2 "harmful acceptance 22,7%" mâu thuẫn định nghĩa | B2 admit mọi thứ, mà Table 2 ghi clean reuse của B2 = 100% | Đúng: mâu thuẫn thật |
| CI [3,1; 9,8] không "vượt 5 điểm" | Cận dưới < 5 | Đúng |
| d̄ = 0,34 vs ≈ 10,6 | Table 1: 94 skill, L = 17 scope. 11,4% × 93 skill còn lại ≈ 10,6 | Đúng (93 = 94 − chính nó) |
| Số ô 94 × 17 = 1.598, α = 0,05/1.600 = 3,1e-5 | Tính lại | Đúng |
| Theorem 7 sai khi ε < θ | STR(S1) ≤ −θ buộc E ℓ(x,∅) ≥ θ | Đúng |
| Theorem 4 thiếu hệ số 2 | Z ∈ [−1,1] độ rộng 2 → \|E_Q Z − E_P Z\| ≤ 2ξ_s | Đúng |
| Prop. 9: tỉ lệ 1 + 2σ_T²/σ_S², bỏ "net 1,55×" | Tính lại phương sai | Đúng. Với σ_T²/σ_S² = 2,1 của paper thì tỉ lệ đúng là **5,2×**, không phải 3,1× |
| E-process ∏(1 + λ(−θ − Z)), λ ≤ 1/(1+θ) | Kiểm tra supermartingale + không âm | Đúng |
| Link GitHub còn sống | `git ls-remote` ngày 01/11/2026 | MemGovern, XRepoSkill, gepa, agent-skill-induction, SWE-smith, mini-swe-agent, CooperBench, confseq, ltt: **còn**. `GeniusHTX/SWE-Skills-Bench` không truy cập được (đúng như bản 1 ghi), **nhưng code + dữ liệu đã có ở `ControllableModel/SWE-Skills-Bench`** (phát hiện qua abstract arXiv v2, mục 0.4) |
| Mô phỏng khả thi | Chạy lại với bộ betting khác (bảng 4) | Cùng bậc độ lớn; bộ của mình cần nhiều trial hơn 30–50% và kém power hơn ở hiệu ứng nhỏ |

### 0.3 Những chỗ sai hoặc thiếu trong bản 1 (đã sửa trong bản này)

| # | Chỗ | Vấn đề | Đã sửa thành |
| --- | --- | --- | --- |
| R1 | "Có sẵn trong `confseq`, không cần tự code" | `pip install confseq` **build lỗi** trên Python 3.11 và 3.13 vì cần thư viện C++ Boost (`Boost_INCLUDE_DIR-NOTFOUND`). | Tự viết e-process (~30 dòng) làm bản chính; `confseq` chỉ để đối chiếu, cài kèm `libboost-dev` trong một job CI riêng. Nhớ đổi biến: confseq làm việc trên [0,1], nên dùng Y = (Z+1)/2 và ngưỡng (1−θ)/2. |
| R2 | Giả định "rút task mới i.i.d. từ P_s" | Mỗi ô cần 150–1.400 cặp trial, nhưng một scope chỉ có vài chục task. Chạy lại cùng task nhiều lần **không phải** mẫu mới từ P_s; nếu rút có hoàn lại thì bound chỉ đúng cho **phân phối của pool task**, không phải P_s. | Thêm yêu cầu: số task khác nhau ≥ số trial cần, **hoặc** định nghĩa P_s = phân phối đều trên pool và đưa phần chênh lệch pool–P_s vào ξ_s. Phải chọn trước khi pre-register. |
| R3 | Nhãn harmful/beneficial chưa nối với đại lượng STR | Không nói một cặp (skill, context) "harmful" nghĩa là gì về mặt số. Và nếu task dùng để admit trùng với task dùng để chấm thì kết quả bị rò rỉ. | 3 lớp nhãn đo trên scoring suite: **harmful** (STR > 0), **neutral** (−θ < STR ≤ 0), **beneficial** (STR ≤ −θ). Clean reuse chỉ tính trên beneficial; neutral báo cáo riêng. Pool task admission và pool task chấm **tách rời**. |
| R4 | Go/no-go dựa trên margin của pilot 20–30 cặp | Pilot chỉ có khoảng 10 cặp harmful, mỗi cặp = 10 điểm phần trăm. Margin "≥ 5 điểm" trên pilot là nhiễu, không quyết định được gì. | Go/no-go dựa trên **tính khả thi đo được** (σ_S², hiệu ứng thật, số task đủ không, chi phí) + **power analysis** cho benchmark đầy đủ. Margin của pilot chỉ để tham khảo, có ghi CI. |
| R5 | "XRepoSkill trên 20–50 task lệch < 3 điểm so với paper" | Với 50 task, sai số chuẩn của pass rate khoảng 7 điểm. Tiêu chí 3 điểm không kiểm được. | So trên **đúng tập task** paper đã dùng (từng task một), hoặc tiêu chí "số của paper nằm trong CI 95% của mình". Tương tự cho MemGovern. |
| R6 | Harness | Paper ghi OpenHands, còn XRepoSkill chạy trên mini-swe-agent. So sánh mà mỗi hệ thống một harness thì không công bằng. | Chốt **một harness cho mọi hệ thống**. Đề xuất mini-swe-agent (XRepoSkill đã dùng sẵn, gọn hơn), rồi sửa paper và summary. |
| R7 | α cho composition và re-admission | Bản 1 nói "phân bổ trước", nhưng không biết trước sẽ có bao nhiêu cặp composite hay bao nhiêu lần re-admit. | Giữ riêng một phần α_comp (vd 20% α), cặp composite thứ k nhận α_comp · 6/(π²k²); tổng luôn ≤ α_comp. Re-admission làm tương tự với α_re. |
| R8 | Đổi sang FDR (e-BH) để giảm số trial | Đổi FWER → FDR là **đổi định lý**, không chỉ là mẹo kỹ thuật. | Quyết định ở Phase 1, trước pre-register; nếu đổi thì viết lại Theorem 4 và mục tiêu bài toán. |
| R9 | Thiếu phần hạ tầng | Không có việc nào về repo, CI, report HTML, theo dõi tiến độ. Gatekeeper ("≈10,9k dòng Python") **chưa tồn tại**; PLAN.md, REVIEWS.md và 3 smoke test paper nhắc tới **không có trong tài liệu gửi kèm**. | Thêm **Phase H** (hạ tầng). Phần lõi Gatekeeper (e-process, sổ α, scope screen) chuyển lên sớm vì viết và test được bằng CI không tốn tiền. Thêm việc xin PLAN.md / REVIEWS.md từ người hướng dẫn. |
| R10 | Số hệ thống trong protocol | Paper ghi "10 systems". Sau khi đổi baseline còn 8–9 (B1, B2, B8, B9, MemGovern, XRepoSkill, gskill, [ASI], Gatekeeper). | Sửa protocol + tính lại chi phí. |
| R11 | Theorem 7, chi tiết nhỏ | Cận chặt là STR(S1∘S2) = 1−θ (với ℓ(∅) = θ). Kết luận "không có hàm g" cần **hai** cấu trúc có cùng STR riêng lẻ mà STR ghép khác nhau. Phép ghép S1∘S2 cũng chưa định nghĩa thứ tự. | Thêm: định nghĩa thứ tự áp dụng; cặp thứ hai có ℓ(π1∘π2) = 0 (composite = −θ) để chứng minh không có g. |
| R12 | Bảng công thức, dòng #4 | Dấu `\|` trong công thức làm vỡ bảng markdown. | Đã sửa định dạng. |
| R13 | Benchmark tự dựng (yêu cầu của @thuthuy) | Bản 1 dựng SkillShift-SE gần như từ đầu: tự chọn 25 repo, tự sinh task, tự thêm test. Reviewer sẽ nghi ngờ benchmark "vừa khít" với phương pháp. | **Task và test lấy từ benchmark có thật, được công nhận rộng** (bảng 6.1), giữ nguyên test chính thức. SkillShift-SE chỉ còn là **giao thức đánh giá** đặt lên trên (split, skill, scope, nhãn), không phải dataset mới. Endpoint chính chấm bằng test chính thức; test fault-injection tự thêm chỉ dùng cho phân tích phụ, báo cáo riêng. |
| R14 | Endpoint chính "cận dưới CI của margin > 5 điểm" (phát hiện 01/11 bằng mô phỏng power) | Với chính số dự kiến của paper (11,5% → 5,1%, margin thật 6,4) và 63 cặp harmful, power chỉ **~3–5%**; kể cả giả định thuận lợi nhất (nested) cũng cần > 2.000 cặp harmful mới đạt 74%. Endpoint như đang viết gần như **không thể đạt**, kể cả khi Gatekeeper đúng là tốt hơn 6,4 điểm. | Đổi giả thuyết chính thành **ưu thế** (cận dưới CI > 0) và báo cáo ước lượng điểm so với ngưỡng 5 điểm có ý nghĩa thực tế; tăng số cặp harmful lên **200–500**: power ưu thế 56–100% ở 200 cặp và 97–100% ở 500 cặp, tuỳ tương quan giữa hai hệ thống (đo ở pilot); với 63 cặp chỉ 26–56%. Công cụ: `analysis.endpoint_power(coupling=...)`. |
| R15 | Hiệu ứng thật của skill (phát hiện 01/11, dữ liệu SWE-Skills-Bench) | SD thật của STR khoảng 0,03; skill dạng tài liệu gần như không đổi kết quả | Cổng G1: đo hiệu ứng skill của mình trước mọi việc khác (mục 0.1, 0.4) |
| R16 | Predicate kích hoạt I(x) từ nội dung issue (phát hiện 01/11, `data/activation.json`) | Trên 3.991 task test: lift chỉ 1,25–1,71, precision 14–33%; `null-guard` trên train có lift 0,99 (không có tín hiệu). P_s sẽ chứa nhiều task không liên quan → hiệu ứng bị pha loãng | Đã thử chọn biến thể regex trên train, đánh giá trên test: lift test 1,46–1,85 (khớp train, không overfit) nhưng recall chỉ 5–15%, precision ≤ 34%. Regex đã chạm trần. Tiếp theo: I(x) dựa trên repo/traceback hoặc phân loại bằng Gemini Flash (tính vào chi phí); báo cáo precision/recall của I(x) trong paper |

### 0.4 Phát hiện từ dữ liệu thật (01/11/2026)

Lấy bằng workflow `Data snapshots` (HuggingFace, arXiv), không tốn tiền.

**Số task trong benchmark chuẩn** (`data/benchmarks/summary.json`):

| Benchmark | Task | Repo | (repo, version) |
| --- | --- | --- | --- |
| SWE-bench | 2.294 | 12 | 126 |
| SWE-bench Verified | 500 | 12 | 80 |
| SWE-Gym | 2.438 | 11 | 200 |
| SWE-bench-Live (full) | 1.888 | 223 | không có trường version |
| SWE-smith | 59.136 | 222 | — |

- SWE-Gym và SWE-bench **không trùng repo nào** → train (SWE-Gym) / test (SWE-bench) tách theo repo được. SWE-Gym và SWE-bench-Live trùng 4 repo (conan, hydra, dvc, mypy), đã bỏ khỏi test.
- **R2 được xác nhận bằng số thật:** sau khi gộp SWE-bench ∪ Verified ∪ Live, chỉ 7 scope (repo, version) có ≥ 100 task, **0 scope** có ≥ 219 task. 219 là trung vị số trial để admit ngay cả skill rất mạnh (STR = −0,25) với α Bonferroni. Scope lớn nhất là django@3.2 với 157 task. Tính theo repo thì chỉ 5 repo có ≥ 219 task.
- **Hệ quả:** phương án (a) "mỗi trial một task mới" không khả thi. Phải dùng (b) rút có hoàn lại từ pool (bound theo pool, đưa chênh lệch vào ξ_s), và/hoặc scope thô hơn (theo repo hoặc framework), và/hoặc α lớn hơn mỗi ô (ít ô hơn, FDR). Cần chốt trước pre-register.

**Trích dẫn** (`data/citations.json`): cả 16 mã arXiv đều tồn tại, nhưng nhiều tiêu đề trong paper **không khớp** bài thật:

| Ref | Paper ghi | Bài thật trên arXiv |
| --- | --- | --- |
| [9] 2608.06153 | GSE: Globally reusable skill evolution for coding agents (tác giả "GSE Authors") | *Learning Globally Reusable Skills for Coding Agents*, Chen Yang, Jiashuo Tian, Ziqi Wang… |
| [13] 2601.06789 | MemGovern: Governed development histories as reusable experience cards | *MemGovern: Enhancing Code Agents through Learning from Governed Human Experiences*, Qihao Wang… |
| [12] 2603.13258 | MemCoder: Structured intent-to-code experience memory | *Your Code Agent Can Grow Alongside You with Structured Memory*, Yi-Xuan Deng… |
| [7] 2605.23951 | Formal verification of learned agent skills and capability containment | *Methods for Formal Verification of Agent Skills: Three Layers…*, Alfredo Metere (1 tác giả) |
| [8] 2605.26252 | GEM/MemState: Dependency-aware correctness for agent memory | *Is Agent Memory a Database? Rethinking Data Foundations…*, Orogat & Mansour (**có thể sai mã arXiv**) |
| [6] 2601.13295 | CooperBench: Measuring collaborative conflicts between coding agents | *CooperBench: Why Coding Agents Cannot be Your Teammates Yet*, Khatua, Zhu, Tran… |
| [22] 2505.23419 | SWE-bench-Live: A continuously updated benchmark… | *SWE-bench Goes Live!* |

[15] ReasoningBank và [16] TMA-NM không có mã arXiv trong paper → phải tìm và kiểm tra tay.

**Bảng thiết kế** (`results/design_table.json`, `scripts/design_table.py`): số cặp trial mỗi ô để admit với power 80%.

| θ | Số ô | STR −0,25 | STR −0,15 | STR −0,10 |
| --- | --- | --- | --- | --- |
| 0,05 | 10 | 193 | 696 | 2.521 |
| 0,05 | 1.600 | 327 | 1.138 | > 3.000 |
| 0,02 | 10 | 141 | 390 | 960 |
| 0,02 | 1.600 | 241 | 662 | 1.581 |

- Số ô (tức mức gộp scope) chỉ ảnh hưởng theo log(1/α): từ 1.600 ô xuống 10 ô chỉ giảm khoảng 1,5 lần.
- **Đòn bẩy lớn nhất là θ** (khoảng cách |STR| − θ): hạ θ từ 0,05 xuống 0,02 giảm khoảng 2 lần với hiệu ứng nhỏ. Nhưng θ nhỏ nghĩa là chấp nhận skill chỉ giúp 2 điểm, nên phải bàn với người hướng dẫn và pre-register.
- Mỗi cặp trial = 2 lần chạy agent + test. Skill có hiệu ứng −0,10 cần khoảng 2.000–5.000 lần chạy cho mỗi ô; đây là con số để ước chi phí pilot.

**Pilot ngoài trên dữ liệu paired thật** (SWE-Skills-Bench, MIT, 3.920 cặp; `scripts/analyze_sskb.py` → `results/sskb_analysis.json`). Chỉ dùng để ước lượng tham số, không phải benchmark:

| Đại lượng | Giá trị | Hệ quả |
| --- | --- | --- |
| σ_T² / σ_S² | 0,067 / 0,040 | **Pairing tiết kiệm 4,3×** (Prop. 9 đã sửa). Thiết kế paired được ủng hộ bằng dữ liệu thật |
| Cặp có Z = 0 | 69% | Phần lớn skill không đổi kết quả |
| SD thật của STR giữa các ô (đã trừ nhiễu) | 0,032 | Chỉ 20% phương sai quan sát là thật; khoảng 6% skill có STR thật ≤ −0,05 |
| Trial tối thiểu để admit skill **hoàn hảo** | 9–23 (θ, α) | 10 requirement mỗi skill như SWE-Skills-Bench là không đủ; e-process admit 0/392 ô với 5 trial |
| Plug-in "trung bình 5 trial ≤ −θ", chấm trên 5 trial còn lại | ~~harmful acc. 18,5–29,8%~~ **không diễn giải được** (A23: nhãn từ 5 requirement giữ lại chủ yếu là nhiễu, r split-half = 0,03 / −0,17) | Thay bằng sàng lọc rồi xác nhận (`results/sskb_screen_confirm.json`, thăm dò): hiệu ứng của các ô được nhận co lại từ −0,077 (sàng lọc) còn −0,004 trên nửa giữ lại (CI 95% [−0,019; +0,011]) ở θ = 0; tỉ lệ còn lại 5–25% tùy cách chia |
| Tương quan hiệu ứng giữa cấu hình / độ tin cậy trong cấu hình | 0,07 / 0,16 | Quá nhiễu để kết luận về phụ thuộc ngữ cảnh |

**R15 (rủi ro go/no-go lớn nhất).** Với skill dạng tài liệu, hiệu ứng thật quá nhỏ để admission hợp lệ có ý nghĩa thực tế. Đề tài chỉ khả thi nếu skill dạng *edit program* của Gatekeeper có hiệu ứng lớn hơn rõ rệt (|STR| ≳ 0,15). **Đây là điều pilot phải đo đầu tiên**, trước mọi việc khác ở Phase 3.

**Ước tính chi phí với Gemini** (`results/cost_estimate.json`; giá chưa xác minh, token mỗi lần chạy là **giả định** 150k–1,5M input):

| Khối lượng | Lần chạy agent | Gemini Flash | Gemini Pro |
| --- | --- | --- | --- |
| G1 mini-pilot (4 skill × 30 cặp) | 150 | 43–394 USD | 59–540 USD |
| Pilot Phase 3 (pre-registration §8) | 3.900 | 1,1k–10k USD | 1,5k–14k USD |
| Thí nghiệm Phase 6 (ước lượng thô) | 8.640 | 2,5k–23k USD | 3,4k–31k USD |

Dải rộng tới 10 lần → **việc đầu tiên khi có credential: chạy `Pilot (paid)` với n = 2, budget 3 USD để đo token thật**, rồi tính lại bảng này.

---

## 1. Đề tài nói gì (cho người mới)

Câu hỏi: một "skill" (quy trình sửa code mà agent học được) có nên **chạy ở repo này** không? Skill có thể hợp lệ về quyền, pass replay test ở repo gốc, mà vẫn sai ở repo mới (ví dụ retry wrapper gây ghi trùng khi client là exactly-once).

Gatekeeper trả lời bằng 4 bước:

1. **Scope screen:** kiểm tra fingerprint môi trường (D) và các điều kiện đầu vào (I). Trượt thì không chạy; qua cũng chưa chắc an toàn.
2. **Quarantine bằng paired trial:** chạy cùng một task 2 lần, có skill và không có skill, lấy hiệu số loss Z = ℓ(có skill) − ℓ(không skill).
3. **E-process (kiểm định tuần tự):** cộng dồn bằng chứng; khi E ≥ 1/α thì **admit** (skill thực sự giúp ít nhất θ). Hết budget mà chưa đạt thì giữ quarantine.
4. **Composition check:** hai skill cùng chạm một vùng code (footprint K giao nhau) thì phải test riêng cặp đó.

Đại lượng chính là **selective transfer risk**:

```latex
\mathrm{STR}(S,s) = \mathbb{E}_{x\sim P_s}\big[\ell(x,\pi) - \ell(x,\varnothing)\big], \quad \text{admit nếu } \mathrm{STR}\le -\theta
```

Kiến thức cần học trước: SWE-bench (chấm bằng test), e-value / betting confidence sequence (Waudby-Smith & Ramdas 2024), union bound, total variation distance, cluster bootstrap.

---

## 2. Kiểm tra số liệu trong paper

Tất cả số trong paper là **dự kiến** (paper tự ghi "projected"). Phần lớn cộng trừ khớp; 4 chỗ cần sửa nằm ở cuối bảng.

| Kiểm tra | Paper ghi | Tính lại | Kết quả |
| --- | --- | --- | --- |
| Tổng số cặp 68+74+38 | 180 | 180 | Đúng |
| Số cặp harmful 14+27+22 | 63 | 63 | Đúng |
| Tỉ lệ harm A/B/C | 20,6 / 36,5 / 57,9% | 20,6 / 36,5 / 57,9% | Đúng |
| Chênh lệch regime 57,9/20,6 | 2,8× | 2,81× | Đúng |
| Margin vs B6: 11,5−5,1 | 6,4 | 6,4 | Đúng |
| Margin vs B2: 22,7−5,1 | 17,6 | 17,6 | Đúng |
| (22,7−11,5)/17,6 | ~64% | 63,6% | Đúng |
| Cost 3,87/2,02 | 1,9× | 1,92× | Đúng |
| Composition 41/46 | 89,1% | 89,1% | Đúng |
| Ablation +8,8 / +7,5 / ×1,45 / ×1,34 / +7,8 / +0,8 | như bên | khớp hết | Đúng |
| Repair 52,3−49,8 và 52,3−44,1 | 2,5 / 8,2 | 2,5 / 8,2 | Đúng |
| Phân loại lỗi 58+27+15 | 100% | 100% | Đúng |
| **B2: harmful acceptance** | 22,7% | B2 admit mọi thứ → tỉ lệ cặp harmful được admit = **100%**; nếu tính trên tất cả cặp thì 63/180 = **35,0%** | **Mâu thuẫn**, phải định nghĩa lại metric |
| **CI margin [3,1; 9,8] "vượt margin 5 điểm"** | vượt | Cận dưới 3,1 < 5 | **Sai cách diễn đạt** |
| **"At matched clean reuse"** | 84,3 vs 86,0% | Không bằng nhau | **Cần sửa**: so trên đường cong harm–coverage |
| **d̄ = 0,34 partner** | 0,34 | 11,4% × 93 ≈ 10,6 (toàn library) | **Cần giải thích**: chỉ đúng nếu tính trong từng scope L_s |
| **Prop. 9 "tiết kiệm 3,1×"** | 3,1× | Với σ_T²/σ_S² = 2,1: 1 + 2·2,1 = **5,2×** | **Sai công thức** (xem mục 3) |

---

## 3. Công thức & chứng minh

**Cao** = sai về toán, reviewer sẽ bắt; **Trung bình** = thiếu chặt chẽ; **Thấp** = nên thêm.

| # | Chỗ | Vấn đề | Cách sửa | Mức độ |
| --- | --- | --- | --- | --- |
| 1 | Theorem 7 (phát biểu) | "STR(S1∘S2) ≥ 1−ε với mọi ε" sai: STR(S1) ≤ −θ buộc loss khi không skill ≥ θ, nên STR của cặp tối đa là 1−θ. | Phát biểu: STR(S1∘S2) có thể đạt 1−θ (cận chặt). Chứng minh "không có g" bằng 2 cấu trúc cùng STR riêng lẻ (−θ, −θ) nhưng STR ghép là 1−θ và −θ. Định nghĩa thứ tự ghép. | Cao |
| 2 | Theorem 7 (cơ chế) | "Handler không bắt X′ nhưng vẫn nuốt lỗi": tự mâu thuẫn. | Cơ chế có thật: S2 đổi hàm sang `async`, retry wrapper đồng bộ của S1 gọi mà **không await** → trả về coroutine, không raise, lệnh ghi không bao giờ chạy. Viết thành test Python. | Cao |
| 3 | Theorem 4 (union bound) | Σ_s α_s ≤ α theo scope, nhưng mỗi scope có nhiều skill và cặp composite. | Σ α_(S,s) + Σ α_(S∘S′,s) + α_re ≤ α; phần composite và re-admission dùng dãy α·6/(π²k²) (R7). | Cao |
| 4 | Theorem 4 (đổi phân phối) | Z ∈ [−1, 1] có độ rộng 2, nên chênh lệch kỳ vọng giữa Q_s và P_s ≤ 2ξ_s, không phải ξ_s. | Đổi ξ_s → 2ξ_s trong phát biểu và chứng minh. | Cao |
| 5 | Định nghĩa loss | ℓ ∈ [0,1] nhưng §7 cộng 0,5 cho mỗi regression, có thể vượt 1. | ℓ = min(1, …) hoặc chia cho giá trị max. | Trung bình |
| 6 | Mục tiêu vs định lý | Mục tiêu Pr[∃ admit STR > 0] ≤ α; định lý chỉ cho STR ≤ −θ + 2ξ_s. | Ghi rõ điều kiện 2ξ_s ≤ θ. | Trung bình |
| 7 | Prop. 9 | Unpaired cũng tốn 2 lần chạy/mẫu; "net 1,55×" sai. Tỉ lệ đúng là 1 + 2σ_T²/σ_S². | Viết mô hình phương sai (dưới), đo lại từ dữ liệu. | Trung bình |
| 8 | P_s | Skill chỉ liên quan 10% task thì hiệu ứng bị pha loãng 10 lần. | P_s = phân phối task mà I(x) đúng. | Trung bình |
| 9 | i.i.d. và pool task (mới, R2) | Không đủ task khác nhau để rút "mới" mỗi trial. | Số task ≥ số trial, hoặc P_s = pool + đưa chênh lệch vào ξ_s. | Trung bình |
| 10 | Figure 1 tự phản bác | "No test in R_b injects [partial failure]" → paired trial bằng test của R_b cũng không thấy lỗi. | Scoring suite phải có test fault-injection; ghi rõ Gatekeeper chỉ mạnh bằng test suite của target. | Trung bình |
| 11 | Prop. 6 | Đúng. | Thêm 1 câu cho thủ tục ngẫu nhiên. | Thấp |

**E-process viết tường minh.** H0: E[Z] ≥ −θ; λ_i chọn trước khi thấy Z_i:

```latex
E_n = \prod_{i=1}^{n}\big(1 + \lambda_i(-\theta - Z_i)\big),\qquad 0 \le \lambda_i \le \frac{1}{1+\theta},\qquad \text{admit khi } E_n \ge 1/\alpha_{S,s}
```

Dưới H0, E_n là supermartingale không âm, E_0 = 1; bất đẳng thức Ville cho Pr[∃n: E_n ≥ 1/α] ≤ α. Tự cài (R1); `confseq` chỉ để đối chiếu.

**Theorem 4 sau khi sửa:**

```latex
\Pr\Big[\exists \text{ admitted } (S,s):\ \mathrm{STR}_{Q_s}(S,s) > -\theta + 2\xi_s\Big] \le \sum_{(S,s)} \alpha_{S,s} + \sum_{(S\circ S',s)} \alpha_{S\circ S',s} + \alpha_{\text{re}} \le \alpha
```

**Prop. 9 sau khi sửa** (ℓ(x,π) = μ_π + T(x) + e_π, ℓ(x,∅) = μ_∅ + T(x) + e_∅, Var T = σ_T², Var(e_π − e_∅) = σ_S²):

```latex
\frac{n_{\text{unpaired}}}{n_{\text{paired}}} = 1 + \frac{2\sigma_T^2}{\sigma_S^2},\qquad n_{\text{paired}} \approx \frac{c\,\sigma_S^2 \log(1/\alpha_{S,s})}{\theta^2}
```

---

## 4. Tính khả thi

**Khả thi về kỹ thuật, rủi ro cao về số trial, số task và chi phí.** Mô phỏng: Z ∈ {−1, 0, 1}, θ = 0,05, budget tối đa 2.000 cặp trial. Bản 1 dùng 200 lần lặp; bản 2 chạy lại độc lập với bộ betting plug-in kiểu aGRAPA (P(Z=+1) = 0,10), 1.000 lần lặp mỗi dòng, 5.000 lần cho kiểm tra sai loại I. Tái lập bằng `python scripts/run_simulations.py` → `results/simulation.json` (CI chạy lại mỗi lần push).

| STR thật | α mỗi ô | Bản 1: % admit / trung vị trial | Bản 2: % admit / trung vị trial |
| --- | --- | --- | --- |
| −0,25 | 0,05 | 100% / 52 | 100% / 71 |
| −0,25 | 3,1e-5 | 100% / 167 | 100% / 219 |
| −0,15 | 3,1e-5 | 100% / 491 | 99,7% / 752 |
| −0,10 | 3,1e-5 | 64% / 1.405 | 25,7% / 1.553 |
| −0,08 | 3,1e-5 | 24% / 1.361 | 1,5% / 1.613 |
| −0,05 (= −θ) | 3,1e-5 | — | 0% |
| −0,05 (= −θ), kiểm tra sai loại I | 0,05 | — | 3,0% (≤ 5%: **hợp lệ**) |

Ghi chú: trung vị chỉ tính trên các lần được admit nên ở dòng hiệu ứng nhỏ con số bị lệch (vì vậy −0,08 của bản 1 thấp hơn −0,10). Bộ betting tốt hơn có thể giảm 20–40%, nhưng bậc độ lớn không đổi. Hệ quả:

- **Thiếu task (nghiêm trọng hơn bản 1 nói).** Mỗi scope cần hàng trăm task *khác nhau* có test (R2). SWE-bench mỗi repo chỉ có vài chục đến vài trăm task (django ~850, nhiều repo < 50). Chỉ được lấy thêm từ các benchmark chuẩn ở bảng 6.1 (R13); nếu vẫn thiếu thì gộp scope thô hơn hoặc chấp nhận bound theo pool.
- **Hiệu ứng thật nhỏ.** SWE-Skills-Bench (arXiv v2; số của bản 1 lấy từ v1 đã lỗi thời): 98 skill, **92/98 không có tác dụng đáng kể**, pass ratio trung bình chỉ 76,6% → 76,9%, skill có hại làm giảm tới −17 điểm. Phân tích lại dữ liệu thật của họ (mục 0.4): SD thật của STR chỉ khoảng 0,03. Skill có STR ≈ −θ gần như **không bao giờ** được admit. "Clean reuse 84,3%" rất khó đạt.
- **Chi phí.** Ước tính gốc ~900 triệu token, 10–15 nghìn USD, ~15.000 CPU-giờ. Nếu mỗi ô cần 200–800 cặp, con số có thể tăng nhiều lần.

**Cách giảm rủi ro:** (1) pilot đo σ_S² và hiệu ứng thật trước; (2) chỉ test ô có reuse thật; (3) θ lớn hơn hoặc FDR (đổi định lý, R8); (4) model open-weight để giảm tiền API; (5) đặt **trần chi phí cho pilot** (vd ≤ 1.500 USD) trước khi chạy.

**Về GSE:** paper GSE không dùng SWE-bench và **không có fingerprint**, cũng không có code → B6 "GSE + fingerprints" là tự cài hoàn toàn → loại (mục 5).

---

## 5. Baseline: giữ, loại, thêm

Nguyên tắc: chỉ giữ baseline có code công khai, không tự cài lại phương pháp người khác. Baseline quyết định đổi từ GSE + fingerprints sang **XRepoSkill**. Mọi link dưới đây đã kiểm tra bằng `git ls-remote` ngày 01/11/2026.

| Baseline | Quyết định | Source code | Lý do |
| --- | --- | --- | --- |
| B1 No skills | Giữ | Không cần | Điều kiện đối chứng |
| B2 Unrestricted reuse | Giữ | Không cần | Admit mọi skill |
| B8 Always-retest | Giữ | Không cần | Chạy full test target trước mỗi lần reuse |
| B9 Budget-matched retries | Giữ (co-primary) | Không cần | Cùng budget, dùng để retry |
| B4 MemGovern | Giữ | [QuantaAlpha/MemGovern](https://github.com/QuantaAlpha/MemGovern) | Plugin SWE-agent, SWE-bench Verified |
| **XRepoSkill** (baseline quyết định) | Thêm | [XREPOSKILL/XRepoSkill](https://github.com/XREPOSKILL/XRepoSkill) | Skill cross-repo, kiểm chứng bằng Mantel–Haenszel, chạy trên mini-swe-agent |
| **gskill (GEPA)** | Thêm | [gepa-ai/gepa](https://github.com/gepa-ai/gepa) | Skill theo từng repo, validate bằng task SWE-smith |
| ASI (tuỳ chọn) | Thêm nếu còn thời gian | [zorazrw/agent-skill-induction](https://github.com/zorazrw/agent-skill-induction) | Thiết kế cho web agent, port sang code tốn công |
| B5 GSE replay | Loại | Không có code | Related work; có code thì thêm lại |
| B6 GSE + fingerprints | Loại | Không có | Hoàn toàn tự cài |
| MemCoder | Loại | Không có code | Chỉ trích dẫn |
| B3 Semantic routing | Loại | Không có bản chuẩn | XRepoSkill đã có bước chọn skill |
| B7 Capability-only (enclawed) | Loại khỏi bảng chính | [metereconsulting/enclawed](https://github.com/metereconsulting/enclawed) | Preprint 1 tác giả, không có thực nghiệm; giữ làm minh họa "authorized ≠ safe" |

**Công cụ có code:** [SWE-bench harness](https://github.com/SWE-bench/SWE-bench), [SWE-smith](https://github.com/SWE-bench/SWE-smith), [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent), [CooperBench](https://github.com/cooperbench/CooperBench) (preprint 2026, chưa được công nhận rộng → chỉ dùng tham khảo, không làm nguồn dữ liệu chính), [confseq](https://github.com/gostevehoward/confseq) (cần Boost), [LTT](https://github.com/aangelopoulos/ltt), [conformal-risk](https://github.com/aangelopoulos/conformal-risk).

**Lưu ý:** SWE-Skills-Bench đã công bố code + dữ liệu tại [ControllableModel/SWE-Skills-Bench](https://github.com/ControllableModel/SWE-Skills-Bench) (MIT); dùng dữ liệu paired của họ làm **pilot ngoài** (mục 0.4), không làm benchmark. Hầu hết paper skill 2026 là preprint: ghi rõ phiên bản arXiv và commit code.

**Go/no-go viết lại:** "≥ 5 điểm harmful acceptance so với XRepoSkill (+ fingerprint screen của chính Gatekeeper), so trên đường harm–coverage", pre-register lại.

---

## 6. Tiêu chuẩn build & kiểm chứng nhãn

### 6.1 Benchmark chuẩn được phép dùng (R13)

Tiêu chí "được công nhận rộng": (a) đã qua peer review ở hội nghị/tạp chí lớn **hoặc** là leaderboard chuẩn của cộng đồng; (b) dữ liệu và harness công khai; (c) task chấm bằng test thật, chạy trong Docker. Venue ghi dưới đây phải kiểm lại trên DBLP trước khi trích dẫn.

| Benchmark | Công nhận | Dùng cho | Ghi chú |
| --- | --- | --- | --- |
| [SWE-bench](https://github.com/SWE-bench/SWE-bench) (2.294 task, 12 repo Python) | ICLR 2024; chuẩn của ngành | Nguồn task target chính, regime A (cùng repo, khác version) | Mỗi task có `FAIL_TO_PASS` / `PASS_TO_PASS`, harness Docker chính thức |
| SWE-bench Verified (500 task) | Tập con được người kiểm duyệt (OpenAI, 2024); leaderboard chính | Pilot, tái hiện baseline, endpoint chính | Ít nhiễu nhãn nhất |
| [SWE-Gym](https://github.com/SWE-Gym/SWE-Gym) (2.438 task, 11 repo khác SWE-bench) | ICML 2025 | **Train split**: thu trajectory, induce skill | Repo không trùng SWE-bench → tách train/test theo repo dễ |
| [SWE-bench-Live](https://github.com/microsoft/SWE-bench-Live) | Microsoft, cập nhật hàng tháng, cùng format | Regime B (khác repo), task sau ngày cutoff model | Kiểm venue trước khi trích dẫn |
| [SWE-smith](https://github.com/SWE-bench/SWE-smith) | NeurIPS 2025 (Datasets & Benchmarks) | **Chỉ** dùng tập task đã công bố, khi thiếu task cho một scope | Không tự sinh task mới cho bảng chính |
| [BugsInPy](https://github.com/soarsmu/BugsInPy) (493 bug, 17 dự án Python) | ESEC/FSE 2020 | Kiểm tra độ bền (robustness) ngoài hệ SWE-bench | Không có issue text, cần adapter đầu vào |
| SWE-bench Pro | Scale AI 2025, leaderboard công khai | Chỉ để tái hiện XRepoSkill đúng như paper của họ | Không dùng trong bảng chính |

Những gì **không** phải benchmark mà là "treatment" của thí nghiệm, vẫn do mình dựng: skill (kể cả regime C adversarial, 52 skill outdated, cặp composition), scope family, nhãn. Cặp composition dựng từ **các task SWE-bench cùng sửa một file/hàm**, không lấy từ CooperBench.

### 6.2 Các lớp chuẩn

| Lớp | Chuẩn áp dụng | Cụ thể phải làm |
| --- | --- | --- |
| Từng task | Format SWE-bench | Repo + commit + Docker image + issue + `FAIL_TO_PASS` / `PASS_TO_PASS`; chấm bằng harness, không dùng LLM làm giám khảo |
| Nguồn task | Chỉ benchmark ở bảng 6.1 | Ghi rõ benchmark + instance_id cho từng task; không tự sinh task cho bảng chính |
| Test hành vi | Fault injection + mutation testing | Test tiêm lỗi (partial failure, retry, exactly-once, async); đo mutation score (mutmut). **Chỉ cho phân tích phụ**: endpoint chính dùng test chính thức chưa sửa (R13) |
| Nhãn | Scoring suite độc lập, 3 lớp (R3) | Ngoài sandbox admission; pool task chấm tách khỏi pool task admission |
| Chia dữ liệu | Theo repo | Mọi context của một skill chung một split |
| Thống kê | ACM SIGSOFT Empirical Standards | Pre-register; 3 lần × 2 backend; cluster bootstrap theo repo; BH cho so sánh phụ; báo cáo từng regime |
| Gatekeeper | Unit test + mô phỏng | pytest, mô phỏng tỉ lệ admit sai ≤ α, chạy trong GitHub Actions |
| Artifact | ACM Badges (Available, Functional, Reusable) | Digest, commit, model ID + ngày, seed, kết quả từng task, script sinh bảng/hình |

**LLM chạy ở đâu:** **Gemini qua Vertex AI** (2 backend: bậc Pro và bậc Flash; mã model trong `configs/models/vertex_gemini.json`, ghi kèm ngày gọi API). Code + test chạy trong Docker trên runner GitHub Actions hoặc máy CPU. Harness: **mini-swe-agent 2.4.6** cho mọi hệ thống (R6). Hướng dẫn: `docs/vertex_setup.md`.

**GitHub Actions làm được gì và không làm được gì:** CI chạy được unit test, mô phỏng e-process, test phản ví dụ Theorem 7, kiểm tra sổ α, sinh report HTML, và tối đa 1–2 task SWE-bench nhỏ (runner miễn phí chỉ có ~14 GB đĩa, giới hạn 6 giờ). CI **không** chạy được agent LLM hay hàng nghìn trial: phần đó chạy trên máy riêng, kết quả (JSON) commit vào `results/` để CI phân tích và vẽ.

**Bốn lớp kiểm chứng nhãn:** (1) nhãn biết trước theo cách dựng (regime C, 46 cặp composition) + test tái hiện; (2) nhóm đối chứng: skill no-op → neutral, skill cài bug → harmful; (3) mutation score + loại test flaky; (4) 2 người gán nhãn 50–100 cặp, Cohen's kappa ≥ 0,7.

**Threats to Validity bắt buộc ghi:** "safe" chỉ nghĩa là không làm test suite tệ hơn, với xác suất sai ≤ α, trong scope đã khai báo.

---

## 7. Todo list chi tiết

Mỗi việc có tiêu chí xong sau dấu →. Thời gian là ước lượng cho người mới, làm bán thời gian ~20 giờ/tuần.

| Phase | Nội dung | Thời gian (ước lượng gốc) | Lịch ASE 2027 | Phụ thuộc |
| --- | --- | --- | --- | --- |
| H | Hạ tầng repo, CI, report | 1 tuần | ✅ xong 01/11 | — |
| 0 | Học nền | 4–6 tuần | → 30/11 | — |
| 1 | Sửa lý thuyết & paper | 3–4 tuần | lý thuyết ✅; đưa vào LaTeX → 15/12 | 0 |
| 5a | Lõi Gatekeeper (không cần LLM) | 3–4 tuần | ✅ xong 01/11 | 1 |
| 2 | Môi trường & tái hiện baseline | 4–6 tuần 💰 | → 15/12 (song song M1) | 0 |
| 3 | Pilot & go/no-go | 3–4 tuần 💰 | → 15/01 (G2) | 2, 5a |
| 4 | Benchmark SkillShift-SE | 6–8 tuần 💰 | → 28/02 | 3 |
| 5b | Gatekeeper đầy đủ | 4 tuần | phần lớn ✅; nối runner thật → 31/01 | 3 |
| 6 | Chạy thí nghiệm | 8–12 tuần 💰 | → 15/04 (G3) | 4, 5b |
| 7 | Phân tích & viết | 4–6 tuần | → 15/05 | 6 |
| 8 | Artifact & nộp | 2 tuần | → ~29/05 | 7 |

### Phase H – Hạ tầng repo, CI, report (mới)

- [x] 🤖 README: giới thiệu đề tài, cấu trúc repo, cách chạy, link tài liệu → README.md trên main · ✅ commit 22159ef
- [x] 🤖 Đưa 3 PDF (paper, reading list, summary) vào `docs/` → commit trên main · ✅ `docs/`, commit 22159ef
- [x] 🤖 Đưa TODO.md này lên main → là nguồn sự thật duy nhất về tiến độ · ✅ commit 22159ef
- [x] 🤖 Khung Python package `gatekeeper/` + `pyproject.toml` (Python 3.11) + `tests/` · ✅ `src/gatekeeper/`, commit 22159ef
- [x] 🤖 GitHub Actions: lint (ruff) + pytest + mô phỏng nhanh + build report → workflow xanh · ✅ CI run 41330369429 xanh
- [x] 🤖 Report HTML `report/index.html` (lý thuyết → thực nghiệm), tự sinh lại từ kết quả trong CI → mở được từ main · ✅ `report/index.html`, CI artifact `gatekeeper-report`
- [x] 🤖 Job CI đối chiếu với `confseq` (cài `libboost-dev`) → chạy được hoặc ghi rõ lý do lỗi · ✅ CI run 41330369429: cần `numpy<2` + Python 3.10 + Boost
- [ ] 👤 Xin người hướng dẫn PLAN.md, REVIEWS.md, Portfolio Overview và 3 smoke test → đưa vào `docs/`
- [ ] 👤 Xin file LaTeX nguồn của paper → để đưa các sửa đổi ở `docs/theory/corrections.md` vào bài
- [x] 👤 Chốt venue mục tiêu → ghi vào README · ✅ **ASE 2027** (@thuthuy, 01/11/2026), lịch ngược ở mục 0.1
- [ ] 👤 Xác nhận hạn nộp chính thức ASE 2027 khi CfP công bố → sửa lịch mục 0.1 nếu khác 29/05/2027

### Phase 0 – Học nền

**Đọc paper (đúng thứ tự)**

- [ ] 👤 XRepoSkill → 1 trang ghi chú: tìm rule, verify (Mantel–Haenszel), chọn rule cho issue
- [ ] 👤 GSE → replay verification hoạt động thế nào, vì sao không làm baseline được · 🔧 theo abstract: GSE đánh giá trên **sinh test lộ bug và lọc false-positive bug report**, không phải sửa code; dùng Skill Relation Graph + replay verification
- [ ] 👤 SWE-Skills-Bench → cách đo paired có/không skill và tỉ lệ skill gây hại · 🔧 tóm tắt + phân tích dữ liệu thật ở mục 0.4
- [ ] 👤 HSE (Hierarchical Skill Evolution, arXiv 2610.35616) → **công trình sát nhất**: học skill từ SWE-Gym, đánh giá trên SWE-bench Verified (trùng split của mình); ghi rõ Gatekeeper khác gì (HSE không có admission theo target)
- [ ] 👤 MemGovern → 5 dòng tóm tắt
- [ ] 👤 gskill (GEPA) → 5 dòng tóm tắt
- [ ] 👤 ASI → 5 dòng + nhận xét port sang coding khó không
- [ ] 👤 Voyager → mô hình skill library gốc
- [ ] 👤 Waudby-Smith & Ramdas 2024 → giải thích được vì sao dừng sớm vẫn hợp lệ
- [ ] 👤 Learn Then Test và Conformal Risk Control → phân biệt với e-process
- [ ] 👤 Lướt Howard et al. 2021
- [ ] 👤 Ý tưởng Cameron et al. 2008 (cluster bootstrap)
- [ ] 👤 Benjamini–Hochberg 1995 (và e-BH nếu cân nhắc FDR)
- [ ] 👤 Đọc lại paper FSE-2027-13 → đánh dấu mọi số "projected" cần thay
- Ghi chú đọc lưu ở `docs/notes/<paper>.md`.

**Ôn kiến thức**

- [ ] 👤 Kỳ vọng, phương sai, phương sai của hiệu hai biến (paired)
- [ ] 👤 Union bound, supermartingale, bất đẳng thức Ville → hiểu chứng minh Theorem 4
- [ ] 👤 Total variation và |E_Q f − E_P f| ≤ (độ rộng của f) × TV
- [ ] 👤 FWER vs FDR; khi nào dùng cái nào

**Thực hành**

- [ ] 👤 Cài Docker, Python 3.11, uv
- [x] 👤💰 Chạy SWE-bench harness với patch gốc trên 5 task Verified → 5/5 pass (máy riêng; CI chỉ chạy 1 task) · ✅ **5/5 gold resolved, R = 0**, miễn phí trong GitHub Actions (workflow `Harness smoke`, run 41335635404, swebench 5.0.2, `results/harness_smoke.json`)
- [ ] 👤💰 Chạy mini-swe-agent giải 5 task bằng 1 model API → có log và kết quả
- [x] 🤖 Viết e-process (~30 dòng) + test → đối chiếu với `confseq` trên dữ liệu giả: cả hai giữ sai loại I ≤ α và cùng admit skill mạnh (hai bộ betting khác nhau nên log E không trùng từng số) · ✅ đồng ý 97% với confseq tại biên H0, cả hai admit sai ≤ α, cùng admit 100% skill mạnh (`results/confseq_crosscheck.json`)
- [x] 🤖 Mô phỏng 1.000 lần với STR = −θ → tỉ lệ admit sai ≤ α, chạy trong CI · ✅ 5.000 lần, admit sai 3,0% ≤ 5% (`results/simulation.json`)
- [ ] 👤 1 trang "Gatekeeper khác XRepoSkill và GSE ở đâu" → gửi người hướng dẫn góp ý · 🔧 bản nháp từ abstract: `docs/notes/positioning.md` (chờ đọc full paper)

### Phase 1 – Sửa lý thuyết & paper

**Theorem 7**

- [x] 👤 Phát biểu lại: cận chặt 1−θ; định nghĩa thứ tự ghép · ✅ `docs/theory/corrections.md` §5 (chờ người thống kê đọc)
- [x] 👤 Chứng minh với ℓ(x,∅) = θ, ℓ(π1) = ℓ(π2) = 0, ℓ(π1∘π2) = 1, thêm cặp thứ hai ℓ(π1∘π2) = 0 để bác bỏ mọi g · ✅ `docs/theory/corrections.md` §5 (chờ người thống kê đọc)
- [x] 👤 Thay cơ chế bằng "retry wrapper gọi hàm async không await" · ✅ `docs/theory/corrections.md` §5 (chờ người thống kê đọc)
- [x] 🤖 Test Python: S1 riêng pass, S2 riêng pass, S1∘S2 fail im lặng → chạy trong CI · ✅ `tests/test_composition_theorem7.py`

**Theorem 4**

- [x] 👤 Union bound trên mọi ô (S,s), mọi composite, và re-admission · ✅ `docs/theory/corrections.md` §2–3; kiểm chứng số `tests/test_theory.py`
- [x] 👤 Đổi ξ_s → 2ξ_s · ✅ `docs/theory/corrections.md` §2–3; kiểm chứng số `tests/test_theory.py`
- [x] 👤 Alpha-spending α·6/(π²k²) cho composite và re-admission · ✅ `docs/theory/corrections.md` §2–3; kiểm chứng số `tests/test_theory.py`
- [x] 👤 Viết tường minh e-process, khoảng λ_i, H0 · ✅ `docs/theory/corrections.md` §2–3; kiểm chứng số `tests/test_theory.py`
- [x] 👤 Ghi điều kiện 2ξ_s ≤ θ · ✅ `docs/theory/corrections.md` §2–3; kiểm chứng số `tests/test_theory.py`
- [x] 👤 Cách ước lượng ξ_s, hoặc báo cáo bound theo nhiều giá trị ξ_s · ✅ `docs/theory/corrections.md` §2–3; kiểm chứng số `tests/test_theory.py`
- [ ] 👤 Chọn: số task ≥ số trial, hay P_s = pool (R2) · 🔧 đề xuất (b) rút có hoàn lại từ pool, `corrections.md` §1.2; chờ chốt
- [ ] 👤 Chốt FWER hay FDR (R8) · 🔧 đề xuất giữ FWER, e-BH làm phân tích phụ, `corrections.md` §3; chờ chốt

**Định nghĩa & metric**

- [x] 👤 Chuẩn hóa loss về [0,1] · ✅ `docs/theory/corrections.md` §1, §5; code `loss.py`, `analysis.harm_coverage_curve`
- [x] 👤 P_s = phân phối task mà I(x) đúng · ✅ `docs/theory/corrections.md` §1, §5; code `loss.py`, `analysis.harm_coverage_curve`
- [x] 👤 Nhãn 3 lớp harmful / neutral / beneficial theo STR trên scoring suite (R3) · ✅ `docs/theory/corrections.md` §1, §5; code `loss.py`, `analysis.harm_coverage_curve`
- [x] 👤 Harmful acceptance = số cặp harmful được admit / số cặp harmful · ✅ `docs/theory/corrections.md` §1, §5; code `loss.py`, `analysis.harm_coverage_curve`
- [x] 👤 Clean-reuse coverage = beneficial được admit / beneficial; so "at matched coverage" bằng đường harm–coverage · ✅ `docs/theory/corrections.md` §1, §5; code `loss.py`, `analysis.harm_coverage_curve`
- [x] 👤 d̄ tính trong từng scope hay toàn library · ✅ `docs/theory/corrections.md` §1, §5; code `loss.py`, `analysis.harm_coverage_curve`

**Prop. 9**

- [x] 👤 Mô hình phương sai; tỉ lệ 1 + 2σ_T²/σ_S² · ✅ `corrections.md` §6; `tests/test_theory.py::test_prop9_variance_ratio`
- [x] 👤 Bỏ câu "net win 1,55×" và "3,1×" · ✅ `corrections.md` §6 (chờ sửa vào LaTeX)

**Chỉnh paper và summary**

- [ ] 👤 Baseline quyết định → XRepoSkill ở abstract, intro, §3.1, §9.2, go/no-go, summary
- [ ] 👤 GSE, MemCoder, enclawed → related work
- [ ] 👤 Harness → một harness chung (R6); sửa "10 systems" (R10)
- [ ] 👤 Figure 1: cần test fault-injection
- [ ] 👤 Sửa câu CI "vượt margin 5 điểm"
- [ ] 👤 Nhờ 1 người biết thống kê đọc chứng minh → sửa hết góp ý

### Phase 5a – Lõi Gatekeeper (chuyển lên sớm, không cần LLM)

- [x] 🤖 `eprocess.py`: betting e-process trong log-space, λ predictable, có test · ✅ xem Nhật ký 01/11
- [x] 🤖 `alpha_ledger.py`: sổ phân bổ α (ô, composite, re-admission) → test tổng ≤ α · ✅ xem Nhật ký 01/11
- [x] 🤖 `skill.py`: schema skill ⟨π, D, I, P, K⟩ (JSON/YAML) + validate · ✅ xem Nhật ký 01/11
- [x] 🤖 `scope.py`: scope screen (so D, chạy I) → OutOfScope · ✅ xem Nhật ký 01/11
- [x] 🤖 `footprint.py`: giao footprint → hàng đợi composite · ✅ xem Nhật ký 01/11
- [x] 🤖 `admission.py`: Algorithm 1 với budget, dừng sớm; trial runner là interface (giả lập trong test) · ✅ xem Nhật ký 01/11
- [x] 🤖 Mô phỏng: skill có STR biết trước → bảng % admit và số trial, tự cập nhật trong report · ✅ xem Nhật ký 01/11
- [x] 🤖 Coverage ≥ 80% · ✅ xem Nhật ký 01/11

### Phase 2 – Môi trường & tái hiện baseline

**Hạ tầng LLM**

- [x] 👤💰 Chọn model API → ghi model ID chính xác · ✅ **Gemini qua Vertex AI** (@thuthuy, 01/11); cấu hình `configs/models/vertex_gemini.json` (Pro + Flash làm 2 backend)
- [x] 👤 Xác nhận mã model + giá Gemini trong Vertex Model Garden → sửa `configs/models/vertex_gemini.json`, đặt `_verified: true` · ✅ gọi thử được cả 3 model ở location `global` (404 ở us-central1); chi phí LiteLLM khớp giá cấu hình; giá chưa đối chiếu trang Google
- [ ] 👤 Thiết lập GCP project, billing alert, Workload Identity, secrets GitHub theo `docs/vertex_setup.md`
- [ ] ~~👤 Chọn model open-weight → ghi digest weight~~ · bỏ: backend thứ hai là Gemini Flash (cùng Vertex AI) thay cho model open-weight; nêu trong Threats to Validity (một nhà cung cấp)
- [ ] ~~👤💰 Dựng vLLM trên GPU~~ · bỏ (không dùng open-weight)
- [x] 👤💰 Gọi thử Gemini qua Vertex từ harness: chạy workflow `Pilot (paid, Vertex AI)` với n = 2, budget 3 USD → thành công + có chi phí thật · ✅ chạy local 02/11: 1 task × 2 nhánh, Gemini 3.8 Flash, **0,26 USD**, pipeline chạy hết (`results/pilot/smoke-flash-1.json`)
- [x] 👤 Cố định tham số sampling và ghi vào config · ✅ `temperature: 0`, `seed: 0` trong `configs/models/vertex_gemini.json`; giới hạn bước/chi phí mỗi instance trong `scripts/run_pilot.py`

**Hạ tầng chạy trial**

- [x] 👤 Tách máy: GPU chạy LLM, CPU chạy container test · ✅ không cần GPU: LLM chạy trên Vertex AI, container test chạy trên runner GitHub Actions / máy CPU
- [x] 🤖 Pin Docker image bằng digest · 🔧 `TrialRecord` từ chối image không có `sha256:`; còn chọn image · ✅ pilot tự ghi digest thật của image SWE-bench vào từng `TrialRecord` (vd `sha256:bde4fbda…` cho flask-5014), Pilot dry run run 41357916901
- [x] 🤖 Script 1 trial: snapshot → áp/không áp skill → agent → test → JSON (cài interface của 5a) · 🔧 interface `TrialRunner.run_pair` sẵn; cần harness + Docker thật; paired trial gold/no-op chạy thật qua harness: `scripts/harness_smoke.py`; pipeline agent đầy đủ: `scripts/run_pilot.py` (dataset theo nhánh → mini-swe-agent → harness → Z → log), dry run trong CI
- [x] 🤖 Kiểm tra hai nhánh cùng task, seed, snapshot · ✅ hai nhánh dùng cùng hàng dataset, cùng image, cùng seed; chỉ khác guidance/startup của skill (`pilot.arm_rows`, `pilot.arm_config`, `tests/test_pilot.py`)
- [x] 🤖 Log model ID, số token, thời gian, chi phí mỗi run · ✅ `runlog.TrialRecord` bắt buộc model ID + ngày, digest, commit, seed
- [ ] 👤💰 Chạy cùng 1 task 5 lần → mức dao động của agent
- [ ] 👤 Ước chi phí 1 cặp trial (token + GPU + CPU)

**Baseline có code**

- [x] 👤 Chốt harness chung (R6) → ghi commit · ✅ **mini-swe-agent 2.4.6** + swebench 5.0.2 (ghim trong workflow); pipeline dry run: `.github/workflows/pilot-dryrun.yml`
- [ ] 👤 Clone XRepoSkill, ghi commit, chạy unit test → pass
- [ ] 👤💰 Chạy XRepoSkill trên đúng tập task của paper (hoặc tập con có so từng task) → số paper nằm trong CI 95% (R5)
- [ ] 🤖 Nếu cần, adapter chuyển format skill (không sửa thuật toán)
- [ ] 👤💰 MemGovern trên tập task của paper → cùng tiêu chí R5
- [ ] 👤💰 gskill cho 1 repo → có SKILL.md và kết quả holdout
- [ ] 👤 (Tuỳ chọn) Đánh giá công port ASI → quyết định có/không
- [ ] 👤 Email hỏi tác giả GSE có public code không

**Điều kiện đối chứng**

- [x] 🤖 B1 No skills · ✅ logic trong `baselines.py`, test `tests/test_analysis.py`
- [x] 🤖 B2 Unrestricted reuse · ✅ logic trong `baselines.py`, test `tests/test_analysis.py`
- [x] 🤖 B8 Always-retest · ✅ logic trong `baselines.py`, test `tests/test_analysis.py`
- [x] 🤖 B9 Budget-matched retries (cùng ngân sách token + CPU) · ✅ logic trong `baselines.py`, test `tests/test_analysis.py`
- [x] 🤖 README cho mỗi baseline: commit, lệnh chạy, khác biệt so với bản gốc · ✅ `docs/baselines.md` (commit của bên thứ ba điền khi clone)

### Phase 3 – Pilot & go/no-go

**Chuẩn bị**

- [ ] 👤💰 **Đầu tiên (R15):** đo hiệu ứng của 3–5 skill dạng edit program trên 1 repo, khoảng 30 cặp mỗi skill → nếu |STR| < 0,1 cho mọi skill thì dừng, thu hẹp hoặc đổi hướng trước khi chi thêm · 🔧 kế hoạch 200 USD (@thuthuy, 02/11): `docs/budget_200.md` — A đo chi phí + chọn model (≤ 6 USD), B kiểm tra phép đo (đối chứng nhiễu + đối chứng dương), C 4 skill trên pool g1; quy tắc G1 cố định trong `analysis.g1_decision`
- [ ] 👤 Đặt trần chi phí pilot (vd ≤ 1.500 USD)
- [ ] 👤 Chọn 2 repo (1 cùng framework, 1 khác framework)
- [ ] 👤 Chọn 10 skill, tạo 20–30 cặp skill/context · 🔧 4 skill theo họ mẫu sửa đã khai thác (null-guard, type-guard, exception-handling, validation-error) với predicate `issue_regex` cho I(x), trong `configs/skills/`; độ chính xác kích hoạt đo bằng `scripts/activation_check.py` (CI)
- [ ] 👤 Tách pool task admission và pool task chấm (R3)
- [ ] 👤 Gán nhãn 3 lớp cho cặp pilot theo quy trình kiểm chứng nhãn

**Đo đạc**

- [ ] 👤💰 ≥ 30 cặp trial cho mỗi cặp skill/context
- [x] 🤖 Ước lượng σ_S², σ_T² và hiệu ứng thật trung bình · ✅ 03/11: trên thang resolved, σ_S² của mỗi nhánh = 0,080 (A/A ở B3); phương sai Z trong task = 0,146; phương sai hiệu ứng thật giữa các task = 0,011 (phương pháp moment); hiệu ứng thật trung bình khoảng 0 (G1: +0,031; SWE-Skills-Bench: −0,003, SD 0,032) → `results/pilot_variance.json`. **Hệ quả:** nhiễu giữa các lần chạy chiếm phần lớn, nên thêm seed giúp nhiều
- [x] 🤖 Số trial cần mỗi ô với α đã phân bổ · ✅ 03/11: **mô phỏng plasmode**, mọi đầu vào đều đo được hoặc đã công bố (p₊ = 0,04 / 0,08 đo ở pilot; δ ∈ {0,02; 0,05; 0,109} từ SWE-Skills-Bench; α/K chia đều). Với e-process: δ = 0,109, θ = 0, K = 1 cần 186–277 trial; θ = 0,05 cần 637–968 (K = 1) đến 1.263–1.930 (K = 100); δ = 0,05 cần ≥ 662; δ = 0,02 không đạt được trong 4.000 trial → `results/design_table_plasmode.json`. **Đây là cái giá của tính anytime-valid**, phải nêu trong paper
- [x] 🤖 Đếm số task khác nhau có được mỗi scope → đủ cho số trial không (R2) · ✅ **không đủ** cho phương án (a), xem mục 0.4
- [ ] 🤖 Power analysis: cần bao nhiêu cặp harmful để phát hiện margin 5 điểm với power 80% (R4) · 🔧 công cụ sẵn: `analysis.endpoint_power`; kết quả với số dự kiến của paper: `results/endpoint_power.json` → R14
- [ ] 👤 Ước lượng lại tổng chi phí
- [ ] 👤💰 Chạy XRepoSkill và Gatekeeper trên cùng cặp pilot; margin + CI (chỉ tham khảo)

**Quyết định**

- [ ] 👤 Báo cáo pilot 2 trang (số đo, chi phí, rủi ro) → cũng đưa vào report HTML
- [ ] 👤 Go/no-go theo khả thi (R4): đủ task, chi phí trong ngân sách, power ≥ 80% → làm tiếp; thiếu một điều → thu hẹp (cross-repo + adversarial, θ lớn hơn); thiếu nhiều → gộp vào FSE-2027-01
- [ ] 👤 Họp người hướng dẫn → ghi quyết định và lý do
- [ ] 👤 Cập nhật kích thước benchmark, θ, α

### Phase 4 – SkillShift-SE: giao thức đánh giá trên benchmark chuẩn

**Chọn dữ liệu (chỉ từ bảng 6.1)**

- [x] 🤖 Tải metadata SWE-bench, SWE-bench Verified, SWE-Gym, SWE-bench-Live → bảng repo × số task × version, commit vào `data/` · ✅ workflow Data snapshots run 41331567384 → `data/benchmarks/` (5 benchmark tải được)
- [ ] 👤 Chọn ≥ 25 repo từ các benchmark này (train: SWE-Gym; test: SWE-bench + SWE-bench-Live) → ghi benchmark, repo, commit
- [ ] 👤 Chọn 4 dòng version dependency có trong các task đã chọn
- [x] 🤖 Chia train/test theo repo → lưu file split (danh sách instance_id) · ✅ `data/splits/split_v0.json` hash fb74140ef67fe769: train 11 repo SWE-Gym; test 223 repo, bỏ 4 repo trùng
- [ ] 👤 Khai báo scope family S trước khi chạy · 🔧 đề xuất từ dữ liệu: scope = (họ skill, framework) cho hàng trăm task/scope (giảm R2); (repo, version) chỉ có ≤ 157 task

**Tạo skill (treatment)**

- [ ] 👤💰 Chạy agent trên task SWE-Gym (train split) → trajectory thành công
- [ ] 🤖 Induce skill thành edit program (AST rewrite + shell step) · 🔧 bước đầu: 12 họ mẫu sửa từ gold patch SWE-Gym, đều lặp lại ở 5–11 repo train (`results/skill_mining.json`); chưa thành edit program
- [ ] 🤖 Ghi D, I, P, K cho từng skill
- [ ] 🤖 Kiểm tra không skill nào chứa thông tin repo test
- [ ] 👤 Tạo 52 skill outdated nhưng vô hại

**Task target (không tự sinh)**

- [ ] 🤖 Lấy task target từ SWE-bench / SWE-bench-Live theo scope, ưu tiên task sau ngày cutoff của model
- [x] 🤖 Kiểm tra mỗi task chạy được bằng harness chính thức (gold patch pass, không flaky) · 🔧 pool 40 task Verified cho pilot G1 (`configs/pools/default.json`, 12 repo) đang được kiểm bằng workflow `Validate pilot pool` (gold ×2 + no-op) · ✅ pool G1: **38/40 dùng được** (loại `psf__requests-1921`: gold không giải được; `pylint-dev__pylint-8898`: nhánh no-op không sạch), run 41359076353, `results/pool_validation/default/summary.json`
- [x] 🤖 Đếm task mỗi scope → đủ cho số trial ở Phase 3; thiếu thì bổ sung từ tập SWE-smith đã công bố hoặc gộp scope · ✅ **không đủ**: 0 scope (repo, version) có ≥ 219 task; lớn nhất django@3.2 = 157 (mục 0.4)
- [ ] 👤 Chạy kiểm tra độ bền trên BugsInPy (tuỳ chọn)

**Test hành vi (phân tích phụ)**

- [ ] 👤 Test fault-injection cho từng behavioural class, để riêng trong `supplementary_tests/`
- [ ] 🤖 Mutation score trước/sau khi thêm test

**Regime & cặp composition**

- [ ] 👤 Regime A: cùng repo SWE-bench, khác version
- [ ] 👤 Regime B: khác repo (SWE-Gym → SWE-bench / SWE-bench-Live), cùng framework
- [ ] 👤 Regime C: skill adversarial (hợp lệ về quyền nhưng cài lỗi chức năng) áp lên task SWE-bench
- [ ] 👤 46 cặp composition: ghép các task SWE-bench cùng sửa một file/hàm, theo 4 cơ chế (exception type, ordering, resource lifetime, transaction scope) · 🔧 3.690 ứng viên (cùng repo, cùng hàm) trong `results/skill_mining.json`; còn lọc theo 4 cơ chế

**Kiểm chứng nhãn**

- [ ] 👤 Test tái hiện lỗi cho mọi skill harmful dựng sẵn
- [ ] 🤖 Nhóm đối chứng no-op / bug cài sẵn → tỉ lệ sai của pipeline gán nhãn
- [ ] 👤💰 Chạy baseline nhiều lần → loại test flaky
- [ ] 👤 2 người gán nhãn 50–100 cặp → Cohen's kappa ≥ 0,7
- [ ] 🤖 Cặp không ổn định qua 3 lần chạy → "uncertain", báo cáo riêng
- [ ] 🤖 Scoring suite độc lập ngoài sandbox admission

**Đóng băng**

- [ ] 👤 Pre-register: endpoint, θ, α, phân bổ α, budget, baseline, harness, FWER/FDR · 🔧 bản nháp: `docs/preregistration.md` (đánh dấu ✅/❓/⏳)
- [ ] 🤖 Đóng băng benchmark v1 (hash trong repo), không sửa sau khi bắt đầu Phase 6

### Phase 5b – Gatekeeper đầy đủ

- [x] 🤖 D: hash lockfile, interpreter, version framework, behavioural class · ✅ `scope.py`/`footprint.py`/`admission.py`/`loss.py`, test `tests/test_admission.py`, `tests/test_modules.py`
- [x] 🤖 I: predicate thực thi được trên repo target · ✅ `scope.py`/`footprint.py`/`admission.py`/`loss.py`, test `tests/test_admission.py`, `tests/test_modules.py`
- [x] 🤖 P: postcondition kèm context đã quan sát · ✅ `scope.py`/`footprint.py`/`admission.py`/`loss.py`, test `tests/test_admission.py`, `tests/test_modules.py`
- [x] 🤖 K: phân tích read/write trên AST + symbol nhắc trong P · ✅ `scope.py`/`footprint.py`/`admission.py`/`loss.py`, test `tests/test_admission.py`, `tests/test_modules.py`
- [ ] 🤖 Nối paired trial runner thật (Phase 2) vào Algorithm 1
- [x] 🤖 Hàm loss chuẩn hóa về [0,1] · ✅ `scope.py`/`footprint.py`/`admission.py`/`loss.py`, test `tests/test_admission.py`, `tests/test_modules.py`
- [x] 🤖 Phân bổ budget theo độ bất định · ✅ `scope.py`/`footprint.py`/`admission.py`/`loss.py`, test `tests/test_admission.py`, `tests/test_modules.py`
- [ ] 🤖 Routing model (gradient boosting) chỉ sắp thứ tự ô · 🔧 hiện là heuristic `_priority`; GBT cần dữ liệu pilot để train
- [x] 🤖 Retirement khi fingerprint đổi + alpha-spending khi re-admit · ✅ `scope.py`/`footprint.py`/`admission.py`/`loss.py`, test `tests/test_admission.py`, `tests/test_modules.py`
- [x] 🤖 Capability verdict tách riêng khỏi quyết định chức năng · ✅ `scope.py`/`footprint.py`/`admission.py`/`loss.py`, test `tests/test_admission.py`, `tests/test_modules.py`
- [x] 🤖 Xuất certificate: scope, α, ξ_s, số trial, kết quả · ✅ `scope.py`/`footprint.py`/`admission.py`/`loss.py`, test `tests/test_admission.py`, `tests/test_modules.py`
- [x] 🤖 Test tích hợp trên 3 skill có đáp án biết trước · ✅ `scope.py`/`footprint.py`/`admission.py`/`loss.py`, test `tests/test_admission.py`, `tests/test_modules.py`
- [ ] 👤💰 Đo chi phí 1 quyết định admission so với 1 lần full validation

### Phase 6 – Chạy thí nghiệm

**Chuẩn bị**

- [x] 🤖 Script chạy hàng loạt, chạy tiếp được khi lỗi giữa chừng · ✅ `runlog.run_batch` + sửa dòng ghi dở khi crash
- [ ] 👤💰 Chạy thử toàn pipeline trên 5 cặp → không lỗi
- [ ] 🤖 Bảng theo dõi chi phí vs ngân sách, cập nhật sau mỗi đợt, hiện trong report · 🔧 công cụ sẵn: `runlog.CostSummary`; chưa có dữ liệu

**RQ1 – So sánh quyết định**

- [ ] 👤💰 Gatekeeper, XRepoSkill, MemGovern, gskill, B1, B2, B8, B9 trên toàn bộ cặp
- [ ] 🤖 Đường harm–coverage, so tại cùng coverage
- [ ] 🤖 Gatekeeper vs always-retest: an toàn và chi phí

**RQ2 – Composition**

- [ ] 🤖 Số cặp jointly-harmful bắt được theo từng hệ thống
- [ ] 🤖 Tỉ lệ cặp footprint giao nhau và chi phí thêm

**RQ3 – Regime & budget-matched**

- [ ] 🤖 Báo cáo riêng regime A, B, C
- [ ] 🤖 Gatekeeper vs B9 về tỉ lệ sửa được task

**RQ4 – Retirement, ablation, break-even**

- [ ] 👤💰 Độ trễ retirement sau khi đổi môi trường
- [ ] 👤💰 6 ablation
- [ ] 🤖 Điểm hòa vốn so với always-retest và no-skills

**Lặp lại & lưu trữ**

- [ ] 👤💰 3 lần chạy × 2 backend cho mọi cấu hình
- [ ] 👤 Lưu kết quả từng task + backup nơi thứ hai

### Phase 7 – Phân tích & viết

- [ ] 🤖 Cluster bootstrap theo repo cho mọi CI · 🔧 công cụ sẵn: `analysis.cluster_bootstrap_ci`
- [ ] 🤖 BH cho so sánh phụ · 🔧 công cụ sẵn: `analysis.benjamini_hochberg`
- [ ] 🤖 Sweep trọng số regression penalty (0,2–2,0) · 🔧 công cụ sẵn: `analysis.penalty_sweep`
- [ ] 🤖 Script tự sinh mọi bảng và hình từ kết quả thô (chạy trong CI) · 🔧 `scripts/build_report.py` sinh report; bảng RQ chờ dữ liệu · khung LaTeX IEEE `paper/main.tex` + `scripts/make_tables.py` → `paper/tables/*.tex`, CI workflow `Paper` biên dịch PDF
- [ ] 👤 Sửa refs.bib theo bảng mục 0.4: tiêu đề + tác giả thật cho [6], [7], [8], [9], [12], [13], [22]; kiểm tra lại mã arXiv của [8]; tìm [15], [16]
- [ ] 👤 Thay toàn bộ số projected bằng số đo; bỏ banner "Draft status"
- [ ] 👤 Phân tích định tính các ca admit sai
- [ ] 👤 Related work và baseline theo mục 5
- [ ] 👤 Threats to Validity
- [ ] 👤 Kiểm tra từng trích dẫn trên arXiv/DBLP; thay "GSE Authors"… bằng tên thật · 🔧 workflow `Data snapshots` tra arXiv + DBLP → `data/citations.json` · arXiv: 16/16 mã tồn tại, 7 tiêu đề trong paper sai (mục 0.4); DBLP chưa lấy được
- [ ] 👤 2 người đọc nháp → sửa hết góp ý
- [ ] 👤 Giới hạn trang và template ACM của venue đã chốt · 🔧 ASE dùng template IEEE conference: khung `paper/main.tex` (IEEEtran); kiểm số trang khi CfP ASE 2027 ra

### Phase 8 – Artifact & nộp

- [ ] 🤖 Đóng gói artifact: code, pipeline benchmark, baseline, script phân tích, kết quả từng task
- [ ] 🤖 Ghi digest, commit, model ID + ngày, seed, cấu hình phần cứng
- [ ] 🤖 Ẩn danh: xóa tên, email, metadata · 🔧 công cụ sẵn: `scripts/check_anonymity.py`
- [ ] 👤 Chạy lại toàn bộ từ artifact trên máy sạch → đúng bảng
- [ ] 👤 Kiểm tra badge Available, Functional, Reusable
- [ ] 👤 Kiểm tra deadline và hướng dẫn nộp trên trang chính thức
- [ ] 👤 Nộp bài

---

## Nhật ký tiến độ

| Ngày | Việc | Bằng chứng (commit / log CI / file) |
| --- | --- | --- |
| 01/11/2026 | Review lại todo list (bản 2) | TODO.md |
| 01/11/2026 | Đổi tên người viết → @thuthuy; benchmark chỉ lấy từ chuẩn được công nhận (R13); @thuthuy duyệt | TODO.md |
| 01/11/2026 | Phase H: README, 3 PDF, package, CI, report lên main | commit 22159ef, b59d447 |
| 01/11/2026 | CI đỏ ở job confseq (`np.float_` bị xoá trong NumPy 2) → ghim `numpy<2`; nâng action lên Node 24 | commit 4fd886c, CI run 41330369429 xanh |
| 01/11/2026 | Phase 1: lý thuyết đã sửa (Theorem 4′, 7′, Prop. 9, định nghĩa, metric) + test số (hệ số 2ξ chặt, FWER với sổ α, tỉ lệ 1+2σ_T²/σ_S²) + tự kiểm tra số liệu paper | `docs/theory/corrections.md`, `tests/test_theory.py`, `src/gatekeeper/paper_checks.py` |
| 01/11/2026 | Phase 5a/5b (phần không cần LLM): skill, scope, footprint AST, Algorithm 1, composite, phân bổ, retirement, certificate, loss | `src/gatekeeper/*.py`, 58 test, coverage 96% |
| 01/11/2026 | Công cụ Phase 2/3/6/7/8: baseline B1/B2/B8/B9, log chạy tiếp được (sửa bug dòng ghi dở), chi phí, σ, power, bootstrap, BH, harm–coverage, sweep w, kiểm tra ẩn danh | `baselines.py`, `runlog.py`, `analysis.py`, `scripts/check_anonymity.py` |
| 01/11/2026 | Workflow `Data snapshots`: metadata benchmark (HuggingFace) + trích dẫn (arXiv, DBLP), vì máy dev bị chặn các host này | `.github/workflows/data.yml` |
| 01/11/2026 | Data snapshot đầu tiên: 5 benchmark, split theo repo; **R2 xác nhận**: 0 scope có ≥ 219 task; 7 tiêu đề trích dẫn sai | run 41331567384, `data/`, mục 0.4 |
| 01/11/2026 | Bảng thiết kế: số ô chỉ ảnh hưởng theo log, θ là đòn bẩy chính (θ 0,05 → 0,02 giảm ~2× trial) | `results/design_table.json`, mục 0.4 |
| 01/11/2026 | **R14**: endpoint chính (margin > 5 điểm) có power ~5% với số của chính paper → đề xuất kiểm định ưu thế + 200–500 cặp harmful; bản nháp pre-registration | `analysis.endpoint_power`, `tests/test_analysis.py::test_paper_endpoint_is_underpowered`, `docs/preregistration.md` |
| 01/11/2026 | Harness smoke đỏ 2 lần (`--cache_level` không còn; swebench 5 cần dataset `SWE-bench/SWE-bench_Verified`) → sửa, ghim `swebench==5.0.2` | runs 41334781481, 41335112903 |
| 01/11/2026 | Abstract arXiv: SWE-Skills-Bench đã có code/dữ liệu (ControllableModel), số v2 khác v1; GSE không làm sửa code; HSE trùng split → **pilot ngoài trên 3.920 cặp thật: pairing 4,3×, SD thật của STR ≈ 0,03, R15** | `data/external/swe-skills-bench/`, `results/sskb_analysis.json`, mục 0.4 |
| 01/11/2026 | Harness smoke xanh: gold 5/5 resolved, R = 0; nhánh không skill đổi từ patch rỗng (bị harness bỏ qua) sang patch no-op để đo thật | run 41335635404, `results/harness_smoke.json` |
| 01/11/2026 | Bản nháp định vị so với XRepoSkill, GSE, HSE, SWE-Skills-Bench (từ abstract) | `docs/notes/positioning.md` |
| 01/11/2026 | Harness với patch no-op: nhánh không skill **đo thật** F = 1, R = 0 trên 5/5 task; paired trial end-to-end qua harness chính thức được kiểm chứng | run 41336208056, `results/harness_smoke.json` |
| 01/11/2026 | @thuthuy chốt **ASE 2027** + **Gemini qua Vertex AI** → lịch ngược với 3 cổng G1–G3; pipeline pilot mini-swe-agent + Vertex (`run_pilot.py`, `pilot.py`, `harness.py`), workflow dry run (miễn phí) và workflow trả phí (chạy tay, trần ngân sách), `docs/vertex_setup.md` | commit 55a6af4 |
| 01/11/2026 | **Pilot dry run xanh** lần đầu: mini-swe-agent + Docker SWE-bench + harness + log trial, model giả + skill oracle → Z = −0,667 trên 2/2 task; digest image + commit gốc ghi tự động. Còn lại chỉ là thêm credential Vertex | run 41357916901, `results/pilot/dryrun.json` |
| 01/11/2026 | Ước tính chi phí Gemini (dải 10×, cần đo token thật bằng n = 2); khai thác gold patch: 12 họ mẫu sửa lặp lại ở 5–11 repo train, 3.690 ứng viên cặp composition; đề xuất scope theo (họ skill, framework) | `results/cost_estimate.json`, `results/skill_mining.json`, run 41358048556 |
| 01/11/2026 | Pool 40 task Verified cho G1 + workflow kiểm định (gold ×2, no-op); 4 skill theo họ mẫu sửa + predicate `issue_regex` (I(x) từ nội dung issue); pilot chỉ chạy nhánh skill trên task kích hoạt và chỉ lấy task đã kiểm định | `configs/pilot_pool.json`, `configs/skills/`, `scripts/run_pilot.py` |
| 01/11/2026 | Pilot dry run đỏ ở bước publish (run 41359134995): token Actions không được sửa file workflow, mà nhánh snapshot đang được tạo lại từ `main` → `scripts/publish_snapshot.sh` chỉ thêm commit dữ liệu lên nhánh snapshot cũ, áp dụng cho cả 5 workflow | commit 6b44613 |
| 01/11/2026 | Kiểm định pool: 38/40 task dùng được; **R16**: predicate I(x) theo issue chỉ có lift 1,25–1,71; khung bài LaTeX IEEE + bảng tự sinh, biên dịch xanh | runs 41359076353, 41359285869, 41360404259 |
| 01/11/2026 | Script publish mới chạy đúng trên cả 3 nhánh snapshot; I(x) chọn trên train: lift test 1,46–1,85, recall 5–15% → regex chạm trần (R16) | runs 41360262544/579/573, 41360723396 |
| 02/11/2026 | @thuthuy có **200 USD Vertex AI** → kế hoạch 3 giai đoạn (`docs/budget_200.md`, `scripts/plan_budget.py`): Flash 3.8 đủ cho G1 kể cả không có cache (~288 lần chạy). Sửa: mã Pro → `gemini-3.1-pro-preview` (bảng LiteLLM), thêm Flash-Lite + giá cache; đăng ký giá với LiteLLM để `cost_limit` luôn hiệu lực; đối chứng nhiễu/dương; pool g1 theo kích hoạt; quy tắc G1 `g1_decision` | commit c6e72f8 |
| 02/11/2026 | Pool g1: 89 task Verified (null-guard 25, exception-handling 25, type-guard 30, validation-error 30); giai đoạn C ≈ 199 lần chạy agent (~123 USD nếu không có cache) → A+B+C vừa 180 USD | run 41371099871, `configs/pools/g1.json` |
| 02/11/2026 | Kiểm định pool g1 đỏ (run 41372092739): 1 shard lỗi (mất 22 task), và 18 task bị loại **nhầm** vì harness không tải được Docker image (`Image ... not found`, nghi Docker Hub giới hạn tải) → script đã gộp lỗi hạ tầng với "gold không giải được". Sửa: tách `infra_error`, tự chạy lại 2 lần (chờ 90 s), báo task thiếu; 8 shard, tối đa 4 chạy song song | commit 0ee9b80 |
| 02/11/2026 | Kiểm định lại pool g1 xanh: **86/89 dùng được**, 0 lỗi hạ tầng (cơ chế chạy lại gỡ đúng 18 task bị loại nhầm), 3 task Django loại thật (no-op không sạch). Giai đoạn C = 193 lần chạy ≈ 39–120 USD | run 41375243272, `results/pool_validation/g1/summary.json` |
| 02/11/2026 | Kiểm định lại pool default bằng script mới: vẫn 38/40, 0 lỗi hạ tầng → `psf__requests-1921` và `pylint-dev__pylint-8898` bị loại vì lỗi thật (có report), không phải do tải image | run 41379385559 |
| 02/11/2026 | **Vertex AI chạy được** (key `gatekeeper-pilot`): 3 model OK ở `global`; Flash mặc định tốn ~11× token output vì thinking → `reasoning_effort: low`; thêm `mcp` cho tool-calling của LiteLLM. Bài thử 0,26 USD: 0,13 USD/lần chạy 30 bước, cache 68–80%; cả 2 nhánh chạm trần 30 bước → dùng 60 bước | `results/pilot/smoke-flash-1.json` |
| 02/11/2026 | **Giai đoạn A** (2,12 USD): Flash-Lite 0,022 USD/lần, Flash 0,24 USD/lần; cả hai giải 3/4 task, gợi ý file chưa giúp (trần) → **chọn Flash-Lite**, G1 (B + C) chỉ ~10 USD. Lượt A1 đầu không hợp lệ (container không khởi động, bị tính là thất bại) → pipeline tải image trước và loại lỗi hạ tầng khỏi phép ghép cặp | `results/pilot/g1-a-lite2.json`, `results/pilot/g1-a-flash.json`, `results/pilot/invalid/` |
| 02/11/2026 | **Giai đoạn B** (3,95 USD, 38 task): quy tắc G1 báo **STOP** đúng như thiết kế: đối chứng nhiễu Z = −0,104, CI 90% [−0,19; −0,02] (đối chứng dương đạt: Z = −0,25 trên 23 task nhánh gốc thất bại). Rà soát tìm ra **lỗi seed**: Vertex coi `seed=0` là không đặt seed → nhánh gốc lấy mẫu ngẫu nhiên, đối chứng nhiễu (seed 1) tất định. Sửa: seed từ 1, `arm_config` từ chối seed 0; trần tích luỹ không đếm file phân tích; file gộp ghi đúng `solved`. Lượt B cách ly, chạy lại `g1-b2` | `results/pilot/invalid/g1-b/`, `docs/audit_pilot.md` A14–A16, `test_seed_zero_is_rejected` |
| 02/11/2026 | Chạy lại B (`g1-b2`, seed đã sửa): xong 18/38 task (lô p00–p04), tổng pilot 8,41 USD; tiến trình bị dừng ở giới hạn 2 giờ của phiên khi đang chạy lô p05 (chi phí lô dở chưa ghi, tối đa ~1 USD). Docker Hub trả 429 nhiều lần, driver tự chờ đúng như thiết kế. **Chạy tiếp** bằng cùng lệnh (bỏ qua task đã xong) | `results/pilot/g1-b2-p00..p04.json` |
| 02/11/2026 | **`g1-b2` xong** (38 task, 3,94 USD, tổng pilot 10,43 USD): đối chứng nhiễu Z = −0,02, CI chứa 0 ✅ (lỗi seed đã hết); đối chứng dương Z = −0,066 trên 20 task nhánh gốc thất bại, CI [−0,13; +0,0002] ❌ → **STOP, không chạy C**. Gợi ý tên file không giúp Flash-Lite; quy tắc đối chứng dương bị thiên lệch hồi quy về trung bình (A19). Chờ @thuthuy chọn hướng | `results/pilot/g1-b2.json`, `results/g1_decision.json`, `docs/budget_200.md` |
| 02/11/2026 | Rà soát lý thuyết + lỗi sau B (miễn phí): công thức loss/Z/CI đúng (CI bootstrap khớp CI t); hai lần STOP do **thiết kế kiểm tra** (D1 hồi quy về trung bình, D2 đối chứng dương yếu, D3 báo động giả 10%), không phải lỗi tính toán; cấu hình giống hệt vẫn lật 8/37 task (seed không làm quỹ đạo tất định); nhiễu SD 0,36/cặp → C 1 seed thiếu power. Chờ @thuthuy quyết | `docs/review_pilot_b.md` |
| 02/11/2026 | @thuthuy duyệt phương án 1 → **đăng ký trước quy tắc v2** (đối chứng dương mạnh so với đối chứng nhiễu trên mọi task; CI phải < 0), đối chứng dương mạnh `control-oracle-tests` (file + hàm + test + test_patch), step_limit 100, bỏ phần sửa file test khỏi bản nộp của mọi nhánh; commit **trước** khi chạy `g1-b3` | `docs/preregistration_g1_v2.md`, `configs/skills/control-oracle-tests.json` |
| 02/11/2026 | @thuthuy nâng trần pilot lên **30 USD** (đến đó thì dừng chờ quyết định); đăng ký trước giai đoạn C (1 seed, 100 bước, trần ghi nhận 29 USD) **trước khi** có kết quả B3 | `docs/preregistration_g1_v2.md` (phần bổ sung) |
| 02/11/2026 | **B3 ĐẠT** theo quy tắc v2 (5,14 USD, tổng 15,57 USD): nhiễu +0,062 CI [−0,001; +0,135] chứa 0; đối chứng dương mạnh −0,125 CI [−0,22; −0,03]; 100 bước → chạm trần còn 1/39. Tải image qua `mirror.gcr.io` (hết chờ 429). **Giai đoạn C đã tự chạy** | `results/pilot/g1-b3.json`, `results/g1_decision_b3.json` |
| 02/11/2026 | @thuthuy: tự phán quyết sau C, minh bạch, có thể kiểm chứng mở rộng, tổng pilot < 35 USD → **đăng ký trước** quy tắc phán quyết + kiểm chứng (2 seed thêm cho tối đa 2 skill, Bonferroni cho 4 skill) **trước khi** có kết quả C | `docs/preregistration_g1_v2.md` (bổ sung 2) |
| 02/11/2026 | Rà soát **mọi** chuẩn/ngưỡng từ đầu dự án (phân loại S/M/V/D/O/P/J): lõi lý thuyết và dữ liệu dựa trên chuẩn công nhận; còn cảm tính: w = 0,5, θ/δ (SESOI), kịch bản mô phỏng (con số 219), cỡ pool, và toàn bộ ngưỡng quy tắc G1 → đề xuất bộ thay thế toàn chuẩn công bố. Chưa mở kết quả C | `docs/review_thresholds.md` |
| 02/11/2026 | @thuthuy giao tự đánh giá G1, tự chạy (dừng nếu > 35 USD) → **khóa quy tắc G1 chuẩn** (resolved; tách chọn/xác nhận; hoán vị đổi dấu + Holm α 0,025 một phía; A/A TOST; MDE theo Browne; số seed theo ngân sách) **trước khi mở kết quả C** (32/86 task) | `docs/preregistration_g1_v2.md` bổ sung 3, `scripts/analyze_g1_final.py`, `tests/test_g1_final.py` |
| 02/11/2026 | @thuthuy: mọi con số phải có cơ sở. Rà nguồn gốc từng số: chỉ còn **α** (chuẩn ICH E9) và **θ** là đầu vào giá trị (Wald). G1 bỏ Monte Carlo, bootstrap, MDE, power 80%, Browne 90%, TOST-biên; thay bằng kiểm định đổi dấu **chính xác**, khoảng t (1 − 2α), hiệu ứng tới hạn, A/A chính xác; trần 33,4 USD. Thí nghiệm chính: θ từ chi phí–lợi ích, c theo GRO, chia α đều, mô phỏng theo dữ liệu pilot, step_limit 250. Chưa mở kết quả xác nhận | `docs/number_provenance.md`, `docs/preregistration_g1_v2.md` |
| 03/11/2026 | Đối chiếu bản gốc 16/17 nguồn (qua Actions); sửa phát biểu H₀ (hoán đổi được), sai thang prior của bettor, hiệu ứng tới hạn chính xác. **Đăng ký trước quy tắc chọn phương án sau G1** (phân tích cỡ mẫu theo nguồn lực, δ từ phân phối SWE-Skills-Bench đã công bố) **trước khi** có kết quả xác nhận | `docs/source_verification.md`, `docs/preregistration_g1_v2.md` bổ sung 4 |
| 03/11/2026 | **G1 FAIL** (quy tắc đã khóa): validation-error trên 32 task × 3 seed: Ẑ = +0,031, CI 95% [−0,057; +0,120]; p chính 0,83, S1 0,76, S2 0,69; A/A 0,000 (p = 1,0). Tín hiệu C (−0,062) không lặp lại. Tổng pilot đã ghi 31,26 USD (≤ 34,5 thật). Quy tắc Bổ sung 4 → P1 theo thiết kế gộp scope ở δ = 0,109 (phân vị 5% của SWE-Skills-Bench), khoảng 10,5 USD/skill; **cần @thuthuy duyệt** (vượt 35 USD). Thiết kế từng (skill, scope) với θ nhỏ được chứng minh không khả thi | `docs/g1_verdict.md`, `results/g1_final.json`, `results/g1_next_feasibility.json` |
| 03/11/2026 | Quy ước của @thuthuy: **USD chỉ dùng để kiểm soát ngân sách trong lúc chạy; báo cáo dùng token** (input, tỉ lệ cache, output). Thêm `scripts/token_report.py` → `results/token_usage.json` (756 lần chạy, khoảng 405M input, khoảng 86% cache, khoảng 4,4M output); đổi `docs/g1_verdict.md`, `docs/pilot_stage_by_stage.md` và report HTML sang token. Sửa lỗi build report (KeyError `eprocess` với file kết quả gộp) | `results/token_usage.json`, `report/index.html` |
| 03/11/2026 | Rà soát bug sau G1: không có bug làm sai số liệu (657/657 patch chấm khớp; skill chèn đúng; cấu hình khớp; tính lại độc lập khớp tuyệt đối). Tìm ra **A21** (rủi ro harness dùng lại report cũ: đã chặn bằng `run_id` riêng; chưa từng xảy ra) và **A22** (trần 100 bước phạt nhánh skill: 6/9 cặp hại; hậu kiểm bỏ cặp bị cắt: −0,011, vẫn FAIL) | `docs/g1_verdict.md` §4, `docs/audit_pilot.md` |
| 03/11/2026 | **Bằng chứng ngoài (SWE-Skills-Bench, 392 ô, thăm dò):** sàng lọc trên 5 requirement rồi đo trên 5 requirement giữ lại. Ô "trông có ích" co từ −0,077 về −0,004 (p = 0,29); ô qua ngưỡng θ = 0,05 co từ −0,15 về −0,025 / −0,049 (p = 0,03 / 0,007), tức còn lại 16–40%. Lặp lại "lời nguyền người thắng" của G1 trên dữ liệu đã công bố. Tìm ra **A23**: nhãn split-half cũ là nhiễu, không dùng | `scripts/sskb_screen_confirm.py`, `results/sskb_screen_confirm.json` |
| 03/11/2026 | **θ theo chi phí–lợi ích (đề xuất):** θ_s = Δtoken mỗi lần chạy / (token mỗi lần chạy ÷ P(giải)). Đây là ngưỡng hoà vốn của tỉ lệ chi phí–hiệu quả gia tăng (ICER): admit khi hiệu ứng ≥ chi phí tăng thêm quy theo giá trị một lần giải, với giá trị đó = chi phí cơ hội của việc chạy lại agent. Đo được: null-guard 0,009; type-guard 0 (rẻ hơn); exception-handling 0,131 (+25% token); validation-error 0,010–0,024. θ **phụ thuộc skill**; mức thường gặp khoảng 0,01–0,025. Cần chốt cùng @thuthuy; còn phải tinh chỉnh: lấy token của nhánh none trên đúng các task của skill | `results/theta_cost_benefit.json` |
| 03/11/2026 | **c theo GRO** (Kelly 1956; Grünwald et al.): mô phỏng với p₊ đo được (0,04 / 0,08), δ ∈ {0,05; 0,109}, θ ∈ {0; 0,02}. **c = 0,5 cho tăng trưởng log lớn nhất ở δ thiết kế = 0,109 trong cả 4 cấu hình**, và cũng là mặc định của Waudby-Smith & Ramdas. Với δ nhỏ (0,05), c = 0,25 tốt hơn. → giữ c = 0,5, nay có hai cơ sở | `results/gro_c.json` |
| 03/11/2026 | **Sổ α chia đều cho mỗi giả thuyết** (`AlphaLedger.from_plan`): mỗi ô nhận α/K, với K = số ô + số composite dự kiến + số lần tái xét dự kiến; phần vượt kế hoạch vẫn tiêu theo 6/(π²k²), nên tổng ≤ α. Thay tỉ lệ 70/20/10 tự đặt | `src/gatekeeper/alpha_ledger.py`, `tests/test_alpha_ledger.py` |
| 03/11/2026 | @thuthuy duyệt **65 USD**, chạy không cần xác nhận. **Đăng ký trước RQ1 thu nhỏ** (`docs/preregistration_e1.md` §6): 3 skill có hại theo thiết kế + 3 skill E1 + validation-error = 7 ô; Gatekeeper (e-process, α/7) so với plug-in ngây thơ, B1, B2; sàng lọc bằng seed đầu, nhãn thật bằng 2 seed giữ lại. Thêm `--task-sets` (giới hạn mỗi skill vào tập task đã khóa) và loại điều kiện `instance_in`. Kiểm chéo SWE-Skills-Bench: plug-in admit 304/784, STR thật trung bình của ô được nhận −0,0097 (so với −0,0034 nếu nhận tất cả); Gatekeeper không admit được với 5 trial/ô | `scripts/rq1_mini.py`, `results/rq1_mini_sskb.json` |
| 03/11/2026 | Trả lời phản biện của thầy: skill là gì, nhãn có hại/có ích, dataset, skill tự sinh. Đề xuất cho thí nghiệm chính: (1) dùng **skill của bên thứ ba** (SWE-Skills-Bench, skill do XRepoSkill/gskill khai thác) thay cho skill tự viết; (2) skill có hại **thật** (lỗi thời khi đổi phiên bản, chuyển giao âm), skill có hại theo thiết kế chỉ làm đối chứng dương (giống mutation testing); (3) nhãn 3 lớp theo kiểm định, có lớp "chưa xác định"; (4) đọc tay mẫu bản sửa (κ ≥ 0,7) | `docs/advisor_qa.md` |
| 03/11/2026 | Đối chiếu bản gốc cho phần trả lời phản biện. **Phát hiện:** XRepoSkill công bố code, dữ liệu và bộ skill, chọn rule bằng LLM rồi chèn vào cùng mini-swe-agent, và có quy tắc admit bằng Mantel–Haenszel + z (Sato). SWE-bench-Live (93 repo, từ 2024) chống nhiễm dữ liệu. SWE-Skills-Bench: 92/98 skill không hiệu quả. Ngưỡng κ ≥ 0,7 **không có cơ sở**, nên thay theo McHugh 2012. **Hướng E2:** skill của XRepoSkill trên SWE-bench-Live. Nhãn 3 lớp theo kiểm định đã đưa vào RQ1 thu nhỏ trước khi có kết quả E1. E1 bắt đầu chạy: 112 task, 6 skill, 3 seed | `docs/advisor_qa.md` §5, `docs/preregistration_e1.md` §6.1 |
| 03/11/2026 | @thuthuy duyệt thêm 10 USD: ngân sách E1 = **75 USD** (đo được khoảng 0,20 USD mỗi task mỗi seed ở 250 bước); trần driver 106,26 USD. Vai trò của E1: đối chứng dương cho claim an toàn, lặp lại G1 với thiết kế đã sửa, hiệu chỉnh cho E2 | `docs/preregistration_e1.md` |
| 03/11/2026 | @thuthuy duyệt **45 USD cho E2**. Pool E2: 120 task SWE-bench-Live ngẫu nhiên (seed "2027-e2", loại 12 repo của SWE-bench). **Phát hiện khi đối chiếu bản gốc:** Live phải chấm bằng bản fork harness của chính họ (nhánh `python-only`, `--namespace starryzhang`), vì `swebench` 5.0.2 không đọc `test_cmds`. Đã thêm tùy chọn harness theo từng pool. Bản đăng ký trước E2 viết **trước mọi dữ liệu E2**: hệ XRepoSkill giữ nguyên (36 chiến lược, bước chọn 2 lần gọi LLM, top_n 3, khung `SKILL_FRAME`); chỉ commit mã rule (repo không có LICENSE) | `docs/preregistration_e2.md`, `scripts/xreposkill_select.py` |
| 03/11/2026 | **Rà soát toàn bộ trước khi chạy tiếp** (yêu cầu của @thuthuy): sửa 12 lỗi (A24–A35), trong đó có 3 lỗi lẽ ra làm sai kết quả: ghi đè `g1_final.json`, thứ tự sàng lọc RQ1 lệch bản đăng ký trước, `RepeatedFormatError` bị coi là lỗi hạ tầng. Thêm 2 lỗi lẽ ra làm sai E2: trần ngân sách cố định, xuất dữ liệu Live bị hỏng. Đã kiểm: chưa có dữ liệu nào bị ảnh hưởng. Ghi nhận C7: S2 của E1 có power thấp (G = 8–9 repo) | `docs/audit_pilot.md` |
| 03/11/2026 | @thuthuy đặt **quy tắc nghiên cứu R1–R5**. Áp dụng ngay: (1) sổ bài học L1–L10 và danh sách review §4; (2) review mã A24–A35 phát hiện thêm lỗi F1 do chính tôi viết, đã sửa; (3) bỏ ngưỡng tự đặt "≥ 10 task mỗi rule"; (4) mốc cắt dữ liệu huấn luyện của Gemini **chưa xác nhận được từ bản gốc**, nên phân tích nhiễm dữ liệu bị treo; (5) n của E2 = 121 theo ràng buộc nguồn lực (Lakens 2022, đã đọc bản gốc), thay cho số 120 tự đặt | `docs/research_rules.md`, `docs/lessons_learned.md`, `docs/review_log.md` |
| 03/11/2026 | @thuthuy nâng ngân sách E1 lên **91 USD** (đo được 0,0706 USD mỗi lần chạy, cao hơn ước tính 0,0617); trần 122,26. Kiểm định pool E2 khối 1: 79/120 task dùng được (36 task có test PASS_TO_PASS nhạy môi trường); khối 2 (80 task) đang kiểm định. Lưu trữ dữ liệu gốc lên nhánh `raw-archive` (A52). Chạy song song các nhánh: khoảng 20,5 task/giờ | `docs/preregistration_e1.md` ghi chú 6, `docs/raw_archive.md` |
| 04/11/2026 | E1 xong: 3 skill × 53 task × 3 seed, mọi CI chứa 0; A/A sạch | `results/e1_final.json`, `docs/preregistration_e1.md` |
| 04/11/2026 | E2 xong: XRepoSkill × 109 task × 3 seed, +2,1 điểm, CI [−1,0; +5,3]; chi 43,04 USD | `results/e2_final.json`, `docs/preregistration_e2.md` |
| 05/11/2026 | Tái định vị sau G1 (theo quy tắc rẽ nhánh của lịch ngược); bỏ Phase 4, 5b, 6 có ghi lý do | mục ★ ở đầu file, `docs/pilot_postmortem.md` |
| 05/11/2026 | T1–T4: T4 admit ở trial 20, +0,55; T2b thu hồi hai bước (plasmode) | `docs/preregistration_main.md` §14–§15 |
| 05/11/2026 | 2.1 dừng (D-M7, cận trên δ ≈ 0,09); §18 placebo cho quy lỗi (R = 1,08); §19 bảng placebo; §20 S3 đối chứng dương; S5 dừng | `docs/preregistration_main.md` §17–§20 |
| 05/11/2026 | §21: kiểm định hoán vị chính xác (mức 0,042); sửa đếm lặp bằng bootstrap theo task (D-M10) | `results/section21.json` |
| 06/11/2026 | §22 SSKB trên Flash-Lite: G = 0,064, dừng track C | `results/sskb_probe.json` |
| 06/11/2026 | §23a Pro: G = 0, 8/8 cặp giống hệt (hiệu ứng trần); §23b Flash dừng theo cổng chi phí. Tổng §23 6,14 USD. Lỗi A83–A85 | `results/sskb_s23a-pro.json`, `results/sskb_s23b-flash-screen.json` |
| 06/11/2026 | §26m kiểm bộ chấm: E1, E2 null vững theo F và B; T4 bị S đo thấp khoảng 0,10; lỗi A89m bắt được bằng phép tái lập | `results/harness_audit.json` |
| 06/11/2026 | Kế hoạch tái hiện 60 USD: đã chi khoảng 7,18 USD (§22 1,045 + §23 6,136) | `CLAUDE.md` |
| 06/11/2026 | **Tìm ra nguyên nhân gốc** của kết quả bất lợi (A87: đo trên quần thể không phải P_s). Chuyển sang gskill × SWE-smith (§24–§25). F0: bộ chấm của gskill cho patch không làm gì "đạt" 96/96 trên jinja (SWE-smith: 0/96), cùng chiều trên 5 repo khác. Học skill jinja (12,25 USD), chấm trên 100 task test: S 53 so với 15. Không rò rỉ: 35 so với 14, Δ_leak +0,17. Gatekeeper admit ở trial 29 và trial 50. |
| 06–07/11/2026 | Ngân sách 40 USD cho Bleve và MemGovern. MemGovern: phép kiểm "model không đổi" không đạt (74–75/109); ô dừng vì 0/20 lượt chạy dùng công cụ; @thuthuy đóng ô (5,28 USD). Bleve: 4a xong, học skill xong (10,45 USD; skill cũng có chỉ dẫn đọc git), 4c đang chạy. Lỗi A97–A104. |
| 07/11/2026 | Model khác hãng: tạm dừng, chờ thầy duyệt đề tài (§26; hạn mức Claude Haiku bị từ chối). Rà soát lần 3 (`docs/potential_issues.md` §4); §27 (placebo, dùng lại skill trên pygments, quỹ đạo; trần 7 USD; tài nguyên của người khác dùng nguyên văn). Tài liệu cho reviewer: `docs/reviewer_fidelity.md`. |
| 08/11/2026 | Paper: điền 27b (Pygments: S 6 so với 5, p 1,0, không admit; L báo +0,28) và Bleve 4d (31 so với 14, admit ở trial 61, Δ_leak 0,13 ≈ 43%); không còn `\todo`. Số tái lập từ file gốc của `trial` và khớp tuyệt đối; A114m (2 lần crash 429 không được nêu) | `scripts/make_numbers.py`, `paper/numbers.tex` |
| 08/11/2026 | Paper: cắt mục Composition và số hạng α của composite; giữ tên model một lần (@thuthuy: "1 với 3 bạn tự quyết") | `paper/main.tex`, `docs/paper_outline.md` |
| 08/11/2026 | §29 ablation: skill jinja bỏ chỉ dẫn đọc lịch sử, môi trường gốc: 40 so với 17, p = 2,8·10⁻⁶, admit ở task 24; bằng mức tăng khi bỏ lịch sử (+0,02 [−0,08; 0,12]). Chi 2,98 USD | `results/s29_analysis.json` |

---

## Nguồn

Tài liệu gốc: FSE-2027-13 paper, reading list, summary (`docs/`).

- [GSE, arXiv 2608.06153](https://arxiv.org/pdf/2608.06153)
- [XRepoSkill, arXiv 2609.36807](https://arxiv.org/html/2609.36807v1)
- [MemGovern, arXiv 2601.06789](https://arxiv.org/html/2601.06789v2)
- [MemCoder, arXiv 2603.13258](https://arxiv.org/html/2603.13258v1)
- [Methods for Formal Verification of Agent Skills, arXiv 2605.23951](https://arxiv.org/html/2605.23951)
- [SWE-Skills-Bench, arXiv 2603.15401](https://arxiv.org/html/2603.15401v1)
- [gskill / GEPA](https://gepa-ai.github.io/gepa/blog/2026/02/18/automatically-learning-skills-for-coding-agents/)
- [ASI, arXiv 2504.06821](https://arxiv.org/html/2504.06821v2)
- [CODESKILL, arXiv 2605.25430](https://arxiv.org/pdf/2605.25430) (không có code)
- [Hierarchical Skill Evolution, arXiv 2610.35616](https://arxiv.org/abs/2610.35616) (không có code)
- [CooperBench, arXiv 2601.13295](https://arxiv.org/html/2601.13295) (chỉ tham khảo)
- Benchmark chuẩn: [SWE-bench, ICLR 2024](https://arxiv.org/abs/2310.06770), [SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/), [SWE-Gym](https://arxiv.org/abs/2412.21139), [SWE-bench-Live](https://arxiv.org/abs/2505.23419), [SWE-smith](https://arxiv.org/abs/2504.21798), [BugsInPy](https://github.com/soarsmu/BugsInPy)
- Hạn FSE 2027: [PaperPilot](https://www.getpaperpilot.com/deadlines/fse-2027.html), [BERI](https://www.beri.net/events/fse-2027), trang chính thức [conf.researchr.org](https://conf.researchr.org/track/fse-2027/fse-2027-papers)
