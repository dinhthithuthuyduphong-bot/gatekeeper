# Quy tắc nghiên cứu (bắt buộc, từ 03/11/2026)

Đặt bởi @thuthuy. Áp dụng cho **mọi** đề xuất, mã, quy tắc, khái niệm và con số đưa vào quy trình nghiên cứu. `TODO.md` dẫn tới tài liệu này. Khi một quy tắc dưới đây xung đột với thói quen làm việc cũ, quy tắc này thắng.

## R1. Mọi đề xuất phải có lý do và nguồn công bố

Mỗi đề xuất (phương án, thiết kế, ngưỡng, phương pháp) phải trả lời đủ ba câu hỏi:

1. **Tại sao** đề xuất như vậy: vấn đề cụ thể nào nó giải quyết.
2. **Dựa trên đâu:** định lý, công thức hoặc kết quả thực nghiệm **đã công bố**.
3. **Đã đọc bản gốc chưa:** trích được câu hoặc công thức trong tài liệu, kèm vị trí (mục, trang, dòng mã).

Không được dựa vào "hiểu biết chung" hay trí nhớ. Nguồn phải được tải về và lưu đoạn trích (`configs/sources.json` → workflow `sources` → nhánh `sources-snapshots`). Một nguồn tải về nhưng **không chứa** câu cần trích thì coi là **chưa xác nhận**. Ví dụ: trang model card của Gemini tải được nhưng không có chữ "Knowledge cutoff" (§5, mục N3).

## R2. Mọi con số và khái niệm phải được chứng minh trước khi vào quy trình

Mỗi con số thuộc đúng một nhóm, ghi trong `docs/number_provenance.md`:

| Nhóm | Điều kiện để được dùng |
| --- | --- |
| **Chuẩn công bố** | Trích được từ tài liệu gốc (ví dụ α một phía 0,025: ICH E9) |
| **Suy ra** | Có công thức công bố, và mọi đầu vào của công thức đều đo được hoặc thuộc nhóm "chuẩn công bố" |
| **Lấy từ công cụ hay bộ dữ liệu bên thứ ba** | Trích được dòng mã hoặc cấu hình gốc (ví dụ `top_n = 3`: `configs/pipeline.yaml` của XRepoSkill tại commit đã ghim) |
| **Định nghĩa can thiệp** | Con số định nghĩa *cái được kiểm*, không phải tham số suy luận (ví dụ regex I(x)). Phải chốt trước khi có dữ liệu và công bố |
| **Vận hành** | Chỉ quyết định *khi nào* hoặc *bao nhiêu lần* một việc chạy, không quyết định *kết quả*. Phải chứng minh được điều đó (lỗi thì chạy lại hoặc dừng, không bao giờ âm thầm đổi dữ liệu) |

Một con số hay khái niệm **tự đặt**, không thuộc nhóm nào ở trên, thì **không được dùng**. Phải làm một trong ba việc: (a) tìm tài liệu công bố để trích; (b) thay bằng cách làm không cần con số đó (ví dụ báo cáo đường cong thay cho một ngưỡng); (c) hỏi @thuthuy cho phép, và ghi rõ là đầu vào giá trị.

Một con số **phải thử nhiều lần mới chọn được** chỉ hợp lệ khi việc thử dùng một quy tắc chọn đã công bố (ví dụ GRO cho c), làm trên dữ liệu **không** dùng để kết luận, và quy tắc được ghi lại trước.

## R3. Mọi mã và quy tắc phải được review trước khi thực thi

Trước khi chạy bất kỳ mã hay quy tắc mới hoặc vừa sửa nào trên dữ liệu thật hoặc với chi phí thật, phải đi qua **danh sách kiểm tra review** (§4). Kết quả review được ghi vào `docs/review_log.md`: ngày, file hoặc commit, từng mục đã kiểm, phát hiện. Không ghi được review thì chưa được chạy.

## R4. Mọi lỗi phải được ghi lại để không tái phạm

Mỗi lỗi tìm thấy được ghi ở hai nơi:

- `docs/audit_pilot.md`: lỗi là gì, ảnh hưởng gì, sửa thế nào, bằng chứng (test, số đo).
- `docs/lessons_learned.md`: **nguyên nhân gốc** (vì sao lỗi lọt qua), **cách phát hiện**, và **biện pháp phòng ngừa** (một test, một mục trong danh sách review, hay một quy tắc). Mỗi bài học phải biến thành ít nhất một mục kiểm tra trong §4, để lần sau không phụ thuộc vào trí nhớ.

## R5. Không đổi quy tắc sau khi thấy dữ liệu

- Thiết kế và phân tích được đăng ký trước (Nosek et al. 2018).
- Thay đổi chỉ được phép trước khi mở kết quả, phải ghi thành "Ghi chú thực thi" có ngày và lý do.
- Thay đổi không được làm khi đã có lý do nghi ngờ rằng mình đã thấy kết quả. Nếu đã lỡ thấy một phần dữ liệu thì giữ quy tắc cũ và báo cáo giới hạn (ví dụ C7).

## R6. Thuật ngữ, ký hiệu và ngưỡng phải rõ nghĩa (@thuthuy: "Tôi không chấp nhận những ngưỡng mơ hồ và tối nghĩa, mọi thứ phải thực sự rõ ràng để không bị reviewer bắt bẻ")

1. **Định nghĩa trước khi dùng:** mọi ký hiệu và thuật ngữ được định nghĩa trong `docs/glossary.md` §7 trước khi xuất hiện trong bản đăng ký trước, báo cáo hay paper. Định nghĩa phải chính xác (công thức hoặc thủ tục) và kèm nguồn.
2. **Một nghĩa duy nhất:** một ký hiệu không mang hai nghĩa (A43: R từng có 3 nghĩa). Viết tắt phải được giải nghĩa.
3. **Ngưỡng đầy đủ:** mọi ngưỡng ghi đủ giá trị, chiều (một phía hay hai phía), đại lượng áp dụng, và nguồn hoặc nhóm R2.
4. **Không từ đánh giá mơ hồ:** các từ "gần như", "rất", "khá", "hơi", "đáng kể", "mạnh", "yếu", "quy mô nhỏ/lớn" chỉ được dùng khi câu có con số. Phép so sánh có đối tượng ("nhỏ hơn δ", "ít nhất θ") được phép.
5. **Phân loại mức độ bằng hậu quả đã định nghĩa** (K1/K2/K3), không bằng nhãn cảm tính.
6. **Kiểm tự động:** preflight [terms] quét các tài liệu sẽ vào paper (`docs/method_check.md`, bản đăng ký trước E1/E2, `docs/glossary.md`). Phát hiện → FAIL → không commit, không chạy. Tài liệu mới sẽ vào paper phải được thêm vào danh sách `PAPER_DOCS` của `scripts/preflight.py`.

## §3b. Review song song: file nào, theo quy trình nào

Trong khi một thí nghiệm chạy nền (E1, E2), tác vụ kế tiếp được chuẩn bị và review **song song**. Hai tác vụ không bao giờ chạy có chi phí cùng lúc nếu chúng dùng chung tài nguyên (L12, A32).

| Bước | Làm gì | File |
| --- | --- | --- |
| 1. Đọc | Bản đăng ký trước của tác vụ, kể cả mọi ghi chú thực thi và sai lệch D# | `docs/preregistration_*.md` |
| 2. Nguồn | Mỗi khẳng định → một mục trong cấu hình nguồn → workflow `sources` → đoạn trích chứa đúng câu cần dùng | `configs/sources.json`, nhánh `sources-snapshots` |
| 3. Con số | Mỗi con số → một nhóm R2 | `docs/number_provenance.md` |
| 4. Ký hiệu | Mỗi ký hiệu một nghĩa | `docs/glossary.md` §7 |
| 5. Phương pháp | Mô phỏng quy tắc quyết định cuối cùng: tỉ lệ sai và power | `scripts/verify_methods.py` → `docs/method_check.md` |
| 6. Mã | Đối chiếu từng mục §4 dưới đây; test cho từng chỗ sửa | `tests/` |
| 7. Tự động | `python scripts/preflight.py` (cũng chạy trong CI ở mỗi lần push) | `scripts/preflight.py` |
| 8. Chạy thử | Mô hình giả lập trên ≥ 1 task thật, 0 USD | `results/pilot/*dryrun*.json` |
| 9. Ghi review | Mục R-# với từng kiểm tra đã làm và phát hiện | `docs/review_log.md` |
| 10. Chạy, rồi kiểm | `infra_failures`, `endpoint_mismatch`, `patch_apply_failed`, trạng thái kết thúc | file kết quả của lô |
| 11. Lỗi (nếu có) | Lỗi → A#; nguyên nhân gốc → L#; phòng ngừa → mục §4 hoặc kiểm tra trong preflight | `docs/audit_pilot.md`, `docs/lessons_learned.md` |

## §4. Danh sách kiểm tra review (trước khi thực thi)

Mỗi mục lấy từ một lỗi đã xảy ra (số trong ngoặc là mã lỗi ở `docs/audit_pilot.md`).

**Đối chiếu với bản đăng ký trước**
- [ ] Mọi seed, chuỗi ngẫu nhiên, tập task, họ kiểm định (Holm), mức α trong mã **trùng từng ký tự** với bản đăng ký trước (A25, họ Holm của E1).
- [ ] Mọi quy tắc so sánh nhận **cùng dữ liệu** (A26).
- [ ] Mọi phân tích đã cam kết có đủ dữ liệu đầu vào được *lưu* (A28).

**Endpoint và chấm điểm**
- [ ] Endpoint trong mã khớp với định nghĩa của harness gốc trên **mọi** trường hợp biên: danh sách test rỗng, patch không áp được, không có report (A29). Có kiểm khớp tự động khi chạy (`endpoint_mismatch`).
- [ ] Harness dùng đúng bản tác giả bộ dữ liệu chỉ định (README hoặc mã gốc) (A35).
- [ ] Không chấm patch mới bằng report cũ (A21).

**Biến cố xen giữa và dữ liệu thiếu (ICH E9(R1))**
- [ ] Mọi trạng thái kết thúc mà công cụ có thể trả về đã được liệt kê **từ mã nguồn của công cụ**, và mỗi trạng thái được phân loại: do hành vi của chính sách (biến cố xen giữa, giữ lại) hay do hạ tầng (dữ liệu thiếu, chạy lại) (A2, A27).
- [ ] Bước "đã đủ dữ liệu chưa" dùng cùng quy tắc với bước chạy lại (A18, A31).

**Ghi file và tái lập**
- [ ] Không script nào ghi đè kết quả của thí nghiệm khác (A24).
- [ ] Không bước nào lỗi âm thầm: `continue-on-error`, `except` rồi đi tiếp, resume đọc lại kết quả lỗi (A33, A34).
- [ ] Phiên bản của mọi bộ dữ liệu và công cụ bên ngoài được ghim hoặc ghi lại (commit, revision) (A33, A35).
- [ ] Không phân phối lại nội dung không có giấy phép.

**Ngân sách**
- [ ] Trần ngân sách được tính từ **số đã chi thực tế**, không phải từ giả định về chi phí của thí nghiệm trước (A32).
- [ ] Hai tiến trình không dùng chung tài nguyên có thể xóa của nhau (image Docker, đĩa).

**Con số**
- [ ] Mọi con số mới đã được xếp vào một nhóm của R2 và ghi trong `docs/number_provenance.md`.
- [ ] Mọi câu "theo X" trong tài liệu đã có đoạn trích của X trong `sources-snapshots` **chứa đúng nội dung đó** (R1).

**Power của quy tắc quyết định (L11)**
- [ ] Quy tắc quyết định **cuối cùng**, bao gồm hiệu chỉnh bội và mọi điều kiện kèm theo, đã được mô phỏng trên đúng thiết kế (`scripts/verify_methods.py`), cả tỉ lệ sai lẫn power, trước khi đăng ký trước.
- [ ] Quy tắc quyết định theo chuẩn công bố, không chặt hơn chuẩn mà không có lý do đã công bố.

**Ký hiệu và mặc định (L13)**
- [ ] Hàm nhận con số khoa học (α, θ, cách chia α) không có giá trị mặc định. File kết quả không chứa con số mà không phân tích nào dùng.
- [ ] "Theo chuẩn X" ghi rõ một phía hay hai phía, kèm câu gốc.
- [ ] Mỗi ký hiệu có đúng một nghĩa trong `docs/glossary.md` §7. Không dùng từ đánh giá (mạnh, yếu, gần như) khi không kèm con số.

**Bước kiểm phải chặn được (L15)**
- [ ] Mỗi bước kiểm trả mã thoát khác 0 khi thất bại và đứng trước hành động cần chặn (`python scripts/preflight.py --ci && git commit …`). Đã thử với một ca xấu có chủ đích.

**Chạy song song (L16)**
- [ ] Các việc chạy cùng lúc không ghi chung file, thư mục, tên container hay image. Phần tính kết quả vẫn tuần tự và giữ thứ tự cũ.

**Bản sửa và tiến trình đang chạy (L22)**
- [ ] Sau khi commit một bản sửa ảnh hưởng đến kết quả: liệt kê tiến trình đang chạy và thời điểm khởi động. Tiến trình nào khởi động trước bản sửa thì kết quả của nó phải được xử lý theo quy tắc mới trước lô kế tiếp.

**Chi phí (L23)**
- [ ] Sau mỗi lần chạy có chi phí: tổng mới = tổng cũ + phần mới, tính từ bản ghi của từng yêu cầu, không từ danh sách đầu vào của lần gọi.

**Kết quả bị bác bỏ (L25)**
- [ ] Khi một kết quả bị bác bỏ: tìm con số đó ở mọi file (`docs/`, `TODO.md`, `paper/`), gạch đi, dẫn tới mục audit. Khi báo cáo: lấy số từ file kết quả hiện hành, không từ bảng tóm tắt.

**Không xem kết quả trước khi phân tích (L28)**
- [ ] Lệnh đọc file kết quả trong lúc thí nghiệm đang chạy chỉ in trường vận hành (chi phí, token, lỗi, trạng thái), không in `solved` hay `solve_rate` của nhánh skill, không in Z.

**Đề xuất có chi phí (L38)**
- [ ] Mỗi pilot hay thí nghiệm có chi phí phải kèm cận trên của mức tăng δ tính từ dữ liệu đã có, và xác suất qua cổng ở cận trên đó. Cận trên thấp hơn cổng thì không đề xuất.

**Plasmode và độ phủ (L39)**
- [ ] "Giá trị thật" trong mô phỏng được định nghĩa trên tham số của mô hình sinh dữ liệu, đúng đại lượng mà bộ ước lượng nhắm tới. Ở trường hợp không có hiệu ứng, độ phủ phải gần mức danh nghĩa.

**Power của tương quan và chuyển giao (L41)**
- [ ] r kỳ vọng tính từ hiệp phương sai giữa các cấu hình (phần chuyển giao được) và nhiễu đo được của chính phép đo sẽ chạy; con số power ra từ script đã commit. Power < 0,8 thì câu hỏi chỉ là mô tả.

**Trung thành với paper gốc (L44)**
- [ ] Có bảng so định nghĩa của paper gốc (skill, trial, loss, I(x)) với thiết kế sẽ chạy, kèm câu trích từ bản gốc. Mỗi chỗ lệch có lý do và phạm vi kết luận. Quy tắc chọn phương án không loại một bước mà kế hoạch gốc bắt buộc khi chưa báo @thuthuy (A86).

**Quần thể khớp ước lượng (L45)**
- [ ] Đo được tỉ lệ task của quần thể nằm trong scope của skill (I(x) đúng và skill có thể tác động). Nếu tỉ lệ này < 1, hiệu ứng thiết kế dùng để tính n phải nhân với tỉ lệ đó. Mọi đường dự phòng của to-do gốc cho trường hợp thiếu task (ví dụ SWE-smith) phải được xét trước khi kết luận "không khả thi" (A87).

**Tín hiệu đỏ (L46)**
- [ ] Sau mỗi lần push: đọc trạng thái CI của commit đó. Test không được đọc file ngoài git (`runs/`, `logs/`); dữ liệu cần cho test thì chép vào `tests/fixtures/`, kèm nguồn (A88).

**Mô tả thiết lập trong paper (L49)**
- [ ] Mỗi câu về dataset, n, seed, ngân sách trong paper dẫn được tới `configs/pools/*.json` hoặc bản đăng ký trước (kể cả ghi chú thực thi); con số thiết lập là macro sinh từ file khi có thể.

**Timeout ở khâu chấm (L57)**
- [ ] Bản đăng ký có chấm bằng SWE-smith hoặc SWE-bench ghi sẵn cách xử lý timeout của bộ chấm: chấm lại đúng bản vá một lần; hoàn tất thì dùng kết quả đó; vẫn timeout thì tính là không giải được và báo phân tích độ nhạy bỏ task đó (A56, A108, A127).

**Đổi mẫu LaTeX (L62)**
- [ ] Mọi gói phông của mẫu có trên máy dựng (`kpsewhich`); số trang chỉ đọc từ bản dựng không lỗi; mỗi mục của danh mục có năm, hoặc không trùng nhãn với mục không năm khác (A134).

**Con số chép từ đầu ra đã chạy (L68)**
- [ ] Mỗi con số mới trong ghi chú hay bản đăng ký được chép từ đầu ra của một lệnh đã chạy xong trước khi viết; không điền số trong cùng bước với lệnh sinh ra nó (A140, K26).

**Lượt chờ của nhóm concurrency (L71)**
- [ ] Workflow có `concurrency`: kích hoạt từng lượt, lượt sau khi lượt trước xong; kiểm `conclusion` của từng lượt.

**Biến môi trường qua ranh giới người dùng (L70)**
- [ ] Lệnh chạy dưới người dùng khác (`sudo`, môi trường sạch) nhận từng biến cần thiết một cách tường minh, và có một bước kiểm 0 USD dưới đúng người dùng đó xác nhận khóa nạp được trước lần gọi có phí đầu tiên. Đọc mọi cảnh báo trong log của lượt chạy thử.

**Bản viết lại giữ phép thử của từng con số (L93)**
- [ ] Mỗi E, p, bài vượt ngưỡng trong bản viết lại ghi kèm phép thử, giả thuyết không (theo từng bài hay trung bình pool) và trạng thái đăng ký; đã đối chiếu với bản gốc (A169).

**Ví dụ thật của đối tượng đo; tài liệu cũ có nhãn (L96)**
- [ ] Tài liệu gửi người khác có một ví dụ thật của đối tượng được đo (file, trích nguyên văn) trước mọi con số; khi hướng nghiên cứu đổi, README và các trang đầu được rà trong cùng commit, phần cũ có nhãn "thiết kế ban đầu" (A172).

**Ngôn ngữ rút gọn giữ một nghĩa của thuật ngữ (L97)**
- [ ] Slide, tóm tắt, thư: không dùng "giỏi", "chứng minh", "nhìn trộm", "thắng" thay cho đại lượng đo, bằng chứng kiểm định, khai thác rò rỉ, hiệu theo bài; mọi kết quả từng bài ghi "một lần chạy"; tên đề tài khớp điều được đo (A173).

**Giới hạn của bằng chứng; lệnh tái lập ghim commit (L95)**
- [ ] Bảng hay câu dùng dấu thời gian git ghi loại ngày, nguồn của từng dòng, và điều nó không chứng minh (lúc bắt đầu chạy, lúc thấy dữ liệu, nội dung đầy đủ của giao thức). Lệnh tái lập chỉ dùng SHA đầy đủ, không dùng `origin/<nhánh>`; đã chạy lại đúng chuỗi lệnh in trong văn bản. Gói nguồn thiếu file nào thì ghi rõ (A171).

**Mã băm, chiều của kết quả, văn bản gửi kèm (L94)**
- [ ] Mã băm trong văn bản được dán từ lệnh git, và preflight [report hashes] không báo lỗi hay UNVERIFIED. Mỗi kết quả gọi là "ngược chiều" ghi kèm hai tỉ lệ cho thấy dấu ngược. Thư và bảng trả lời đi kèm qua cùng danh sách kiểm như báo cáo (A170).

**Câu tuyệt đối khớp với từng mục; kết quả âm; khoảng bootstrap (L92)**
- [ ] Mỗi câu "mọi/tất cả/không" về quy trình đã đối chiếu với bản đăng ký và nêu ngoại lệ (ví dụ phân tích bổ sung sau dữ liệu). Kết quả không đạt ngưỡng viết "chưa có bằng chứng xác nhận", tách khỏi kết quả ngược chiều. Khoảng bootstrap theo task gọi là khoảng mô tả, không là khoảng tin cậy cho T1. Macro chuyển ngôn ngữ đi qua script có quy tắc cho cả chữ (A168).

**Luận điểm gắn với estimand và phép thử của nó (L91)**
- [ ] Mỗi con số tiêu đề (tóm tắt, mở đầu, trả lời RQ, kết luận) ghi kèm cohort, thiết kế lượt chạy và phép thử; số từ các nhánh khác lượt ghi "mô tả"; phép thử trên tập con không được viết như xác nhận estimand của toàn pool. Mỗi can thiệp có bảng yếu tố (thay đổi, cố định, chưa kiểm). Mỗi khoảng tin cậy ghi nó lấy mẫu lại cái gì (A167).

**File sinh tự động được sinh lại; ngoặc kép chỉ cho nguyên văn (L90)**
- [ ] Mọi file sinh tự động mà bài hay gói mô tả (manifest, bảng, số) đã được sinh lại và so với bản commit trước khi dựng gói hay PDF. Mọi đoạn trong ngoặc kép của bài, kể cả trong hình, là nguyên văn đã đối chiếu (A166).

**Bài báo gốc của công cụ; so với ngưỡng có chiều và sai số (L89)**
- [ ] Mỗi benchmark, thuật toán, công cụ nêu tên ở phần Setting có trích bài báo gốc nếu bài đó tồn tại, đã kiểm trên bản gốc. Mỗi tỉ lệ ước lượng so với một ngưỡng được ghi kèm chiều và sai số, không dùng "near" hay "about" khi không có con số (A165).

**Đo chiều của sai số; đọc lại bản gốc khi sửa theo review (L88)**
- [ ] Không có câu nào khẳng định chiều của một sai số mà không kèm phép đo hay chứng minh. Mỗi sửa câu trích theo gợi ý của review đã được đối chiếu lại với đúng đoạn hoặc hình của bản gốc (A164).

**Nhãn không chồng nghĩa (L87)**
- [ ] Mỗi nhãn mới (nhánh, mã thí nghiệm, ký hiệu) đã được tìm trong `paper/main.tex` và không trùng một nghĩa khác. Câu tóm tắt nguồn ghi đúng phạm vi: số model, mục của bài gốc, phiên bản (A163).

**Tài liệu tham khảo đã in (L86)**
- [ ] Các mục tham khảo có mã lệnh đã được đọc trên PDF (`~`, `--`, backtick in đúng). Chú thích bảng về lượt chạy được kiểm theo từng hàng (A162).

**Câu trích giữ nghĩa gốc (L85)**
- [ ] Mỗi câu trích trong bài đã được đọc cùng đoạn bao quanh trong snapshot. Mỗi con số tham chiếu kèm nguồn tại chỗ. Mỗi ký hiệu được định nghĩa ở lần dùng đầu tiên (A161).

**Tên riêng là khóa tìm kiếm (L84)**
- [ ] Bài và gói tái lập không chứa tên dự án hay tên repo của tác giả; đã đọc lại trang 1 (năm, venue, bản quyền) sau mỗi thay đổi ở phần đầu `.tex` (A160).

**Cảnh báo của mẫu và nguồn thứ cấp (L83)**
- [ ] Log LaTeX không còn cảnh báo "mandatory" của acmart (`ease_pdf_check.py`, E-F9). Khi một bản gốc bị chặn, đã tìm một nguồn chính thức trích nguyên văn nó, và ghi rõ là nguồn thứ cấp (A158, A159).

**Quy tắc của hội nghị (L82)**
- [ ] Mỗi lần sửa `paper/`: đối chiếu với `docs/ease_writing_rules.md` §9, chạy preflight [ease] và `python scripts/ease_pdf_check.py paper/main.pdf`. Tóm tắt và kết luận không mạnh hơn thân bài (E-G14); phân tích post hoc ghi là thăm dò (E-R1) (A156, A157).

**Câu lỗi thời trong bài (L81)**
- [ ] Sau mỗi lần đưa kết quả mới vào bài, tìm các câu "did not", "not run", "not measured", "must be", "post hoc", "one learning run" và sửa những câu dữ liệu mới đã làm lỗi thời; tóm tắt chỉ dùng "reproduces/confirms" cho kết quả đã qua ngưỡng đăng ký (A153).

**Dữ liệu giả theo dạng file thật (L80)**
- [ ] Test của một hàm đọc file kết quả có sẵn dùng dữ liệu giả dựng từ dạng thật của file đó, và script được chạy thử một lần trên file thật trước khi commit (A151).

**Diễn giải con số theo câu của nguồn (L79)**
- [ ] Mỗi con số trong báo cáo hay bài đi kèm câu mô tả gốc của nó (bài, bản đăng ký, file kết quả); không suy nghĩa từ tên biến hay macro. Câu "đã kiểm bằng nhãn" phải nêu nguồn nhãn (A148).

**Bản sao qua dịch vụ trung gian (L78)**
- [ ] Dữ liệu chép qua dataset, upload hay đồng bộ được so sha256 hoặc số bản ghi với bản gốc trước khi dùng (K30).

**Nối đúng phiên trước (L77)**
- [ ] Ô chạy nhiều phiên dừng trước mọi lệnh tốn tiền nếu input không có đúng một output phiên trước có trạng thái khớp bản đăng ký (K29).

**Bộ đếm theo đối tượng của trần (L76)**
- [ ] Bộ đếm tiền lọc đúng đối tượng của trần (model, nhánh, phiên); file chi phí không bị ghi đè khi chạy lại; số lần chạy lại tối đa và cách tính lượt sập được đăng ký trước (K28).

**Số đã chi trong phiên (L75)**
- [ ] Ô chạy nhiều phiên lấy số đã chi trong phiên từ báo cáo của tiến trình chi, và được kiểm với dữ liệu của một phiên trước trước khi gửi (K27).

**Chốt chặn theo từng lệnh gọi (L74)**
- [ ] Chốt chặn tiền giữ chỗ mức xấu nhất của từng lệnh gọi và từ chối khi vượt trần; mọi cận mới được tính trên số đo đã có và so với trần trước khi commit (A147).

**Nhánh đúng trước khi gộp (L73)**
- [ ] Lệnh ghép có `git push` hay `git commit` nối các bước sau bằng `&&`; mỗi `git merge` có kiểm `git branch --show-current` ngay trước (A146).

**Mọi lần gọi của mã bên thứ ba (L72)**
- [ ] Bước kiểm trần quanh mã bên thứ ba đếm mọi lần hỏi lại, thử lại, chia lô (đọc từ mã và cấu hình của nó); số lệnh gọi của lượt chạy thử khớp với số bước kiểm dự tính (A145).

**Ước tính đủ mọi khâu (L69)**
- [ ] Mọi ước tính chi phí trình @thuthuy liệt kê từng khâu của chuỗi (học, chấm, chạy bù) với chi phí đo của đúng môi trường, và đối chiếu với tổng đã chi của mục gốc (A141).

**Tỉ lệ chi phí đo trên cùng agent (L67)**
- [ ] Trần của một agent ở môi trường mới không suy từ agent khác khi hai agent dùng rò rỉ khác nhau; nếu chưa đo, đo 5 task trước. Bản đăng ký ghi cách xử lý khi lượt bị cắt vì trần (A139).

**Trần thử với đúng bước dừng của script (L66)**
- [ ] Trần mỗi nhánh được mô phỏng với đúng điều kiện dừng của script chạy, trên chi phí mỗi task đã đo; bản đăng ký ghi xác suất chạy đủ task và điều xảy ra với tính hợp lệ của phép thử nếu pool bị cắt (A138).

**Trần xin duyệt làm tròn lên (L65)**
- [ ] Trần gửi @thuthuy duyệt không nhỏ hơn tổng các trần mà workflow sẽ kiểm; đã chạy bước kiểm đó với con số xin duyệt (A137).

**CI xanh trước khi dùng tiếp một commit (L64)**
- [ ] Không chạy workflow hay gộp nhánh từ một commit trước khi đọc kết luận CI của nó; test về đầu ra của git không so chuỗi có định dạng phụ thuộc phiên bản (A136).

**Ước tính chi phí lấy từ số đã chi (L63)**
- [ ] Mỗi ước tính chi phí gửi @thuthuy dẫn tới file kết quả (`spent_usd` hay tổng `cost_usd`) và ghi phép tính; số dự kiến của một lần trước không được gọi là số đo (A135).

**Câu về cấu trúc của benchmark phải kiểm trên chính artifact (L61)**
- [ ] Mỗi câu trong paper về lịch sử git, file hay cách chấm của một benchmark được kiểm trên chính repo, image hoặc mã chấm, trên mọi task dùng trong bài, bằng một script lưu trong repo (A133: "một kênh rò rỉ", "xóa cả lịch sử thật").

**Câu nhân quả cần nhánh đối chứng (L58)**
- [ ] Mỗi câu trong paper hay báo cáo nói X "làm tăng", "thổi phồng" hay "giải thích" Y phải chỉ ra được hai nhánh chỉ khác nhau ở X, trên cùng model, cùng task. Thiếu nhánh đó thì chỉ viết điều đã quan sát (cờ, số đếm) và ghi rõ phần chưa đo (A129).

**Kiểm thử**
- [ ] Test không đọc `runs/` hay `logs/` (dữ liệu cục bộ, không có trên CI); dùng `tests/fixtures/` (L50). Sau push, đọc kết luận CI.
- [ ] Mô phỏng hoặc phép toán mảng: assert kích thước kết quả, vì broadcasting âm thầm làm rộng mẫu (R-6).
- [ ] Có test cho từng chỗ sửa; `ruff check`, `ruff format --check` và `pytest` đều qua.
- [ ] Chạy thử miễn phí (mô hình giả lập, không gọi LLM) trên ít nhất một task thật của bộ dữ liệu mới trước khi chạy có chi phí.

## §5. Các mục đang vi phạm R1 hoặc R2 (phải xử lý trước khi dùng)

| # | Mục | Vấn đề | Xử lý |
| --- | --- | --- | --- |
| N1 | Ngưỡng "rule được chọn ở ≥ 10 task" (E2 §5.6, phân tích theo rule) | Tự đặt, không có nguồn | **Bỏ ngưỡng**: báo cáo mọi rule, kèm số task, chỉ mô tả (không suy luận) |
| N2 | Lập luận "chi phí tăng gần bình phương theo số bước" (E1 §2) | Ngoại suy, không có nguồn | Đã thay bằng số đo (lần chạy đắt nhất 0,53 USD < 1,00 USD; `docs/audit_pilot.md` B5) |
| N3 | Mốc cắt dữ liệu huấn luyện "01/2025" của Gemini 3.1 Flash-Lite (E2 §5.6) | Trang gốc tải được nhưng **không chứa** thông tin này; con số chỉ đến từ kết quả tìm kiếm | **Chưa dùng.** Phân tích nhiễm dữ liệu của E2 bị treo cho đến khi trích được câu gốc từ Google |
| N6 | Wikipedia làm nguồn cho Holm, Wald, Ville, ICER, mutation testing | Nguồn thứ cấp | Đã thay bằng nguồn gốc hoặc bình duyệt (A45). Chờ workflow nguồn xác nhận đoạn trích |
| N4 | Phân loại `ContextWindowExceededError` là hành vi của agent | Trước đây chỉ là lập luận của tôi | Cơ sở: ICH E9(R1) phân biệt biến cố xen giữa (thuộc estimand) với dữ liệu thiếu. Trích nguyên văn: "the addendum distinguishes discontinuation of randomised treatment from study withdrawal. The former represents an intercurrent event … The latter gives rise to missing data". Trajectory vượt context là hệ quả của chính chính sách (agent + skill), không phải lỗi bên ngoài. Kiểm lại khi tải đủ định nghĩa "treatment policy strategy" |
| N5 | Số lần thử lại khi chọn rule (4) và khi kiểm định pool (2 lần, cách 90 s) | Nhóm vận hành | Chứng minh không ảnh hưởng kết quả: còn lỗi thì **dừng**, không ghi tập task (`xreposkill_select.py`) hoặc ghi "infra" và loại khỏi pool (`validate_pool.py`) |

- **(L48t, A102)** Hệ thống bên thứ ba dựa trên công cụ: (a) phép kiểm thao tác trên model thật (tỉ lệ task có ≥ 1 lời gọi công cụ), có quy tắc dừng chốt trước; (b) vị trí của hướng dẫn trong prompt khớp với cấu hình gốc của hệ thống (trích dòng).
- **(R-54)** Hệ thống bên thứ ba: dùng mã gốc. Phần chép lại phải được đối chiếu từng dòng (ghi số dòng của bản gốc); mọi thay đổi cấu hình được liệt kê, và trần hay giới hạn nào có thể làm hệ thống đó thua phải kèm số đo chứng minh nó không chặn (`docs/reviewer_fidelity.md` §C).- **(A104)** Script chạy agent có phí: chỉ ra **file nào lưu quỹ đạo** (mọi tin nhắn) của từng lượt chạy, và kiểm file đó trong lần chạy thử miễn phí.

- **(A107)** Trần của mỗi lần chạy có phí ≥ chi phí dự kiến + chi phí xấu nhất của một lượt (`cost_limit`), vì bộ chặn dừng khi "đã chi + lượt xấu nhất > trần".


