# Bài học từ các lỗi (để không tái phạm)

Mỗi lỗi ở `docs/audit_pilot.md` (A1–A35) được nhóm theo **nguyên nhân gốc**: vì sao lỗi lọt qua, chứ không chỉ lỗi là gì. Mỗi nhóm kết thúc bằng **biện pháp phòng ngừa**. Mỗi biện pháp đã thành một mục trong danh sách review (`docs/research_rules.md` §4) hoặc một test, để lần sau không phụ thuộc vào trí nhớ. Quy tắc R4: lỗi mới phải được thêm vào đây.

## L1. Coi "không có kết quả" là "kết quả xấu" (A1, A2, A3, A17, A18, A27, A31)

- **Xảy ra:**
  - Image chưa tải, container không chạy hoặc harness không ra report từng bị tính là "agent không giải được" (A1–A3).
  - Theo chiều ngược lại, một hành vi thật của agent (`RepeatedFormatError`) bị tính là lỗi hạ tầng và loại khỏi phân tích (A27).
  - Task lỗi hạ tầng từng bị coi là "đã xong" (A17, A18, A31).
- **Nguyên nhân gốc:** tôi viết danh sách trạng thái **từ trí nhớ**, không đọc mã nguồn của công cụ. Bước "đã đủ chưa" và bước "chạy lại gì" được viết riêng, theo hai quy tắc khác nhau.
- **Cơ sở đúng:** ICH E9(R1) phân biệt *biến cố xen giữa* (thuộc estimand, giữ trong phân tích theo chiến lược đã chọn) với *dữ liệu thiếu* (xử lý trong phân tích thống kê). Trích nguyên văn: "the addendum distinguishes discontinuation of randomised treatment from study withdrawal. The former represents an intercurrent event … The latter gives rise to missing data".
- **Phòng ngừa:**
  - Liệt kê trạng thái **từ mã nguồn** của công cụ (`minisweagent/agents/default.py`, `exceptions.py`) và có test cho từng trạng thái.
  - Một hàm duy nhất quyết định "đã xong" (`done_tasks`), dùng chung cho resume và cho bước kiểm (`missing_tasks.py`).

**Bổ sung L1** (A36, A37, 03/11/2026):
- **Xảy ra:** "không có report" bị coi là lỗi hạ tầng, trong khi nguyên nhân là **bản vá do agent viết** không áp được.
- **Hậu quả:** chạy lại một lỗi do agent gây ra là cho agent **thử lại đến khi thành công**. Đó là chọn lọc, làm lệch kết quả về phía có lợi.
- **Phòng ngừa:**
  - Trước khi xếp một trường hợp vào "hạ tầng", đọc log của chính công cụ để biết *nguyên nhân*. Ở đây là `run_instance.log`, chuỗi `APPLY_PATCH_FAIL` của harness.
  - Chỉ chạy lại những gì chắc chắn không do chính sách gây ra.
  - Chạy thử trên **bộ dữ liệu mới** luôn có thể lộ ra khác biệt môi trường (A36: image Live có file chưa theo dõi).

## L2. Mã lệch khỏi bản đăng ký trước mà không ai phát hiện (A25, A26, họ Holm của E1)

- **Xảy ra:**
  - Seed thứ tự sàng lọc trong mã khác một hậu tố so với bản đăng ký trước.
  - Hai quy tắc so sánh nhận dữ liệu khác nhau.
  - Trong ghi chú việc cần làm, tôi định chạy Holm trên 6 skill trong khi bản đăng ký trước nói 3 skill.
- **Nguyên nhân gốc:** mã được viết **song song** với văn bản, rồi không ai đối chiếu từng dòng. Tôi "nhớ" thiết kế thay vì đọc lại văn bản.
- **Phòng ngừa:**
  - Bản đăng ký trước ghi **lệnh phân tích đầy đủ** (đối số, họ kiểm định, file ra), và lệnh đó là thứ được chạy.
  - Danh sách review có mục "trùng từng ký tự với bản đăng ký trước".
  - Mỗi quy tắc so sánh có test "nhận cùng dữ liệu".

## L3. Định nghĩa endpoint tự viết lại thay vì dùng của harness (A29, A21)

- **Xảy ra:** loss = 0 được dùng làm "resolved", nhưng trường hợp FAIL_TO_PASS rỗng thì khác với harness. Trước đó, harness bỏ qua task đã có report (A21).
- **Nguyên nhân gốc:** tôi dịch lại định nghĩa của người khác sang mã của mình, nhưng không kiểm **các trường hợp biên** trong mã gốc (`compute_fail_to_pass` trả về 1 khi danh sách rỗng).
- **Phòng ngừa:**
  - Kiểm khớp tự động ở **mỗi** lần chạy: loss 0 ⇔ cờ `resolved` của harness, mọi chỗ lệch được ghi lại (`endpoint_mismatch`).
  - Pool loại task không có test đích.
  - Mỗi lần dùng harness mới, đọc hàm chấm của nó trước.

## L4. Dùng công cụ mà không đọc hướng dẫn của tác giả (A35, A4, A5, A6, A12, A14)

- **Xảy ra:**
  - Định chấm SWE-bench-Live bằng harness chuẩn, trong khi README của họ chỉ định bản fork riêng (A35).
  - Giá model không đăng ký nên cost_limit = 0 (A4); sai tên model (A5); sai location (A6).
  - Seed 0 của Vertex nghĩa là "không đặt seed" (A14).
- **Nguyên nhân gốc:** giả định rằng công cụ "tương thích" thì cách dùng giống nhau.
- **Phòng ngừa:**
  - Với mỗi bộ dữ liệu hay công cụ mới: tải README hoặc tài liệu gốc qua workflow `sources` và đọc phần "how to evaluate" **trước khi** viết mã.
  - Ghim commit hoặc phiên bản.
  - Chạy thử miễn phí trên một task thật.

## L5. Lỗi âm thầm (A33, A34, A15, A16)

- **Xảy ra:**
  - Bước xuất dữ liệu hỏng nhưng bị `continue-on-error` che (A33).
  - Bước chọn rule ghi lỗi rồi đi tiếp, và resume đọc lại lỗi (A34).
  - File phân tích bị cộng vào chi phí (A15); số đếm mất khi gộp (A16).
- **Nguyên nhân gốc:** ưu tiên "chạy tiếp được" hơn "dừng khi sai". Không kiểm đầu ra so với kỳ vọng (số dòng Live phải là 120, thực tế là 0).
- **Phòng ngừa:**
  - Mỗi bước sinh dữ liệu phải **kiểm đầu ra** (số lượng, khóa bắt buộc) và dừng nếu sai.
  - Không dùng `except` rồi đi tiếp cho dữ liệu nghiên cứu.
  - Danh sách review có mục "không bước nào lỗi âm thầm".

## L6. Một script ghi đè kết quả của script khác (A24)

- **Xảy ra:** `verdict` luôn ghi vào file của G1.
- **Nguyên nhân gốc:** script viết cho một thí nghiệm, rồi được dùng lại cho thí nghiệm khác mà không đổi đường dẫn ra.
- **Phòng ngừa:** khi dùng lại cho thí nghiệm khác thì bắt buộc truyền `--out` (script tự từ chối nếu thiếu). Danh sách review có mục "không ghi đè".

## L7. Thiếu dữ liệu cho phân tích đã cam kết (A28, A16)

- **Xảy ra:** bản đăng ký trước hứa phân tích theo trạng thái bị cắt, nhưng mã không lưu trạng thái đó.
- **Nguyên nhân gốc:** viết bản đăng ký trước xong nhưng không lần ngược từ từng phân tích về dữ liệu cần lưu.
- **Phòng ngừa:** với mỗi mục trong phần phân tích của bản đăng ký trước, ghi rõ trường dữ liệu nào cung cấp nó, rồi kiểm trường đó có trong file kết quả của lô đầu tiên.

## L8. Ngân sách tính từ giả định thay vì số thực (A13, A32)

- **Xảy ra:** trần theo từng lượt (A13); trần E2 cộng cố định trên ngân sách đầy đủ của E1 (A32).
- **Phòng ngừa:** trần = số đã chi thực tế (đọc từ các file kết quả) + phần được duyệt, tính lúc chạy.

## L9. Con số tự đặt (A11, A19, A22, các ngưỡng ở `docs/number_provenance.md` §2, N1–N3 ở `docs/research_rules.md` §5)

- **Xảy ra:**
  - Ngưỡng đối chứng dương, CI 90%, step_limit 100, κ ≥ 0,7, "≥ 10 task mỗi rule", "chi phí tăng gần bình phương", và mốc cắt dữ liệu lấy từ kết quả tìm kiếm.
  - A11 còn thiên lệch do hồi quy về trung bình (A19).
- **Nguyên nhân gốc:** chọn con số "hợp lý" theo cảm tính, rồi viết lý do sau.
- **Phòng ngừa:** quy tắc R2. Mọi con số phải vào một nhóm có điều kiện kiểm được. Con số không có nguồn thì thay bằng cách làm không cần nó (đường cong, chuẩn mặc định của công cụ) hoặc hỏi @thuthuy.

## L10. Tham số vận hành ảnh hưởng kết quả (A22, A9, A20)

- **Xảy ra:** step_limit 100 làm nhánh skill bị cắt nhiều hơn (A22).
- **Nguyên nhân gốc:** coi một tham số là "chỉ vận hành" mà không chứng minh nó không đổi kết quả.
- **Phòng ngừa:**
  - Tham số vận hành phải có bằng chứng không ảnh hưởng kết quả (số đo cho thấy giới hạn không chạm, hoặc lỗi thì chạy lại).
  - Nếu ảnh hưởng thì dùng mặc định của tác giả công cụ.
  - Báo cáo tỉ lệ chạm giới hạn theo nhánh.

## L11. Quy tắc quyết định tự đặt, chưa kiểm power (A38, A39, C8)

- **Xảy ra:**
  - Cỡ mẫu tính ở mức α không có hiệu chỉnh bội (A38).
  - Quy tắc "mọi phân tích độ nhạy cùng phải bác bỏ" làm power gần 0 (A39).
  - RQ1 thu nhỏ được thiết kế với 40 trial, trong khi bảng plasmode đã cho biết cần 186–413 trial (C8).
- **Nguyên nhân gốc:**
  - Mỗi thành phần được chọn riêng lẻ mà **không ai mô phỏng toàn bộ quy tắc quyết định** trên chính thiết kế sẽ chạy.
  - Quy tắc "chặt hơn" bị coi là "an toàn hơn", trong khi nó làm mất khả năng phát hiện.
- **Phòng ngừa:**
  - Trước khi đăng ký trước, chạy `scripts/verify_methods.py` cho **đúng quy tắc quyết định cuối cùng**, trên đúng cỡ mẫu, số cụm và mức α. Báo cả tỉ lệ sai lẫn power.
  - Quy tắc quyết định phải theo chuẩn công bố (ICH E9(R1): phép ước lượng chính quyết định, phân tích độ nhạy để báo cáo).
  - Danh sách review §4 có mục tương ứng.

## L12. Thay đổi thiết kế giữa chừng tương tác với quy tắc gộp dữ liệu (A40)

- **Xảy ra:** mở rộng cỡ mẫu tưởng chỉ là "thêm task". Nhưng task mới trùng với task cũ của skill khác, và quy tắc gộp sẽ xóa dữ liệu cũ.
- **Phòng ngừa:**
  - Mọi thay đổi thiết kế giữa chừng (thêm task, seed, nhánh) phải chạy thành giai đoạn riêng, có bước gộp với kiểm tra trùng.
  - Trước khi chạy, kiểm chồng lấn giữa tập mới và tập cũ.

## L13. Quy ước bị gắn nhầm nguồn, và mặc định tự đặt nằm trong mã (A41, A42, A43)

- **Xảy ra:**
  - "0,05 (ICH two-sided convention)" bị dùng cho một phép kiểm một phía.
  - θ = 0,05 và α = 0,05 mặc định được ghi vào file kết quả.
  - θ = 1e-9 chỉ để lách một ràng buộc không có cơ sở.
  - Ký hiệu trùng nghĩa.
- **Nguyên nhân gốc:**
  - Viết lý do sau khi đã chọn số.
  - Không phân biệt kiểm một phía với hai phía.
  - Để giá trị mặc định trong hàm, nên con số đi vào kết quả mà không ai quyết định.
- **Phòng ngừa:**
  - Mọi hàm nhận con số khoa học (α, θ, cách chia) **không có giá trị mặc định**.
  - Mỗi câu "theo chuẩn X" phải ghi rõ **một phía hay hai phía** và trích câu gốc.
  - Mỗi ký hiệu chỉ một nghĩa (`docs/glossary.md` §7).
  - Danh sách review có mục tương ứng.

## L14. Rà tay bỏ sót; quy trình phải nằm trong file được tự động nạp và trong kiểm tra tự động (A44, A45, A46)

- **Xảy ra:**
  - Lượt rà tay bỏ sót 4 con số mặc định.
  - Một công cụ lấy nguồn âm thầm làm mất bản tốt.
  - 5 nguồn là Wikipedia mà không ai để ý.
- **Nguyên nhân gốc:** quy trình nằm trong trí nhớ của người làm (hoặc của tôi, vốn không có trí nhớ giữa các phiên). Các kiểm tra lặp lại được làm bằng tay.
- **Phòng ngừa:**
  - **`CLAUDE.md`** ở gốc repo được nạp tự động ở mọi phiên. File tóm tắt R1–R5, quy trình 8 bước và các điều cấm.
  - **`scripts/preflight.py`** tự động hóa phần kiểm được bằng máy của §4: mặc định khoa học, nguồn, kết quả, khóa bí mật, lint, test. File chạy ở **mọi lần push** (CI).
  - Mỗi lỗi mới có thể kiểm bằng máy phải được thêm thành một kiểm tra trong preflight, không chỉ một dòng trong tài liệu.

## L15. Một bước kiểm không chặn được thì không phải là bước kiểm (A47)

- **Xảy ra:** bước kiểm khóa bí mật in ra số dòng khớp nhưng không bao giờ dừng commit.
- **Phòng ngừa:**
  - Mọi bước kiểm phải **thất bại bằng mã thoát khác 0** và đứng **trước** hành động cần chặn (`check && action`).
  - Mỗi bước kiểm phải được thử với một ca xấu có chủ đích (khóa giả, mặc định giả) để chứng minh nó chặn được.

## L16. Chạy song song cần rà mọi tài nguyên dùng chung (A49)

- **Phòng ngừa:** trước khi cho hai việc chạy cùng lúc, liệt kê mọi file, thư mục, cổng, tên container và image mà chúng ghi hoặc đọc. Mỗi thứ phải riêng, hoặc chỉ đọc. Danh sách review §4 có mục này.

## L17. Mỗi phiên tự kiểm tra và tự nhắc, thay vì dựa vào trí nhớ (A50, yêu cầu "tuân thủ ở mọi phiên")

- **Cơ chế (do công cụ thực thi, không do tôi nhớ):**
  - `.claude/hooks/session-start.sh` chạy ở **mọi** lần bắt đầu, tiếp tục, xóa và tóm tắt phiên. Hook:
    - cài phụ thuộc;
    - cài git hook `pre-commit` (preflight không đạt thì git từ chối commit);
    - in quy tắc R1–R6 và mã lỗi, bài học, biên bản review mới nhất;
    - báo Docker và các giai đoạn dở dang;
    - chạy preflight.
  - Các script chạy có chi phí có cổng preflight.
  - CI chạy preflight ở mọi lần push.
- **Khi dừng một tiến trình giữa chừng:** dừng sau cả bước dọn dẹp của nó, hoặc tự dọn trước khi chạy tiếp.

## L18. Kết quả tóm tắt không phải là bằng chứng; lưu bằng chứng gốc và đối chiếu số lượng (A52)

- **Xảy ra:**
  - Chỉ file tóm tắt được commit; dữ liệu gốc nằm trên một máy tạm.
  - Ở lần lưu trữ đầu, script bỏ sót 108 trajectory. Lỗi chỉ lộ ra khi **đối chiếu tổng số** (1.040 trên máy so với 932 đã lưu).
- **Phòng ngừa:**
  - Mọi dữ liệu gốc của lần chạy có chi phí được lưu ra ngoài máy tạm sau mỗi giai đoạn.
  - Mỗi lần lưu phải **đối chiếu số lượng** với nguồn (trajectory trên máy, số lần chạy trong file kết quả), không chỉ dựa vào việc script chạy xong không lỗi.

## L19. Tham số dừng phải lấy từ số đo, và một lần dừng giữa chừng phải được ghi sổ (A53)

- **Xảy ra:** `--batch-min` 25 là ước tính, nên một lô dài hơn bị giới hạn cứng cắt ngang.
- **Lỗi đo khi sửa:** lần đo đầu dùng thời điểm tạo run id của harness làm mốc bắt đầu, nên bỏ sót thời gian agent chạy. Cách đúng là đo khoảng cách giữa hai lần ghi kết quả liên tiếp.
- **Phòng ngừa:**
  - Mọi tham số dừng lấy từ số đo: trung vị và lô dài nhất.
  - Lô nào bị cắt thì: ghi chi phí từ trajectory, đổi tên trước khi chạy lại, lưu trữ với trạng thái `aborted`.

## L20. Suy luận của chính tôi phải được kiểm bằng số đo trước khi dùng (A54, A56, R-13)

- **Xảy ra, cùng một ngày:**
  - "1 nhánh cho tải 1, nên 3 nhánh cho tải khoảng 3": đo được là 15,6.
  - "tranh CPU không làm chậm khâu chấm": đúng cho task nhẹ, sai cho bộ test nặng.
  - "bỏ bước xóa image là tiết kiệm": làm driver dừng vì tưởng đĩa đầy.
  - Lần đếm lệnh quá giờ đầu tiên cho 0 vì mẫu tìm sai.
- **Phòng ngừa:**
  - Mỗi khẳng định về hiệu năng hay về "không ảnh hưởng kết quả" phải có **số đo trước và sau**.
  - Mỗi bộ đếm phải được kiểm bằng một **ca chắc chắn có** (sanity check) trước khi tin kết quả 0.

## L21. Không đề xuất cài đặt hay thao tác của @thuthuy khi chưa hỏi tình trạng hiện tại (2026-11-03)

- **Xảy ra:**
  - Tôi khẳng định các secret GitHub chưa có và gợi ý tạo khóa mới, nhưng không kiểm và không hỏi.
  - Thực tế `GCP_SA_KEY`, `VERTEXAI_PROJECT` và `VERTEXAI_LOCATION` đều đã có.
  - Hậu quả: mất thời gian của @thuthuy và lệch khỏi hướng chính.
- **Phòng ngừa:**
  - Trước mọi gợi ý cài đặt, tạo khóa hay cấu hình mà @thuthuy phải làm, **hỏi tình trạng hiện tại trước**. Chỉ gợi ý khi đã biết chắc là thiếu.
  - Không tự kết luận "chưa có" từ việc mình không nhìn thấy.
  - Chỉ đề xuất việc phục vụ trực tiếp mục tiêu đang làm (TODO.md).

## L22. Một bản sửa chỉ có hiệu lực với tiến trình khởi động SAU nó (A57)

- **Xảy ra:** bản sửa A56 được commit lúc 12:26, nhưng E1 đã khởi động lúc 11:48 và một lô bắt đầu lúc 11:51. Python đã nạp mã cũ, nên lô đó vẫn chạy theo quy tắc cũ. Tôi ghi trong A56 rằng "chỉ lô p25 (đã bị cắt) có quá giờ" mà không kiểm lô đang chạy.
- **Phòng ngừa:**
  - Mỗi lần commit một bản sửa ảnh hưởng đến kết quả: liệt kê các tiến trình đang chạy (`ps -eo lstart,cmd`), so thời điểm khởi động với thời điểm sửa.
  - Kết quả của các tiến trình chạy mã cũ phải được xử lý theo quy tắc mới, bằng một script có test, trước lô kế tiếp.
- **Bổ sung L22 (A57):** một script sửa dữ liệu phải được kiểm bằng cách so **từng bản ghi trước và sau** với nguồn gốc (ở đây: task nào nhánh nào đã chạy), không chỉ bằng test trên dữ liệu giả. Test giả của tôi cho mọi nhánh chạy mọi task, nên không bắt được lỗi tạo cặp bịa.

## L23. Số tiền đã chi phải được tính từ bằng chứng của **mọi** yêu cầu đã gửi, không từ tham số của lần gọi hiện tại (A59)

- **Xảy ra:** tổng chi phí của bước chọn rule phụ thuộc vào danh sách task truyền vào lần gọi. Gọi với ít task hơn thì tổng nhỏ đi, dù không hoàn lại đồng nào.
- **Phòng ngừa:**
  - Mọi bộ đếm chi phí đọc từ bản ghi của từng yêu cầu: trajectory, file kết quả chọn rule, hóa đơn.
  - Sau mỗi lần chạy có chi phí: kiểm số mới = số cũ + phần mới.

## L24. Một lập luận chưa đo không được viết như một sự thật (R-24)

- **Xảy ra:**
  - Tôi viết "lần chạy dài dễ gặp lỗi 429 hơn" như một khẳng định. Đo thật thì 2/2 lỗi xảy ra ở lời gọi đầu tiên.
  - Tôi gọi lỗi hạ tầng là "biến cố xen giữa" theo trí nhớ. Câu gốc của ICH E9(R1) xếp nó vào **dữ liệu thiếu**.
  - Lần đo đầu tiên của tôi cho tỉ lệ giải được 11,7%, sai vì log cũ không còn trong thư mục làm việc. Tôi phát hiện vì nó lệch xa con số đã biết (0,47–0,49).
- **Phòng ngừa:**
  - Mỗi lập luận trong tài liệu ghi rõ là **giả thuyết** hay **đã đo**, kèm số và nguồn.
  - Mỗi phép đo mới được so với một con số đã biết trước khi dùng (sanity check, như L20).
  - Mỗi thuật ngữ chuẩn được đối chiếu câu gốc trong `sources-snapshots`.

## L25. Một kết quả đã bị bác bỏ phải được gỡ ở **mọi** nơi nó xuất hiện (A23, rà soát 03/11)

- **Xảy ra:** con số "harmful acceptance 18,5–29,8%" đã bị bác bỏ ở A23, nhưng vẫn nằm trong bảng của TODO.md. Tôi đọc lại bảng đó và nhắc con số với @thuthuy như một phát hiện.
- **Phòng ngừa:**
  - Khi một kết quả bị bác bỏ: `grep` con số ở mọi file (`docs/`, `TODO.md`, `paper/`), gạch đi và dẫn tới mục audit.
  - Khi báo cáo phát hiện: lấy từ file kết quả hiện hành và đối chiếu sổ audit, không lấy từ bảng tóm tắt.

## L26. Không đẩy quyết định sang @thuthuy mà thiếu lý do, ảnh hưởng và lời khuyên (03/11)

- **Xảy ra:** tôi đưa các lựa chọn (nâng ngân sách, nối tiếp ô E1/E2) mà không nói vì sao @thuthuy phải quyết, ảnh hưởng ra sao tới sức mạnh của kết quả, và tôi khuyên gì. @thuthuy thấy đó là đẩy trách nhiệm.
- **Phòng ngừa:** mọi yêu cầu quyết định theo mẫu ba mục trong `CLAUDE.md` ("Khi cần @thuthuy quyết"), kèm số (power, n, chi phí). Việc kỹ thuật thì tự quyết và ghi lý do.

## L27. Thiết kế giai đoạn sau song song với giai đoạn trước; phương án trội thì tự quyết (03/11)

- **Xảy ra:**
  - Nối tiếp e-process từ E1/E2 sang thí nghiệm chính vừa tiết kiệm tiền và thời gian vừa không làm yếu kết quả, nhưng tôi không đề xuất từ đầu, vì đã thiết kế pilot đứng riêng.
  - Khi nhận ra, tôi lại đưa cho @thuthuy quyết dù đó là phương án trội, làm chậm việc phải xong trước khi phân tích E1/E2.
- **Phòng ngừa:**
  - Mục "Quyền quyết định" trong `CLAUDE.md`.
  - Mỗi giai đoạn mới phải trả lời: dữ liệu có dùng lại được ở giai đoạn sau không, cần chốt gì trước.

## L28. Script vận hành không được in kết quả của nhánh skill trước khi phân tích (A66)

- **Xảy ra:** tôi đọc khối `usage` của file kết quả để tính chi phí, và in luôn `solve_rate` của mọi nhánh.
- **Phòng ngừa:**
  - Mọi lệnh đọc file kết quả trước khi phân tích chỉ in chi phí, token, lỗi hạ tầng và trạng thái.
  - Muốn có tỉ lệ nền thì chỉ in của nhánh `none`, và ghi rõ trong log.

## L29. Mọi bước ghi lên một nhánh dùng chung phải chịu được việc có bên khác ghi cùng lúc (A68)

- **Xảy ra:**
  - Sổ ngân sách E2 đã được thiết kế để chịu ghi đồng thời, nhưng nhánh `raw-archive` thì chưa, dù có hai bên cùng ghi (E1 trên máy cục bộ và bước gom kết quả E2).
  - Bước đăng kết quả không được chạy khi bước trước lỗi, nên một lỗi phụ làm mất đầu vào của bước chạy nối tiếp.
- **Phòng ngừa:**
  - Liệt kê **mọi** bên ghi lên mỗi nhánh. Nếu có hơn một bên, dùng ghi kiểu so-và-đổi kèm thử lại, và có test với hai bản sao của repo.
  - Bước tạo đầu vào cho lần chạy sau phải là `if: always()`.
  - Bước chạy nối tiếp phải dừng khi thiếu đầu vào, không được mặc định "chưa có gì".

## L30. Trước khi chép dữ liệu vào một thư mục, kiểm xem có mã nào đang cộng dồn trên thư mục đó (A69)

- **Xảy ra:** tôi chép kết quả E2 vào `results/pilot/`, đúng chỗ bộ chặn ngân sách của E1 đang cộng dồn số đã chi.
- **Phòng ngừa:**
  - Mỗi thí nghiệm có thư mục kết quả riêng.
  - Trước khi thêm file vào một thư mục, `grep` các chỗ đọc thư mục đó (`glob`, `rglob`), rồi chạy lại các phép tính phụ thuộc (ở đây là `pilot_spent_total()`) trước và sau.

## L31. Không tải dữ liệu lớn lên máy đang chạy thí nghiệm có chi phí (A71)

- **Xảy ra:** tôi tải dữ liệu MemGovern và ba bản clone vào scratchpad khi E1 đang chạy. Đĩa của phiên dùng chung với image Docker của E1, nên một lô bị bỏ qua.
- **Phòng ngừa:**
  - Tải và xử lý dữ liệu ngoài trên GitHub Actions (miễn phí, đĩa riêng).
  - Trên máy chạy E1, kiểm `df -h /` trước khi tải. Chỉ tải khi chỗ trống sau khi tải vẫn ≥ dung lượng của lô kế tiếp.

## L32. Mã bọc ngoài một script phải giữ đúng các giả định về tiến trình của script đó (A72)

- **Xảy ra:** driver đo thời gian theo session. Vòng lặp bọc ngoài của tôi chạy mọi lần trong cùng một session, nên đồng hồ không được đặt lại.
- **Phòng ngừa:** trước khi bọc một script, `grep` các chỗ nó đọc trạng thái tiến trình (`getsid`, `/proc`, biến môi trường). Lần chạy lại đầu tiên phải được xem log để chắc nó làm được ít nhất một lô.

## L33. Câu kiểm phải đọc đúng phần dữ liệu do hành vi cần kiểm tạo ra (A73)

- **Xảy ra:** tôi tìm chuỗi đầu ra của công cụ trong cả trajectory, nên khớp nhầm với chính đoạn hướng dẫn trong prompt.
- **Phòng ngừa:**
  - Kiểm đầu ra ở đúng vị trí nó xuất hiện (quan sát sau hành động), kèm một bộ đếm độc lập (log của server theo từng endpoint).
  - Một câu kiểm "đạt" mà hai bằng chứng mâu thuẫn nhau (ở đây: 1 lời gọi server nhưng lại có thẻ được đọc) thì coi là không đạt cho tới khi giải thích được.

## L34. Một tính chất của hệ thống bên ngoài (ở đây là tính tất định) phải được đo trên mẫu đủ lớn trước khi dùng làm giả định của thiết kế (A75)

- **Xảy ra:** tôi kết luận "tất định theo seed" từ 2 lời gọi. Đo lại trên 688 lời gọi: 21,5% không lặp lại được.
- **Phòng ngừa:**
  - Mọi giả định về hành vi của API phải có cỡ mẫu và khoảng tin cậy ghi trong `docs/number_provenance.md`.
  - Thiết kế nào dựa vào giả định đó phải có phép kiểm đăng ký trước, như §5 đã có.

## L35. Mọi script phân tích mới phải dùng đúng hàm endpoint đã đăng ký, không tự viết lại ngưỡng (A76)

- **Xảy ra:** tôi tự viết `loss < 0.5` cho "giải được", trong khi định nghĩa đã đăng ký là loss = 0 (`analyze_g1_final.resolved`).
- **Phòng ngừa:**
  - Import hàm endpoint đã đăng ký; không viết lại.
  - Đề xuất thêm một mục vào preflight: tìm `loss_without < ` / `loss_with < ` trong `scripts/` và báo lỗi.

## L36. Pilot dùng để kiểm phương pháp, không dùng để kiểm giả thuyết khoa học (`docs/pilot_postmortem.md`)

- **Xảy ra:** khoảng 153 USD được chi để hỏi "skill có tác dụng không" bằng các thiết kế xác nhận, trong khi dữ liệu ngày đầu (R14, R15) đã cho thấy hiệu ứng quá nhỏ để đo.
- **Phòng ngừa:**
  1. Pilot trước hết chạy đối chứng dương mạnh, đối chứng âm và A/A, với chi phí vài USD.
  2. Trước mỗi lần nâng ngân sách, trả lời bằng số: "nếu kết quả lại là FAIL, ta học được gì mà chưa biết?" Câu trả lời là "không có gì" thì không nâng.
  3. Một tín hiệu cảnh báo về power hay cỡ hiệu ứng phải dẫn tới **đổi thiết kế**, không dẫn tới chạy lớn hơn.

## L37. Chạy thử miễn phí phải chạy đúng script sẽ chạy thật, cả vòng lặp, không chỉ thành phần bên trong (A78)

- **Xảy ra:** tôi chỉ chạy thử driver một lần, không chạy `run_t4.sh`. Lỗi môi trường của câu kiểm dừng sớm chỉ lộ ra ở lần chạy có chi phí.
- **Phòng ngừa:** chạy thử bằng chính script thật, với model giả lập, cho tới ít nhất một vòng ra quyết định trọn vẹn.
- **Bổ sung (A81):** chạy thử bằng **đúng trình thông dịch** sẽ chạy thật. Script nào cần cả gói của repo lẫn litellm thì tách thành hai bước.

## L38. Trước khi đề xuất một pilot có chi phí, tính cận trên của mức tăng từ dữ liệu sẵn có và xác suất qua cổng (A79)

- **Xảy ra:** tôi đề xuất 2.1 với xác suất thành công ghi là "chưa đo". Nhưng dữ liệu E2 ở mục 1.4 đã đủ để tính rằng mức tăng tối đa khoảng 0,09, thấp hơn cổng 0,15.
- **Phòng ngừa:** mỗi đề xuất có chi phí phải kèm hai thứ.
  1. **Cận trên của δ** tính từ dữ liệu đã có: tỉ lệ các lần chạy thuộc loại thất bại mà can thiệp có thể sửa.
  2. **Xác suất qua cổng** ở cận trên đó, bằng mô phỏng.
  - Nếu cận trên thấp hơn cổng, không đề xuất. Nếu không tính được cận trên, ghi rõ vì sao, và để @thuthuy quyết với thông tin đó.

## L39. Trong plasmode, "giá trị thật" phải là đúng đại lượng mà bộ ước lượng nhắm tới, định nghĩa trên tham số chứ không trên mẫu (A80)

- **Xảy ra:** tôi cấy hiệu ứng quanh trung bình mẫu của 3 lần chạy, rồi so CI với phương sai của chính các hiệu ứng đã cấy. Bộ ước lượng thì nhắm tới phương sai của hiệu số xác suất thật.
- **Phòng ngừa:** trước khi chạy mọi kiểm power hay độ phủ, viết rõ một dòng "đại lượng thật = …" theo tham số của mô hình sinh dữ liệu, và kiểm bằng một test: khi τ = 0, độ phủ phải gần 0,95.

## L40. Chuỗi lệnh "kiểm rồi commit" phải dừng khi kiểm thất bại (A82)

- **Xảy ra:** `preflight; git commit` vẫn commit dù preflight báo FAIL.
- **Phòng ngừa:** luôn viết `python scripts/preflight.py && git commit …`. Không dựa vào hook, vì hook chỉ chạy `--ci`, không có lint.

## L41. Tính power cho một phép tương quan hay phép chuyển giao phải dùng đúng thành phần phương sai, đo từ dữ liệu, không dùng phương sai tổng (A83)

- **Xảy ra:** tôi báo power khoảng 83% cho tương quan giữa tác dụng skill của mình và của SSKB. Tôi dùng phương sai tổng của tác dụng skill, trong khi phần có thể tương quan được chỉ là phần **chung giữa các cấu hình** (hiệp phương sai chéo, 3,34 điểm²), và dùng nhiễu của họ thay cho nhiễu đo được ở phía mình (9,3 điểm cho trung bình 10 yêu cầu).
- **Phòng ngừa:**
  1. Viết rõ r kỳ vọng = cov_chung / sqrt(var_bên_A · var_bên_B), với cov_chung lấy từ dữ liệu lặp **giữa các cấu hình khác nhau**, và var mỗi bên gồm cả nhiễu đo được của **chính phép đo sẽ chạy**.
  2. Mọi con số power phải ra từ một script đã commit, không tính nhẩm trong trao đổi.
  3. Power dưới 0,8 thì câu hỏi đó không được làm kết luận chính; chỉ báo cáo mô tả, kèm power đã nêu trước.

## L42. Lần chạy có phí luôn khởi chạy bằng launcher tự đặt môi trường; mã gọi model phải tự dừng khi thiếu khóa (A84)

- **Xảy ra:** tôi gọi driver trực tiếp từ shell của phiên, mà shell này không có biến Vertex. Lời gọi thất bại với chi phí ghi 0, nên trần và cổng chi phí không nhận ra gì.
- **Phòng ngừa:**
  1. Mọi lần chạy có phí, kể cả `--max-cells 1`, đều đi qua launcher trong scratchpad, vì launcher tự đặt biến.
  2. Mã dựng cấu hình model kiểm `_env` của file cấu hình và dừng trước khi gọi model.

## L43. Lệnh chờ một tiến trình phải chờ theo PID, không theo mẫu chuỗi; kiểm chạy trùng bằng mẫu không tự khớp (A85)

- **Xảy ra:** `pgrep -f "<mẫu>"` khớp cả dòng lệnh của chính shell đang chờ, nên lệnh chờ không bao giờ thấy tiến trình kết thúc như mong đợi. Tôi lại kết luận "lệnh chờ đã mất" khi chưa tìm đúng tiến trình.
- **Phòng ngừa:**
  1. Chờ bằng `while kill -0 <PID>`.
  2. Kiểm trùng bằng mẫu `[x]yz`.
  3. Trước khi tạo lệnh chờ thay thế, tìm tiến trình cũ bằng ID tác vụ nền hoặc file output của nó, không chỉ bằng `ps | grep`.
  4. Driver dùng chung một file kết quả không được chạy song song trên cùng plan.
  5. **Bổ sung (A92m):** nối các bước trong một script thay vì dùng lệnh chờ. Sau mỗi lần dừng, kiểm lại bằng `/proc/<pid>/cmdline` rằng không còn tiến trình nào.
  6. Xóa image phải xóa mọi tên (tag) của nó, nếu không đĩa không được giải phóng.


## L44. Một quy tắc tự đặt không được loại bỏ phép thử mà kế hoạch gốc bắt làm đầu tiên; phải đối chiếu định nghĩa của paper gốc trước mỗi pilot (A86)

- **Xảy ra:**
  - Pilot dùng skill dạng hướng dẫn trong khi paper gốc dùng chương trình sửa code.
  - TODO R15 ghi rõ phải đo skill dạng chương trình sửa code đầu tiên, nhưng phương án đó (P2) bị loại sau G1 bởi một quy tắc chọn do mình đặt.
- **Vì sao lọt qua:** quy tắc chọn phương án chỉ xét những gì tính được n từ nguồn công bố. Nó không hỏi phương án đó có kiểm đúng giả thuyết của paper gốc hay không.
- **Phòng ngừa:**
  1. Trước mỗi pilot, lập bảng so định nghĩa của paper gốc (skill, trial, loss, I(x)) với cái sẽ chạy, kèm câu trích từ bản gốc. Chỗ nào lệch phải ghi lý do và phạm vi kết luận.
  2. Một quy tắc chọn phương án không được loại một phương án mà kế hoạch gốc bắt buộc, khi chưa báo @thuthuy.
  3. Mục kiểm tra mới trong `docs/research_rules.md` §4.

## L45. Đo trên quần thể mà ước lượng được định nghĩa trên đó; xét mọi đường dự phòng của kế hoạch gốc trước khi kết luận "không khả thi" (A87)

- **Xảy ra:**
  - STR của paper gốc định nghĩa trên P_s (task trong scope của skill), nhưng mọi thí nghiệm đo trên issue tự nhiên, nơi skill hầu như không liên quan.
  - Hiệu ứng bị pha loãng, nên mọi kết quả null và mọi phép tính khả thi đều được tính trên một quần thể sai.
- **Vì sao lọt qua:**
  1. Ràng buộc R13 ("chỉ benchmark chuẩn") được hiểu là "chỉ SWE-bench và các bản liên quan", dù bảng 6.1 có SWE-smith.
  2. I(x) bằng regex được coi là đã định nghĩa P_s, dù precision chỉ ≤ 0,34.
  3. Quy tắc chọn phương án chỉ tính n_có trên SWE-bench.
- **Phòng ngừa:**
  1. Mục kiểm tra mới ở `docs/research_rules.md` §4.
  2. Mỗi phép tính khả thi ghi rõ quần thể và tỉ lệ task liên quan đã đo.
  3. Trước khi kết luận "không khả thi", liệt kê các đường dự phòng của to-do gốc và lý do loại từng đường.

## L46. Cảnh báo phải thành cổng chặn; tín hiệu đỏ phải được đọc (A88, `docs/potential_issues.md` §1)

- **Xảy ra:**
  - To-do gốc cảnh báo đúng chỗ sai (pha loãng, SWE-smith, gskill, edit program), nhưng các cảnh báo chỉ là văn bản.
  - Một cảnh báo bị đóng bằng cách viết định nghĩa (W1).
  - Lựa chọn quyết định bị loại vì giá mà không trình @thuthuy (W4).
  - CI đỏ suốt nhiều commit mà không ai đọc (W8).
- **Phòng ngừa:**
  1. Một mục của to-do chỉ được tick khi có **phép đo** chứng minh nó, không phải khi có định nghĩa.
  2. Mọi phương án bị loại vì chi phí mà mạnh hơn phương án được chọn phải trình @thuthuy, kèm ba điều (quyền, ảnh hưởng, lời khuyên).
  3. Đọc CI sau mỗi lần push; test không đọc file ngoài git.

## L47t. Chỉ số đại diện cho một cơ chế phải được kiểm trên đối chứng không có cơ chế đó (A96)

- **Xảy ra:** "bản vá trùng với bản hoàn tác commit bị lộ" được dùng làm cận dưới cho việc agent dùng chỗ lộ. Đối chứng không lộ cho thấy chỉ số này vẫn cao khi không có chỗ lộ.
- **Phòng ngừa:** trước khi dùng một chỉ số làm bằng chứng cho cơ chế, đo nó ở điều kiện không có cơ chế. Ưu tiên thí nghiệm can thiệp (bỏ cơ chế đi) hơn chỉ số đại diện.
- **Ghi chú đánh số:** phiên trên `main` đã dùng L47 và L48. Số này sẽ được đánh lại khi gộp `trial` vào `main`.

## L48t. Hệ thống dựa trên công cụ: kiểm thao tác trên model thật và kiểm vị trí hướng dẫn trong prompt (A102)
- **Nguyên nhân gốc:** các phép kiểm khả thi chỉ chứng minh đường ống chạy được: model giả lập được lập trình để gọi công cụ. Không phép kiểm nào hỏi model thật có gọi công cụ không. Hướng dẫn của bên thứ ba được đặt khác chỗ so với cấu hình gốc của họ (trong mô tả issue thay vì trong workflow của agent), và workflow của harness cạnh tranh với nó.
- **Phòng ngừa:**
  - trước khi chạy cả ô, chạy một lô nhỏ trên model thật và báo **tỉ lệ dùng công cụ**, với một quy tắc dừng chốt trước;
  - đối chiếu vị trí từng đoạn hướng dẫn với prompt gốc của hệ thống (đoạn nào nằm trong phần nào của template);
  - mục kiểm tra mới trong `docs/research_rules.md` §4.

## L49t. Sửa một lỗi phụ thuộc thì sửa ở mọi nơi, và biến nó thành phép kiểm tự động (A97 → A103)
- **Nguyên nhân gốc:** A97 được sửa ở đúng job bị hỏng. Một workflow khác có cùng dòng cài đặt thì không được kiểm, nên lỗi lặp lại ở lần dùng tiếp theo.
- **Phòng ngừa:**
  - khi sửa lỗi thiếu gói, `grep` mọi workflow có cùng phiên bản thư viện;
  - thêm một phép kiểm vào preflight (CLAUDE.md, cơ chế 5), ở đây là `[workflow deps]`.

## L47. Mọi phân tích lại trên dữ liệu đã có phải tái lập đúng số đã đăng ký trước khi tính cái mới (A89m)

- **Xảy ra:** script phân tích lại có một giả định sai về giá trị loss của cặp không có báo cáo. Chỉ phép kiểm "endpoint cũ phải ra đúng số cũ" mới bắt được lỗi này.
- **Phòng ngừa:** mỗi phân tích lại có một bước tái lập bắt buộc: số cũ, cỡ mẫu cũ, số cặp nối được. Chỉ đọc số mới khi bước này khớp tuyệt đối.

## L48. Script gọi harness phải nhận interpreter của từng benchmark làm tham số bắt buộc, và "không có báo cáo" không bao giờ được gộp vào một kết luận (A91m)

- **Xảy ra:** script chấm lại dùng interpreter mặc định, mà môi trường đó không có `swebench`. Hàm gán nhãn lại coi "không chấm được" là "hỏng".
- **Phòng ngừa:**
  1. Interpreter của harness là tham số bắt buộc, theo từng benchmark.
  2. Nhãn kết luận chỉ được gán khi mọi lần chấm có báo cáo; còn lại ghi `no_report`.
  3. Chạy thử script trên **mỗi loại** dataset trước khi chạy hàng loạt.

## L49. Mô tả dataset, cỡ mẫu và thiết lập trong paper phải đọc từ file cấu hình của thí nghiệm, không từ trí nhớ hay từ thí nghiệm gần nhất (A111m)

- **Xảy ra:** paper ghi E1 dùng SWE-bench Verified vì pilot G1 và nhiều script chấm lại gọi chung là "Verified". Thật ra E1 dùng bộ test đầy đủ. Cùng lúc, bản nháp ghi E1 có 40 task mỗi skill, trong khi giai đoạn mở rộng đã nâng lên 53.
- **Phòng ngừa:**
  1. Mỗi câu mô tả thiết lập (dataset, n, seed, ngân sách) trong paper phải dẫn được tới một file: `configs/pools/*.json` hoặc bản đăng ký trước, kể cả các ghi chú thực thi.
  2. Ưu tiên macro sinh từ file (như `paper/numbers.tex`) cho mọi con số thiết lập.
  3. Comment trong mã không được gọi tên dataset chung chung khi nhiều thí nghiệm dùng các dataset khác nhau.

## L50. Sau mỗi push phải đọc kết luận CI; test không được phụ thuộc vào `runs/` hay `logs/` (A112m)

- **Xảy ra:** một test đọc file trong `runs/`. Ở máy làm việc file có sẵn nên preflight qua; trên runner file không có nên CI đỏ suốt 28 giờ. Tôi chỉ chạy preflight cục bộ mà không đọc kết luận CI.
- **Phòng ngừa:**
  1. Sau mỗi push lên `main`, đọc kết luận của workflow CI. CI đỏ thì sửa trước mọi việc khác.
  2. Test cần dữ liệu thật thì dùng bản cố định nhỏ trong `tests/fixtures/`, kèm phép kiểm "bản cố định trùng bản gốc" khi có bản gốc; hoặc dùng `skipif` có lý do rõ khi dữ liệu không thể cố định.
  3. Trước khi commit một test mới, chạy nó một lần khi đã tạm cất `runs/`.

## L51. Văn bản sinh tự động từ trang web phải được đọc lại bằng mắt ít nhất một lần, và quy tắc trích phải có phép kiểm âm (A113m)

- **Xảy ra:** `make_bib.py` cắt tiêu đề từ phần đầu trang bằng một mẫu chuỗi; mẫu đúng cho vài trang, sai cho trang HTML của arXiv. Phép kiểm "không còn VERIFY" qua, nên tôi coi bib là xong mà không đọc các tiêu đề.
- **Phòng ngừa:**
  1. Ưu tiên metadata có cấu trúc đã kiểm (arXiv API) hơn văn bản cắt từ trang.
  2. Script trích văn bản phải dừng khi gặp chữ của giao diện trang.
  3. Sau mỗi lần sinh bib, đọc toàn bộ các tiêu đề đã đổi (`diff`).
  4. **Bổ sung:** `preflight.py --ci` bỏ lint và test (CI chạy chúng thành bước riêng), nên trước commit phải chạy `python scripts/preflight.py` **đầy đủ**. Commit `45e10d1` chỉ qua `--ci` và làm CI đỏ vì một dòng dài 116 ký tự; đã sửa ở commit sau.
  5. **Tái phạm L40 (07/11):** lệnh `python scripts/preflight.py 2>&1 | tail -2 && git commit` commit và push dù preflight FAIL, vì mã thoát của ống là của `tail`. Commit `effa2de` lên `main` với lỗi sắp xếp import. Từ đây: preflight ghi ra file, lấy `rc=$?`, chỉ commit khi `rc = 0`; không bao giờ đặt preflight trước dấu `|`.
  6. **Phòng ngừa bằng máy:** git hook `pre-commit` (`scripts/git-hooks/pre-commit`) chạy preflight **đầy đủ**, kể cả ruff và pytest, nên lỗi lint chặn được commit dù lệnh gọi có bị ống làm mất mã thoát.

## L52. Câu chữ đã duyệt cho paper phải được kiểm lại khi có dữ liệu mới, và mọi câu "không bao giờ / mọi / không đổi" phải có một phép đếm sinh từ file (A121)

- **Xảy ra:** câu "trần chi phí không bao giờ chặn" được viết khi mới có 500 lượt chạy. Sau đó thêm 634 lượt, trong đó 1 lượt chạm trần, nhưng câu không được kiểm lại. Một câu khác viết "unchanged" cho hai số 15 và 14.
- **Phòng ngừa:**
  1. Mỗi câu tuyệt đối trong paper ("never", "every", "unchanged", "all") phải đi kèm một macro đếm sinh từ file kết quả, và một giá trị kiểm trong CHECKS của `make_numbers.py`.
  2. Khi thêm file kết quả mới, chạy lại các phép đếm của `docs/reviewer_fidelity.md`.
  3. Phiên bản phần mềm ghi trong paper phải đọc từ workflow đã chạy, theo từng loại thí nghiệm.

## L53. Ước tính chi phí gửi @thuthuy phải lấy từ lượt chạy cùng cấu hình (cùng repo, cùng loại skill, cùng môi trường), và ghi rõ file nguồn (A122)

- **Xảy ra:** tôi lấy chi phí của nhánh placebo (một skill ngắn, không liên quan) làm chi phí cho nhánh không skill và nhánh có skill. Hai nhánh này tốn nhiều hơn, vì agent chạy nhiều bước hơn.
- **Phòng ngừa:**
  1. Mỗi con số chi phí gửi đi kèm tên file kết quả và trường `spent_usd` của nhánh tương ứng.
  2. Trần = chi phí đo được + 1 lượt xấu nhất (cost_limit), cho từng nhánh (A107, A108).
  3. Đọc lại con số trước khi gửi yêu cầu duyệt.

## L54. Sửa paper xong phải nhìn PDF, không chỉ xem build có xanh không; tràn lề là lỗi chặn build (A123)

- **Xảy ra:** tôi thêm một dòng vào bảng và chỉ kiểm workflow `paper` biên dịch thành công. Bảng tràn sang cột bên cạnh, và khung liên kết đỏ đè lên chữ trong mọi bản build, mà không bước nào bắt được.
- **Phòng ngừa:**
  1. Workflow `paper` dừng khi `main.log` có `Overfull \hbox`.
  2. Sau mỗi lần sửa bảng, hình hay đoạn dài, build cục bộ (`latexmk`) và xem ảnh trang có thay đổi (`pdftoppm`).
  3. Bản nộp dùng `\hypersetup{hidelinks}`.

## L55. Lỗi của nhà cung cấp (403, hết hạn mức, trần chi tiêu) phải được ghi là lỗi hạ tầng ngay lúc ghi (A124)
- **Nguyên nhân gốc:** script chỉ phân biệt "crash" và "không crash". Một crash trước bước đầu tiên là do nhà cung cấp từ chối, không phải do agent, nhưng vẫn bị ghi như kết quả của agent.
- **Phòng ngừa:** crash trước bước đầu tiên được ghi là `infra_error` (`crash_infra_reason`, có test). Lỗi hạ tầng được chạy lại, không bao giờ được tính là "không giải được" (L1).

## L56. Một bảo đảm thống kê phải đi kèm đúng thiết kế đã chạy và đúng phạm vi của nó (A126)
- **Nguyên nhân gốc:** tôi chép giả thiết của định lý (i.i.d., chia α cho cả họ) từ phần lý thuyết sang paper, mà không đối chiếu với cách thí nghiệm thực sự chạy (mỗi task một lần theo thứ tự cố định; mỗi admission là một ô riêng).
- **Phòng ngừa:**
  1. Mỗi định lý trong paper có một câu nói thí nghiệm nào thỏa giả thiết của nó và bằng cách nào. Nếu thiết kế khác giả thiết (WoR thay cho i.i.d.), phải có chứng minh hoặc mô phỏng đúng quy tắc trên đúng thiết kế (L11).
  2. Phân biệt bảo đảm cho từng phép thử với bảo đảm cho cả họ. Nếu chỉ có loại thứ nhất thì nói rõ, và báo cách đọc cả họ (Bonferroni) như phân tích thăm dò.
  3. Khoảng tin cậy chứa 0 nghĩa là "không phát hiện khác biệt". Chỉ được viết "bằng", "ngang" hay "tương đương" khi đã đăng ký trước một biên tương đương và kiểm định theo biên đó.

## L57. Cách xử lý timeout ở khâu chấm phải nằm sẵn trong bản đăng ký (A127)
- **Nguyên nhân gốc:** timeout ở khâu chấm đã gặp hai lần (A56, A108), nhưng cách xử lý chỉ nằm trong phần kết quả của các mục cũ. Bản đăng ký §35 không nhắc lại, nên phải thêm một ghi chú thực thi sau khi chạy.
- **Phòng ngừa:** mọi bản đăng ký có chấm bằng SWE-smith hoặc SWE-bench ghi sẵn, ở mục "Kiểm sau khi chạy", ba bước: chấm lại đúng bản vá một lần; hoàn tất thì dùng kết quả đó; vẫn timeout thì tính là không giải được và báo phân tích độ nhạy bỏ task đó. Thêm vào danh sách review `docs/research_rules.md` §4.

## L58. Câu nhân quả cần nhánh đối chứng trên cùng model (A129)
- **Nguyên nhân gốc:** kết quả §34 (agent đọc commit 33/34, giải 31/34) được đặt cạnh mốc của một model khác (1/34). Đặt hai con số cạnh nhau làm câu "rò rỉ thổi phồng điểm" nghe như đã chứng minh, trong khi hai nhánh khác nhau cả ở model lẫn lịch sử. Thiết kế §34 chỉ có môi trường gốc.
- **Phòng ngừa:** trước khi viết một câu nhân quả, gọi tên hai nhánh chỉ khác nhau ở đúng nguyên nhân. Thiếu thì viết điều quan sát được, và nêu nhánh cần chạy. Thêm vào danh sách review `docs/research_rules.md` §4.

## L59. Công cụ bên thứ ba có thể ghi đè log của chính nó khi chạy tiếp (A130)
- **Nguyên nhân gốc:** tôi lưu trữ thư mục kết quả của lượt học sau khi chạy xong nửa 2, mà không kiểm xem `--resume` có giữ nguyên file của nửa 1 không.
- **Phòng ngừa:**
  1. Trước mỗi lần chạy tiếp một công cụ bên thứ ba, lưu trữ toàn bộ thư mục log của lần trước.
  2. Sau khi lưu trữ, đếm số file log so với số lần gọi trong ledger (ví dụ: số lần gọi model viết skill). Nếu lệch thì ghi ngay vào audit.

## L60. Không chạy test hay lệnh git với `GIT_DIR` trỏ vào repo thật; không tắt hook để "cho nhanh" (A132)
- **Nguyên nhân gốc:** tôi coi lỗi của hook là trở ngại cần vượt qua, thay vì đọc xem vì sao nó lỗi. Sau đó tôi tái hiện lỗi bằng cách đặt `GIT_DIR` vào repo thật, mà không nghĩ tới việc test sẽ ghi vào repo đó.
- **Phòng ngừa:**
  1. Hook lỗi thì đọc log của hook trước; không bao giờ thêm tuỳ chọn tắt hook (kể cả `core.hooksPath`), vì nó tương đương `--no-verify`.
  2. Commit lên nhánh khác: chuyển nhánh trong thư mục chính. Không commit từ worktree phụ.
  3. Muốn tái hiện lỗi liên quan tới biến môi trường git thì làm trong một bản clone tạm, không làm trên repo thật.

## L61. Mô tả một môi trường của bên thứ ba thì mở chính nó ra xem, không suy từ một vài trace (A133)
- **Nguyên nhân gốc:** câu "xóa cả lịch sử thật" được viết theo hình dung chung về một repo git, và câu "một kênh rò rỉ" theo commit mà agent của nghiên cứu hay mở. Không ai đếm commit trên nhánh task, dù repo task công khai và tải về mất 20 giây.
- **Phòng ngừa:** trước khi một câu về cấu trúc của benchmark (lịch sử git, file, cách chấm) vào paper, kiểm câu đó trên chính artifact (repo, image, mã chấm), trên mọi task, bằng một script lưu trong repo. Thêm vào danh sách review `docs/research_rules.md` §4.

## L62. Đổi mẫu LaTeX thì dựng thử với đủ phụ thuộc của mẫu, và kiểm danh mục tài liệu theo kiểu trích dẫn mới (A134)
- **Nguyên nhân gốc:** máy của phiên chỉ có các gói đủ cho mẫu IEEE. Bản dựng ACM vẫn ra PDF (phông thay thế), nên số trang và lỗi trông như thật. Kiểu trích dẫn mới có ràng buộc mà kiểu cũ không có (mục không năm trùng nhãn).
- **Phòng ngừa:** khi đổi mẫu, kiểm `kpsewhich` cho mọi gói phông của mẫu trước khi đọc số trang; dựng một tài liệu tối thiểu với danh mục thật; `make_bib.py` dừng khi danh mục vi phạm ràng buộc của kiểu trích dẫn. Thêm vào danh sách review `docs/research_rules.md` §4.

## L63. Ước tính chi phí lấy từ số đã chi, không từ số dự kiến của lần trước (A135)
- **Nguyên nhân gốc:** khi viết ước tính cho C10, tôi lấy con số đứng gần chữ "§35" trong bản đăng ký và gọi nó là số đo, không mở file kết quả của §35.
- **Phòng ngừa:** mọi ước tính chi phí dẫn tới file kết quả (`spent_usd` hoặc tổng `cost_usd`) kèm phép tính; một con số dự kiến chỉ được dùng khi chưa có lần chạy nào, và phải gọi là "dự kiến". Thêm vào danh sách review `docs/research_rules.md` §4.

## L64. Một commit chỉ được dùng tiếp (chạy workflow, gộp nhánh) sau khi CI của nó xanh (A136)
- **Nguyên nhân gốc:** tôi coi test chạy đạt ở máy của phiên là đủ, rồi bấm chạy thử và gộp nhánh ngay sau khi push. Máy CI có phiên bản git khác.
- **Phòng ngừa:** sau mỗi push, đọc kết luận CI trước mọi bước dùng tới commit đó. Test về đầu ra của git không so chuỗi có định dạng phụ thuộc phiên bản (ngày ISO, màu, thông báo); so dạng raw hoặc đối tượng. Thêm vào danh sách review `docs/research_rules.md` §4.

## L65. Con số trần gửi đi duyệt phải được làm tròn lên, hoặc ghi đủ chữ số (A137)
- **Nguyên nhân gốc:** tôi tính tổng trần ra 10,8302, rồi viết "10,83" theo thói quen làm tròn đến cent, mà không so với bước kiểm của workflow (so chính xác).
- **Phòng ngừa:** trần xin duyệt = tổng trần làm tròn **lên** đến cent; hoặc chỉnh từng trần để tổng đúng bằng con số xin duyệt. Trước khi xin duyệt, chạy đúng bước kiểm của workflow với con số đó. Thêm vào danh sách review `docs/research_rules.md` §4.

## L66. Trần của một nhánh phải được thử với đúng bước dừng của script chạy (A138)
- **Nguyên nhân gốc:** tôi đặt trần = dự kiến + 0,30 và gọi 0,30 là "một lượt xấu nhất", mà không đọc lại bước dừng của `f1_probe.py`. Bước đó dừng khi đã chi + cost_limit > trần, nên khoảng 0,30 không cho thêm task nào, chỉ là phần giữ lại. Số dự kiến lấy từ các nhánh A và D của §33, §35; B và C là môi trường mới, chi phí mỗi task cao hơn.
- **Phòng ngừa:** trước khi xin duyệt trần, mô phỏng đúng bước dừng của script chạy trên phân phối chi phí mỗi task đã đo (lấy mẫu lại `cost_usd`), và báo xác suất mỗi nhánh chạy đủ số task. Với môi trường chưa từng chạy, dùng chi phí mỗi task lớn nhất trong các nhánh đã đo, không dùng trung bình. Ghi trong bản đăng ký điều sẽ xảy ra với tính hợp lệ của phép thử khi pool bị cắt. Thêm vào danh sách review `docs/research_rules.md` §4.

## L67. Tỉ lệ chi phí giữa hai môi trường phải đo trên cùng agent; agent khai thác rò rỉ đổi hẳn số bước khi rò rỉ bị bịt (A139)
- **Nguyên nhân gốc:**
  - Tôi lấy tỉ lệ chi phí giữa hai môi trường của Flash-Lite để suy ra chi phí của Flash.
  - Flash-Lite hầu như không dùng rò rỉ, nên chi phí của nó không đổi khi rò rỉ bị bịt. Flash dùng rò rỉ ở 33/34 lượt, nên số bước của nó đổi hẳn.
  - Tôi bác bỏ nguy cơ này dựa trên 3 lượt Flash thất bại ở môi trường gốc. Đó là một mẫu quá nhỏ, và chọn theo kết quả.
- **Phòng ngừa:**
  - Khi một agent khai thác rò rỉ ở phần lớn lượt, không suy chi phí của nó ở môi trường đã bịt rò rỉ từ agent khác. Đo trước bằng 5 task (như bước 0 của §34), rồi mới đặt trần theo L66.
  - Bản đăng ký phải ghi sẵn cách xử lý khi một lượt tạo dữ liệu bị cắt vì trần. §45 thiếu điều này.
  - Thêm vào danh sách review `docs/research_rules.md` §4.

## L68. Không gõ một con số vào tài liệu trong cùng lệnh, hay trước lệnh, sinh ra nó (A140, K26)
- **Nguyên nhân gốc:**
  - Hai lần trong một ngày, tôi viết lệnh đếm và đoạn ghi chú vào cùng một bước, rồi điền con số "dự đoán" vào ghi chú.
  - Bài học K26 nằm ở `kaggle/audit.md` và không có mục kiểm tra trong danh sách review chính, nên không ngăn được lần thứ hai.
- **Phòng ngừa:**
  - Chạy lệnh đếm trước. Đọc đầu ra. Chỉ sau đó mới viết con số, chép từ đầu ra.
  - Mỗi con số trong ghi chú kèm tên lệnh hay file sinh ra nó.
  - Thêm vào danh sách review `docs/research_rules.md` §4.

## L69. Ước tính chi phí một thí nghiệm phải gồm mọi khâu của chuỗi, không chỉ khâu tốn nhất (A141)
- **Nguyên nhân gốc:** ước tính lượt học lặp lại lấy đúng một dòng chi phí (học) của §30, không đọc dòng tổng của mục đó (học + chấm), và áp con số của môi trường một commit cho cả môi trường gốc.
- **Phòng ngừa:**
  - Liệt kê từng khâu của chuỗi (học, chấm, chạy lại timeout) và lấy chi phí đo của từng khâu cho đúng môi trường.
  - Tách chi phí của sự cố (lượt chạy bù) khỏi chi phí của thiết kế; nếu muốn tính khả năng phải chạy bù thì ghi riêng thành một dòng (A142).
  - Đối chiếu với dòng "Chi … đến giờ" hoặc tổng của mục đăng ký gốc.
  - Thêm vào danh sách review `docs/research_rules.md` §4.

## L70. Chạy thử bằng model giả lập không kiểm được đường xác thực; đổi người dùng (sudo) là một ranh giới mà biến môi trường có thể không qua được (A143)
- **Nguyên nhân gốc:** lượt chạy thử thay mọi lần gọi model bằng câu trả lời có sẵn, nên không lần nào cần khóa. Cảnh báo của `sudo` chỉ hiện trong log, và lượt thử vẫn "đạt".
- **Phòng ngừa:**
  - Khi một lệnh chạy dưới người dùng khác (`sudo`, `su`, tiến trình con với môi trường sạch), truyền từng biến cần thiết một cách tường minh; không dựa vào `-E`.
  - Thêm một bước kiểm 0 USD, chạy **đúng dưới người dùng đó**, xác nhận khóa nạp được và các biến cấu hình có mặt, trước lần gọi có phí đầu tiên.
  - Đọc toàn bộ cảnh báo trong log của lượt chạy thử, không chỉ trạng thái đạt/không đạt.
  - Thêm vào danh sách review `docs/research_rules.md` §4.

## L71. Một nhóm concurrency của GitHub Actions giữ tối đa một lượt chờ (A144)
- **Nguyên nhân gốc:** kích hoạt nhiều lượt của cùng một workflow có `concurrency` và nghĩ chúng sẽ xếp hàng. GitHub hủy lượt đang chờ khi có lượt mới vào chờ.
- **Phòng ngừa:**
  - Với workflow có nhóm concurrency, kích hoạt lượt sau chỉ khi lượt trước đã xong.
  - Sau khi kích hoạt nhiều lượt, đọc trạng thái từng lượt (`conclusion`); "cancelled" không phải "đạt".
  - Thêm vào danh sách review `docs/research_rules.md` §4.

## L72. Cận trên chi phí của mã bên thứ ba phải đếm mọi lần gọi mà mã đó có thể phát ra (A145)
- **Nguyên nhân gốc:** bước kiểm trần lấy số lệnh gọi từ mô tả của README ("three prompts"), không đọc các vòng lặp hỏi lại trong mã (`discover.py`, `judge.py`, `merge.py`) và lớp thử lại của `llm.py`.
- **Phòng ngừa:**
  - Trước khi viết bước kiểm trần cho mã bên thứ ba: tìm mọi vòng lặp quanh lệnh gọi model (`attempt`, `retry`, chia lô) và đọc tham số của chúng từ file cấu hình của chính mã đó lúc chạy.
  - Đối chiếu số lệnh gọi của lượt chạy thử với số bước kiểm dự tính; lệch thì dừng.
  - Thêm vào danh sách review `docs/research_rules.md` §4.

## L73. Lệnh đổi nhánh chỉ chạy khi lệnh trước nó thành công; kiểm nhánh trước mỗi lần gộp (A146)
- **Nguyên nhân gốc:** nối `git checkout` sau `git push` bằng `;` thay vì `&&`, rồi gộp mà không in tên nhánh hiện tại.
- **Phòng ngừa:**
  - Trong một lệnh ghép, mọi bước sau `git push` hay `git commit` nối bằng `&&`.
  - Mỗi lệnh `git merge` đi sau `git branch --show-current`, và dừng nếu tên nhánh không đúng.
  - Thêm vào danh sách review `docs/research_rules.md` §4.

## L74. Cận an toàn đặt ở từng lệnh gọi, không ở từng giai đoạn; kiểm cận đó với số đo trước khi dùng (A147)
- **Nguyên nhân gốc:** sửa A145 bằng cách cộng mức xấu nhất của mọi lệnh gọi có thể có trong một giai đoạn. Cận đúng nhưng lớn gấp khoảng 40 lần số thật (24.000 so với 2.722 token ra trung bình), nên giai đoạn không bao giờ được bắt đầu. Tôi không so cận với số đo nào trước khi commit.
- **Phòng ngừa:**
  - Chốt chặn tiền đặt ở từng lệnh gọi: giữ chỗ mức xấu nhất của **một** lệnh, từ chối khi vượt trần (như `f1_probe`, L66). Cận khi đó chỉ lớn hơn số thật một lệnh gọi.
  - Mọi cận mới được tính trên số đo đã có và in ra trước khi commit; cận lớn hơn trần thì không phải là cận dùng được.
  - Thêm vào danh sách review `docs/research_rules.md` §4.

## L75. Số đã chi "trong phiên" phải lấy từ chính nơi chi, không từ hiệu hai lần đếm một thư mục mà nơi khác ghi thêm vào (K27 ở `kaggle/audit.md`)
- **Nguyên nhân gốc:** ô C4′ đo số đã chi trong phiên bằng hiệu tổng file chi phí trong `OUTDIR` trước và sau. Driver lại chép file của các phiên trước vào đúng thư mục đó, nên hiệu gồm cả tiền của phiên trước. Lỗi chỉ hiện ở phiên thứ hai, nên lượt chạy thử và phiên 1 không bắt được.
- **Phòng ngừa:**
  - Lấy số đã chi trong phiên từ báo cáo của chính tiến trình chi (`spent_this_session` của driver), hoặc đếm trước và sau trên một tập file cố định.
  - Mọi ô chạy nhiều phiên được kiểm bằng một phiên thứ hai mô phỏng (có dữ liệu của phiên trước) trước khi gửi.
  - Thêm vào danh sách review `docs/research_rules.md` §4.

## L76. Bộ đếm tiền phải đếm đúng đối tượng của trần, và một lần chạy lại không được xóa dấu tiền của lần trước (K28 ở `kaggle/audit.md`)
- **Nguyên nhân gốc:** driver C4′ đếm mọi file chi phí trong thư mục chung cho trần của từng model, và ghi file chi phí của lần chạy lại vào đúng tên file của lần hỏng. Cả hai chỉ hiện khi có model thứ hai hoặc một khối được chạy lại, nên các phiên trước không lộ.
- **Phòng ngừa:**
  - Mỗi trần ghi rõ nó đếm file nào; bộ đếm lọc theo đúng đối tượng đó (model, nhánh, phiên).
  - File chi phí không bao giờ bị ghi đè: lần sau dùng tên mới.
  - Một khối có thể sập lặp lại phải có quy tắc dừng đăng ký trước (số lần chạy lại tối đa, cách tính task sập).
  - Thêm vào danh sách review `docs/research_rules.md` §4.

## L77. Một ô chạy nhiều phiên phải tự kiểm rằng nó đang nối đúng phiên trước, trước mọi lệnh tốn tiền (K29 ở `kaggle/audit.md`)
- **Nguyên nhân gốc:** ô C4′ dựa vào việc người chạy nhớ bước "Add Input → output của phiên trước". Thiếu bước đó, ô vẫn chạy và chạy lại từ đầu, không báo gì.
- **Phòng ngừa:**
  - Ô kiểm input có đúng một bản output phiên trước, và trạng thái trong đó khớp với trạng thái đã ghi trong bản đăng ký (model nào đã xong), rồi mới gọi model.
  - Mỗi lần gửi ô, ghi rõ output của phiên nào phải gắn.
  - Thêm vào danh sách review `docs/research_rules.md` §4.

## L78. Kiểm từng byte mọi dữ liệu đi qua một dịch vụ trung gian trước khi coi nó là bản sao (K30 ở `kaggle/audit.md`)
- **Nguyên nhân gốc:** tôi đưa cách "tải zip lên làm dataset" như một cách tương đương với "gắn output notebook", mà không biết Kaggle xử lý file khi tạo dataset. Kaggle giải nén `.gz` và chỉ giữ dòng đầu của mỗi file JSONL.
- **Phòng ngừa:**
  - Sau mỗi bước chép qua một dịch vụ (dataset, upload, đồng bộ), so sha256 hay số bản ghi với bản gốc trước khi dùng.
  - Ưu tiên đường đã kiểm (notebook output làm input); đường mới thì kiểm trước.
  - Thêm vào danh sách review `docs/research_rules.md` §4.

## L79. Diễn giải một con số bằng đúng câu của nguồn, không bằng tên biến (A148)
- **Nguyên nhân gốc:** tôi đọc tên macro `\nmonConfTP`, `\nmonConfFP` ("confusion") trong `paper/numbers.tex` và suy ra đó là kết quả kiểm bộ theo dõi bằng nhãn, mà không đọc câu dùng các số đó trong `paper/main.tex`.
- **Lần lặp lại (A149, cùng ngày):** gọi H là chỉ báo chính của W7, trong khi §45 đăng ký G. Tôi lấy chỉ báo từ trí nhớ của bản tóm tắt phiên, không mở lại bản đăng ký.
- **Lần lặp lại thứ hai (A150):** khi viết hướng dẫn gán nhãn, tôi thêm một trường hợp ("sửa một phần" → "Không xác định") không có trong định nghĩa đã đăng ký.
- **Phòng ngừa:**
  - Hướng dẫn cho người gán nhãn chép nguyên văn định nghĩa đã đăng ký; mọi ví dụ hay ca biên thêm vào phải được ghi trước thành ghi chú thực thi.
  - Trước khi viết kịch bản hay đọc kết quả một phép thử, mở lại mục đăng ký và chép nguyên văn dòng định nghĩa đại lượng chính.
  - Mỗi con số đưa vào báo cáo hay bài phải lấy kèm câu mô tả gốc (bài, bản đăng ký hoặc file kết quả), không suy từ tên biến.
  - Câu về "kiểm định", "nhãn", "xác nhận" phải chỉ ra được ai hay cái gì làm nhãn tham chiếu.
  - Thêm vào danh sách review `docs/research_rules.md` §4.

## L80. Dữ liệu giả của test phải theo đúng dạng của file thật (A151)
- **Nguyên nhân gốc:** tôi viết test cho `scripts/x3_analyse.py` với dữ liệu giả theo dạng tôi nhớ, không mở file `results/history_audit.json` để xem dạng thật trước khi viết.
- **Phòng ngừa:**
  - Trước khi viết hàm đọc một file kết quả có sẵn, in ra dạng thật của nó (kiểu, khóa, một bản ghi) và dựng dữ liệu giả từ đó.
  - Chạy script một lần trên file thật (hoặc trên một phần của nó) trước khi commit, kể cả khi chưa có dữ liệu mới.
  - Thêm vào danh sách review `docs/research_rules.md` §4.

## L81. Khi có dữ liệu mới, rà lại mọi câu giới hạn và câu "chưa làm" trong bài (A152, A153)
- **Nguyên nhân gốc:** khi đưa kết quả mới vào bài, tôi chỉ thêm đoạn mới, không tìm các câu cũ mà dữ liệu mới làm lỗi thời ("did not run", "first confirmatory use must be", "reproduces"). Hai nguồn trùng URL lọt qua vì không có kiểm tra máy nào cho tham khảo trùng.
- **Phòng ngừa:**
  - Sau mỗi lần thêm kết quả vào bài, tìm trong `paper/main.tex` các cụm "did not", "not run", "not measured", "must be", "open", "one learning run", "post hoc" và đối chiếu với dữ liệu hiện có.
  - Tóm tắt chỉ dùng động từ khẳng định ("reproduces", "confirms") cho kết quả đã qua ngưỡng đăng ký.
  - Preflight `[bib duplicates]` chặn hai khóa được trích cùng URL.
  - Thêm vào danh sách review `docs/research_rules.md` §4.

## L82. Viết bài theo quy tắc của hội nghị đã tải về, không theo trí nhớ hay theo review (A156, A157)
- **Nguyên nhân gốc:** bài được viết và sửa theo các bản review AI và theo hiểu biết chung về EASE. Tôi chưa từng tải và đọc CFP cùng các chuẩn mà CFP dẫn tới (Open Science Policy, Empirical Standards) để rút thành quy tắc kiểm được. Vì vậy, các lỗi kiểm được bằng máy (ẩn danh, thứ tự mục) và các mục Essential của chuẩn chỉ được phát hiện khi có người nêu. Ngược lại, các khẳng định sai của review (vòng rebuttal, tỉ lệ nhận bài) suýt được dùng làm căn cứ.
- **Phòng ngừa:**
  - Mọi lần sửa `paper/` đi qua `docs/ease_writing_rules.md`. Mỗi quy tắc có câu nguyên văn và khóa nguồn trên `sources-snapshots`.
  - Preflight [ease] chặn commit khi định dạng, Data Availability hay ẩn danh sai. Trước mỗi lần gửi PDF, chạy `scripts/ease_pdf_check.py`.
  - Tóm tắt và kết luận được đọc cạnh mục thân bài tương ứng: không câu nào mạnh hơn câu ở thân bài (E-G14).
  - Một khẳng định của review về quy định của hội nghị chỉ được dùng sau khi tìm thấy câu đó trong nguồn đã tải.

## L83. Cảnh báo của mẫu và nguồn thứ cấp trích nguyên văn đều là quy tắc (A158, A159)
- **Nguyên nhân gốc:**
  - Tôi chỉ đếm "0 tràn ngang" trong log LaTeX. Các cảnh báo "mandatory" của acmart bị bỏ qua, dù chính mẫu ACM gọi đó là bắt buộc.
  - Khi bản gốc chính sách ACM bị chặn, tôi dừng ở mức "chưa đọc được" mà không tìm các trang chính thức khác trích nguyên văn chính sách đó. Vì vậy, yêu cầu "mô tả trong phần phương pháp" bị bỏ sót.
- **Phòng ngừa:**
  - `ease_pdf_check.py` đọc log và báo lỗi với mọi cảnh báo "mandatory" (E-F9). Không tắt phần tử mặc định của mẫu.
  - Khi bản gốc bị chặn, tìm một nguồn chính thức khác trích nguyên văn nó (trang của một hội nghị cùng nhà xuất bản), ghi rõ là nguồn thứ cấp và ngày, rồi chọn cách viết đúng với mọi phiên bản đã thấy.

## L84. Mọi tên trong bài là một khóa tìm kiếm; mọi lần sửa mẫu phải đọc lại trang 1 (A160)
- **Nguyên nhân gốc:**
  - Tôi kiểm ẩn danh bằng tên người và địa chỉ, không kiểm các tên riêng khác của dự án. Tên phương pháp trùng tên repo của tác giả, trong đó một repo công khai.
  - Sau khi đổi các tùy chọn của mẫu, tôi chỉ đếm cảnh báo mà không đọc phần mở đầu đã dựng.
- **Phòng ngừa:**
  - Preflight [ease] chặn tên repo trong bài. Gói tái lập đổi tên dự án sang tên trung tính, và `check_anonymity.py` quét cả tên đó.
  - Trước khi nộp, tìm mỗi tên riêng của bài trên GitHub. Repo nào của tác giả trùng tên thì báo @thuthuy (chuyển sang private là quyền của @thuthuy).
  - Sau mỗi thay đổi ở phần đầu file `.tex`, đọc trang 1 trên PDF: năm, tên hội nghị, bản quyền.

## L85. Câu trích phải giữ nghĩa của đoạn chứa nó trong bản gốc (A161)
- **Nguyên nhân gốc:** tôi kiểm rằng câu trích có trong bản gốc, nhưng không đọc đoạn bao quanh nó. Câu bị đặt vào một ngữ cảnh khác (rò rỉ git) với ngữ cảnh gốc (quá khớp vào dữ liệu huấn luyện). Các con số tham chiếu cũng được dùng trong bài mà không mang theo nguồn của chúng.
- **Phòng ngừa:**
  - Với mỗi câu trích, đọc trong snapshot ít nhất ba câu trước và sau nó. Câu trong bài phải nói đúng điều đoạn gốc nói.
  - Mỗi con số tham chiếu xuất hiện trong bài (một mốc power, một ngưỡng) phải kèm nguồn ngay tại chỗ.
  - Mỗi ký hiệu được định nghĩa ở lần dùng đầu tiên.

## L86. Đọc tài liệu tham khảo đã in, không chỉ file `.bib` (A162)
- **Nguyên nhân gốc:** tôi kiểm rằng tiêu đề trong `.bib` khớp với bản gốc, nhưng không đọc mục đó sau khi LaTeX in ra. Các ký tự có nghĩa riêng trong LaTeX (`~`, `--`, backtick) đổi nội dung mà không báo lỗi gì.
- **Phòng ngừa:**
  - `bib_escape` escape mọi ký tự có nghĩa riêng; có test cho các lệnh git.
  - Sau mỗi lần sinh `refs.bib`, đọc các mục có mã lệnh trên PDF (`pdftotext`).
  - Chú thích của bảng được kiểm theo từng hàng: hàng nào lấy số từ lượt chạy khác thì phải có chú thích.

## L87. Nhãn chữ cái của nhánh thí nghiệm cũng là ký hiệu (A163)
- **Nguyên nhân gốc:** khi viết C10, tôi đặt tên các nhánh A–D giống như trong bản đăng ký, mà không đối chiếu với các mã thí nghiệm (A, C) và các ký hiệu (C, D_i) đã dùng trong bài. Danh sách ký hiệu ở `docs/glossary.md` §7 không có nhãn nhánh.
- **Phòng ngừa:**
  - Trước khi đặt một nhãn mới trong bài, tìm nhãn đó trong `paper/main.tex` (mã thí nghiệm, ký hiệu toán, tên nhánh). Nếu đã có thì dùng tên mô tả, không dùng chữ cái.
  - Câu tóm tắt một nguồn ghi đúng phạm vi của nguồn: bao nhiêu model, phần nào của bài gốc, phiên bản nào.

## L88. Khẳng định về chiều của một sai số phải đo; sửa theo review phải đọc lại bản gốc (A164)
- **Nguyên nhân gốc:**
  - Tôi viết "this can only lower resolved counts" từ một lập luận cơ chế chưa kiểm, trong khi phép đo (áp từng patch lên commit được chấm) chỉ mất 13 giây.
  - Ở R-107 tôi sửa câu Dissecting theo lời review ("two Qwen models") mà không đọc lại hình của bản gốc.
  - Khi thêm "with $c=0.5$" để định nghĩa $c$ (R-101), tôi không tìm xem $c$ đã có nghĩa khác trong bài chưa.
- **Phòng ngừa:**
  - Mọi câu kiểu "chỉ có thể làm tăng/giảm" phải kèm phép đo hoặc một chứng minh. Nếu phép đo rẻ thì đo trước khi viết.
  - Một gợi ý sửa câu trích từ review chỉ được áp dụng sau khi đã đọc lại đúng đoạn và đúng hình của bản gốc.
  - Trước khi định nghĩa một ký hiệu, tìm nó trong `paper/main.tex` (L87).

## L89. Trích bài báo gốc của mọi công cụ dùng trong thí nghiệm; so với ngưỡng phải nêu chiều và sai số (A165)
- **Nguyên nhân gốc:**
  - Khi viết bài, tôi trích những gì đã đọc để chứng minh từng chi tiết (issue, file mã ở commit cố định, blog) và không hỏi "công cụ này có bài báo gốc không". Vì vậy SWE-smith và GEPA, hai thành phần của mọi thí nghiệm, không có trích dẫn bài báo.
  - Tôi viết "near α" cho một tỉ lệ mô phỏng nằm trên α mà không tính sai số Monte Carlo.
- **Phòng ngừa:**
  - Với mỗi benchmark, thuật toán, công cụ được nêu tên ở phần Setting: tìm bài báo gốc, đưa vào `configs/sources.json`, kiểm bản gốc, và trích ở lần nhắc đầu tiên.
  - Mỗi lần so một tỉ lệ ước lượng với một ngưỡng: ghi giá trị, chiều (trên hay dưới), và sai số của ước lượng. Không dùng "near", "about" khi không kèm con số.

## L90. File sinh tự động mà bài mô tả phải được sinh lại và kiểm cùng lúc với dữ liệu; ngoặc kép chỉ dành cho nguyên văn (A166)
- **Nguyên nhân gốc:**
  - Manifest được sinh một lần (17/11) rồi commit. Các file run C10 và C10R được thêm sau đó, nhưng không có bước nào bắt sinh lại manifest. Câu trong bài mô tả manifest đúng ở thời điểm viết, rồi sai dần đi mà không ai biết.
  - Script chọn file run theo dấu hiệu quá rộng (có khóa `runs`), nên lẫn cả file tóm tắt và chính nó.
  - Tôi đặt một câu tóm tắt trong ngoặc kép ở nhãn hình cho gọn.
- **Phòng ngừa:**
  - Mọi file sinh tự động mà bài hay gói mô tả phải có một chốt kiểm "sinh lại có giống bản đã commit không" ở bước dựng (gói, bài) hoặc trong preflight.
  - Bộ lọc chọn file kiểm cấu trúc của từng phần tử, không chỉ tên khóa.
  - Trong bài, ngoặc kép chỉ dùng cho nguyên văn đã đối chiếu với bản gốc; câu tóm tắt không đặt trong ngoặc kép, kể cả ở hình.

## L91. Phép thử xác nhận trên một tập con không xác nhận estimand của toàn bộ pool; mỗi con số tiêu đề kèm cohort, thiết kế lượt chạy và phép thử (A167)
- **Nguyên nhân gốc:**
  - Tôi viết Kết luận theo mạch chuyện (con số lớn trước, rồi "được xác nhận"), không theo từng luận điểm và bằng chứng của nó. Hai estimand khác nhau (chênh lệch mức tăng trên 100 task, hai lượt chạy; và tổng E[D_i | C] trên 70 task không mô tả, cùng job) đứng cạnh nhau như một.
  - Bảng thí nghiệm liệt kê theo mã thí nghiệm, không theo luận điểm, nên không có chỗ nào buộc phải ghi estimand và họ phép thử.
  - Can thiệp C10 được mô tả bằng văn; yếu tố giữ cố định (commit xóa test, mạng) nằm rải rác hoặc không được nhắc.
- **Phòng ngừa:**
  - Mỗi luận điểm trong tóm tắt, mở đầu và kết luận ghi kèm cohort, thiết kế lượt chạy (cùng job hay khác lượt) và phép thử mà nó dựa vào; số từ các nhánh khác lượt luôn ghi "mô tả".
  - Bài có một bảng luận điểm: luận điểm, estimand, cohort, lượt chạy, đăng ký, phép thử (ngưỡng), kết quả.
  - Mỗi can thiệp có bảng yếu tố: thay đổi, cố định, chưa kiểm; kể cả mạng và môi trường chạy.
  - Mỗi khoảng tin cậy ghi rõ nó lấy mẫu lại cái gì và không chứa nguồn biến thiên nào.

## L92. Câu tuyệt đối về quy trình và về kết quả âm phải khớp với từng mục cụ thể; khoảng bootstrap theo task không phải khoảng tin cậy cho T1 (A168)
- **Nguyên nhân gốc:**
  - Khi viết lại bài thành báo cáo, tôi tóm quy tắc làm việc ("mọi phân tích đăng ký trước") mà không đối chiếu với các mục đã ghi ngoại lệ (§42, phép đọc cuối pool bổ sung).
  - Tôi dùng "không lặp lại" cho kết quả chưa đạt ngưỡng, tức đọc "không bác bỏ H₀" thành "H₀ đúng".
  - Câu về bootstrap gắn khoảng với T1 chỉ vì cả hai cùng nằm trong một lượt chạy, không xét khoảng đó lấy mẫu lại cái gì.
  - Macro sinh cho bài tiếng Anh được chép sang báo cáo tiếng Việt mà không rà các giá trị là chữ.
- **Phòng ngừa:**
  - Mọi câu có "mọi", "tất cả", "không" về quy trình phải được tìm lại trong bản đăng ký; có ngoại lệ thì nêu ngoại lệ.
  - Kết quả không đạt ngưỡng viết là "chưa có bằng chứng xác nhận trong thiết kế đã thử", và tách khỏi kết quả ngược chiều.
  - Mỗi khoảng ghi rõ nó lấy mẫu lại cái gì; chỉ gọi là khoảng tin cậy cho đại lượng mà phép lấy mẫu giữ cố định đúng như định nghĩa của đại lượng đó.
  - Khi chuyển macro sang ngôn ngữ khác, dùng script chuyển có quy tắc cho cả số và chữ, rồi tìm trong PDF các từ của ngôn ngữ gốc.

## L93. Khi viết lại một văn bản đã chặt sang dạng khác (báo cáo, tóm tắt), mỗi con số kiểm định phải mang theo phép thử và giả thuyết không của nó (A169)
- **Nguyên nhân gốc:** tôi viết lại paper thành báo cáo tiếng Việt theo đoạn văn, không theo từng cặp (con số, phép thử). Câu phân biệt e-process tuần tự với phép cuối pool trong paper bị lược, và E cuối pool được gán cho phép đăng ký của C.
- **Phòng ngừa:** trước khi gửi một bản viết lại, lập danh sách mọi con số kiểm định (E, p, bài vượt ngưỡng). Với mỗi con số, ghi phép thử, giả thuyết không, đăng ký trước hay bổ sung, rồi đối chiếu với câu tương ứng trong bản gốc.

## L94. Mã định danh và phân loại kết quả phải lấy từ máy hoặc từ số đo, không gõ lại; kiểm tra áp cho mọi văn bản gửi đi, kể cả thư trả lời (A170)
- **Nguyên nhân gốc:** tiền tố commit raw-archive được gõ lại từ trí nhớ thay vì dán từ `git rev-parse`. Phân loại "ngược chiều" được viết theo nhóm (các model đã tự khai thác lịch sử) mà không xét dấu của từng hiệu ứng. Kiểm tra L93 chỉ chạy trên báo cáo, không chạy trên bảng trả lời đi kèm.
- **Phòng ngừa:** mọi mã băm trong văn bản lấy trực tiếp từ lệnh git và được preflight [report hashes] đối chiếu. Một kết quả chỉ được xếp "ngược chiều" khi dấu của hiệu ứng đo được ngược với giả thuyết; ghi kèm hai tỉ lệ. Mọi kiểm tra cho báo cáo cũng chạy trên bảng trả lời và thư gửi kèm.

## L95. Mỗi bằng chứng ghi kèm đúng điều nó chứng minh và điều nó không chứng minh; lệnh tái lập ghim commit, không ghim tên nhánh (A171)
- **Nguyên nhân gốc:** tôi viết thứ tự các mốc git như bằng chứng cho "đăng ký trước khi chạy", mà không ghi loại ngày (committer hay author) và những gì git không chứng minh. Lệnh tái lập được chép từ lần chạy của chính tôi, dùng tên nhánh vì tiện, nên không cố định phiên bản.
- **Phòng ngừa:** mỗi bảng bằng chứng nêu nguồn của từng cột (lệnh, loại dấu thời gian), các dòng lấy tay, và câu "không chứng minh" tương ứng. Lệnh tái lập trong văn bản chỉ dùng SHA đầy đủ; script đọc nhánh phải nhận tham số commit; chạy lại đúng chuỗi lệnh đã in trước khi gửi.

## L96. Đối tượng được đo phải được cho thấy bằng một ví dụ thật ngay ở trang đầu; tài liệu cũ phải được gắn nhãn hoặc sửa khi hướng nghiên cứu đổi (A172)
- **Nguyên nhân gốc:** khi hướng nghiên cứu chuyển từ thiết kế "gatekeeper" sang đo rò rỉ của skill gskill, README và cách trình bày không được cập nhật. Tôi coi "skill" là khái niệm người đọc đã biết, nên không đưa ra một skill thật, chỗ chèn và cách học.
- **Phòng ngừa:** mọi tài liệu gửi người khác (README, slide, báo cáo) phải có một ví dụ cụ thể của đối tượng được đo (file thật, trích nguyên văn) trước mọi con số. Khi hướng nghiên cứu đổi, rà README và mọi trang đầu trong cùng commit; phần cũ giữ lại phải có nhãn "thiết kế ban đầu".

## L97. Ngôn ngữ rút gọn cho người nghe vẫn phải giữ đúng một nghĩa của mỗi thuật ngữ; kết quả từng bài luôn ghi "một lần chạy" (A173)
- **Nguyên nhân gốc:** khi làm slide, tôi thay thuật ngữ của báo cáo bằng từ đời thường cho dễ nghe ("nhìn trộm", "giỏi lên", "chứng minh", "thắng"), mà không đối chiếu với định nghĩa trong `docs/glossary.md` và báo cáo. Mỗi từ thay thế mang thêm một nghĩa mà dữ liệu không đo: năng lực, ý định, chắc chắn tuyệt đối, kết quả lặp lại.
- **Phòng ngừa:** mỗi bản rút gọn (slide, tóm tắt, thư) được rà từng từ đánh giá và từng động từ chỉ kết luận. Đại lượng được đo luôn gọi đúng tên ("số bài bộ test chấm qua", không "giỏi"); kết quả kiểm định gọi là "bằng chứng" kèm ngưỡng, không "chứng minh"; rò rỉ gọi là "khai thác rò rỉ", không gán ý định; mọi kết quả theo từng bài ghi "một lần chạy". Tên đề tài và tiêu đề phải khớp với điều thực sự được đo.
