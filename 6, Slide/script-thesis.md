# KỊCH BẢN THUYẾT TRÌNH BẢO VỆ KHÓA LUẬN TỐT NGHIỆP (12 PHÚT)

- **Đề tài:** Nghiên cứu mở rộng công cụ USE hỗ trợ đặc tả và kiểm chứng hệ thống đa tác tử (JCM2USE)
- **Sinh viên:** Nguyễn Trung Nghĩa — Khóa QH-2023-K68I-IT20
- **GVHD:** PGS. TS. Đặng Đức Hạnh
- **Cấu trúc:** 22 slide chính (+ 5 slide Backup B1–B5) · **Tổng thời lượng mục tiêu:** 12 phút 00 giây (1.815 từ · ~151 từ/phút)

## Tóm tắt mốc thời gian kiểm soát nhịp nói

- **00:00 – 03:00:** Mở đầu & Đặt vấn đề (Slide 1 – 6)
- **03:00 – 07:55:** Phương pháp JCM2USE (Slide 7 – 14)
- **07:55 – 10:40:** Triển khai & Thực nghiệm (Slide 15 – 19)
- **10:40 – 12:00:** Kết luận, Đóng góp & Cảm ơn (Slide 20 – 22)

## PHẦN 1: MỞ ĐẦU & ĐẶT VẤN ĐỀ (00:00 – 03:00)

### Slide 1 — Trang bìa (`00:00 – 00:20 · 20 giây`)
*[Đứng thẳng, nhìn bao quát hội đồng, mỉm cười tự tin]*

Kính thưa quý thầy cô trong hội đồng. Em là Nguyễn Trung Nghĩa. Hôm nay em xin trình bày khóa luận tốt nghiệp: **Nghiên cứu mở rộng công cụ USE hỗ trợ đặc tả và kiểm chứng hệ thống đa tác tử**, dưới sự hướng dẫn của PGS. TS. Đặng Đức Hạnh.

### Slide 2 — Nội dung trình bày (`00:20 – 00:40 · 20 giây`)
*[Lướt nhanh qua 4 mục]*

Bài trình bày của em gồm bốn phần: trước hết là đặt vấn đề và câu hỏi nghiên cứu; tiếp theo là phương pháp **JCM2USE**; thứ ba là triển khai công cụ cùng kết quả thực nghiệm; và cuối cùng là đóng góp cùng hướng phát triển.

### Slide 3 — Hệ đa tác tử và nền tảng JaCaMo (`00:40 – 01:15 · 35 giây`)
*[Chỉ vào sơ đồ 3 tầng bên phải: giữa (Jason) → dưới (CArtAgO) → trên (Moise)]*

Thầy cô có thể hình dung hệ đa tác tử như một nhóm nhân sự: mỗi thành viên tự quyết định hành động nhưng phối hợp để đạt mục tiêu chung. Nền tảng **JaCaMo** chia hệ thống thành ba lớp: **Jason** là từng tác tử với kế hoạch riêng, **CArtAgO** là môi trường và bảng dữ liệu dùng chung, còn **Moise** là tổ chức quy định nhóm và vai trò. Khi nhiều phiên chạy song song, làm sao biết hệ thống vẫn chạy đúng luật?

### Slide 4 — Thách thức khi kiểm chứng hệ đa tác tử lúc chạy (`01:15 – 01:50 · 35 giây`)
*[Chỉ lần lượt 3 hình minh họa ở nửa dưới của 3 cột 01, 02, 03]*

Kiểm chứng lúc chạy gặp ba thách thức lớn. Thứ nhất là **hành vi xen kẽ**: khi hai phiên đấu giá chạy song song, các lượt trả giá đan xen khiến ta dễ nhầm giá mới thuộc phiên nào. Thứ hai là **kiểm chứng đa chiều**: không chỉ nhìn con số giá, mà phải ghép cùng vai trò quản lý phiên và đối chiếu giá trước đó. Thứ ba là **thiếu dữ liệu quan sát**: nếu bản ghi thiếu mức giá thì đó là *chưa đủ thông tin*, không thể vội kết luận vi phạm.

### Slide 5 — Nghiên cứu liên quan và vấn đề đặt ra (`01:50 – 02:25 · 35 giây`)
*[Lướt nhanh bảng 4 hàng, nhấn giọng ở khung chốt đáy slide]*

Các công cụ hiện có giải quyết rất tốt từng mảnh ghép riêng lẻ. Kiểm chứng mô hình như **MCMAS** kiểm tra trước khi chạy nhưng dễ bùng nổ trạng thái; **RV4JaCa** giám sát lúc JaCaMo chạy nhưng chủ yếu xem luồng thông điệp; **USE/OCL** mạnh về kiểm tra dữ liệu còn **iStar** mạnh về mô tả mục tiêu, nhưng cả hai chưa gắn vào tiến trình đang chạy. Bài toán đặt ra là: làm sao vừa kiểm tra trạng thái, vừa theo dõi mục tiêu ngay khi JaCaMo chạy?

### Slide 6 — Ba câu hỏi nghiên cứu (`02:25 – 03:00 · 35 giây`)
*[Đếm nhịp 1 – 2 – 3 tương ứng 3 thẻ RQ1, RQ2, RQ3]*

Từ đó, em đặt ra ba câu hỏi nghiên cứu cho phần thực nghiệm. **Một là**, khi hai phiên chạy xen kẽ, công cụ có giữ tách biệt đúng dữ liệu, vai trò và lịch sử từng phiên không? **Hai là**, khi có sự cố, công cụ có phát hiện kịp thời vi phạm và phân biệt rõ với thiếu dữ liệu không? **Ba là**, khi đánh giá lại trên đúng vết đã lưu, kết quả có khớp hoàn toàn với lần chạy đầu không?

## PHẦN 2: PHƯƠNG PHÁP JCM2USE (03:00 – 07:55)

### Slide 7 — Tổng quan phương pháp JCM2USE (`03:00 – 03:40 · 40 giây`)
*[Đi con trỏ theo mũi tên Bước 1 → Bước 2 → Bước 3 → Bước 4 → APPROVE / HOLD]*

Em đề xuất phương pháp **JCM2USE**, hoạt động như một trọng tài theo dõi từng bước chạy qua bốn giai đoạn. **Bước 1**, nạp bộ đặc tả luật và mục tiêu vào USE trước khi chạy. **Bước 2**, khi JaCaMo vận hành, công cụ tạm dừng ở các mốc ổn định để chụp trạng thái. **Bước 3**, chuyển ảnh chụp sang biểu diễn thống nhất trong USE, giữ cả trạng thái trước và sau. **Bước 4**, đánh giá đồng thời luật trạng thái và tiến độ mục tiêu: hợp lệ thì **APPROVE** chạy tiếp, còn vi phạm hoặc thiếu dữ liệu thì **HOLD** dừng ngay.

### Slide 8 — Ca dẫn dắt: Đấu giá ngược (Auction) (`03:40 – 04:15 · 35 giây`)
*[Chỉ vào bob, a1/a2, 4 người tham gia và dòng "Trả 20, giá tốt nhất vẫn là 10"]*

Xuyên suốt phần sau, em dùng ví dụ **đấu giá ngược** — ai trả giá *thấp hơn* thì thắng. Tác tử **bob** giữ vai trò tổ chức, mở song song hai phiên **a1** và **a2**, còn bốn tác tử tham gia gửi giá. Chẳng hạn giá tốt nhất đang là 10 mà có lượt trả 20, hệ thống vẫn phải giữ mức 10. Ta cần kiểm soát ba quy tắc: giá không âm và bob theo dõi phiên mở; giá tốt nhất không tăng giữa các mốc; và phiên phải mở trước rồi mới đóng.

### Slide 9 — Vai trò của CSL trong JCM2USE (`04:15 – 04:50 · 35 giây`)
*[Đi từ trái (JaCaMo) → giữa (CSL) → 2 nhánh phải (OCL và iStar)]*

Thành phần đầu vào thứ nhất là ngôn ngữ **CSL**. Trong JaCaMo, thông tin nằm rải rác: hiện vật giữ mức giá, còn tổ chức giữ danh sách vai trò. Nhờ tệp ánh xạ **XML**, CSL gom toàn bộ thông tin đó về một "tờ biên bản thống nhất" trong USE — ghi rõ đang có phiên nào, giá bao nhiêu và ai giữ vai trò gì. Từ chung trạng thái này, **OCL** kiểm tra quy tắc tức thời, còn **iStar** theo dõi tiến độ mục tiêu.

### Slide 10 — Mô hình CSL của Auction (`04:50 – 05:20 · 30 giây`)
*[Chỉ nhanh 3 khối bên phải của Hình 2.3; KHÔNG đọc cây bên trái]*

Đây là mô hình CSL của bài toán đấu giá trên USE. Nhìn sang khung bên phải, cả ba mảnh ghép nằm ngay cạnh nhau: bên trái là thực thể **Auction** chứa giá tốt nhất và trạng thái đóng mở; ở giữa là hai vai trò **auctioneer** và **participant**; bên phải là cơ cấu nhóm **auctionGroup**. Nhờ đó, OCL kiểm tra trực tiếp được phiên đang mở có đúng người tổ chức đang theo dõi hay không.

### Slide 11 — Hai điểm mở rộng của mô hình iStar (`05:20 – 06:00 · 40 giây`)
*[Chỉ cột 1 (điều kiện OCL) → cột 2 (Achieve & Maintain) → ví dụ SafeBid ở đáy]*

Thành phần đầu vào thứ hai là mô hình mục tiêu **iStar**. Mô hình iStar gốc chỉ mô tả tĩnh chứ chưa kiểm tra được bằng dữ liệu lúc chạy. Vì vậy phương pháp **sử dụng mô hình iStar mở rộng** với hai điểm trực quan. **Thứ nhất**, gắn trực tiếp điều kiện OCL vào mục tiêu và nhiệm vụ lá — như **SafeBid** ở đáy slide yêu cầu giá không âm. **Thứ hai**, chia bốn kiểu thời gian: **Achieve** đạt một lần là giữ mãi, còn **Maintain** phải đúng mọi mốc, sai một lần là báo vi phạm ngay.

### Slide 12 — Mô hình iStar của Auction (`06:00 – 06:35 · 35 giây`)
*[Quét tay theo 3 tầng từ trên xuống dưới; KHÔNG đọc từng nút nhỏ]*

Áp dụng vào bài toán đấu giá, ta có sơ đồ mục tiêu gồm ba tầng từ trên xuống: tầng trên là mục tiêu chung của nhóm — hoàn thành phiên và giữ giá không tăng; tầng giữa phân công xuống vai trò người tổ chức và người tham gia; tầng dưới cụ thể hóa thành các nhiệm vụ như mở phiên, ghi nhận giá cải thiện và đóng phiên. Hai phiên **a1** và **a2** dùng chung thiết kế này nhưng theo dõi tiến độ độc lập.

### Slide 13 — Chọn điểm kiểm tra và đồng bộ trạng thái (`06:35 – 07:20 · 45 giây`)
*[Chỉ hộp trái (Bước 2) → mũi tên giữa → hộp phải (Bước 3). KHÔNG đọc mã giả]*

Câu hỏi thực tế khi chạy là: *chụp trạng thái vào lúc nào?* **Thuật toán 1** bên trái chọn các ranh giới sạch sẽ để tạm dừng JaCaMo — khi một nhóm kế hoạch kết thúc, hoặc ngay trước lúc cần kiểm tra khi chuyển thông điệp sang tác tử khác.

Có ảnh chụp rồi, **Thuật toán 2** bên phải đưa dữ liệu vào USE an toàn: kiểm tra ánh xạ XML và liên kết trước, sao lưu trạng thái *trước* rồi mới dựng trạng thái *sau*, đồng thời đồng bộ phiên theo dõi mục tiêu cho từng đối tượng. Nhờ giữ đủ cặp **Trước – Sau**, công cụ mới so sánh được giá có bị tăng lên hay không.

### Slide 14 — Đánh giá trạng thái và mục tiêu (`07:20 – 07:55 · 35 giây`)
*[Chỉ 2 hộp trên (OCL & iStar) → đi xuống 3 thanh quyết định: Đỏ → Cam → Xanh]*

Tại **Bước 4**, USE đánh giá đồng thời bất biến OCL và tiến độ iStar, rồi xét quyết định theo đúng thứ tự ưu tiên từ trên xuống. Ưu tiên cao nhất: hễ có bằng chứng vi phạm, trả ngay **HOLD_FAILURE** để dừng và chỉ rõ lỗi. Thứ hai: chưa thấy vi phạm nhưng thiếu căn cứ, trả **HOLD_UNVERIFIED** — vẫn dừng an toàn mà không đổ lỗi sai. Cuối cùng: đủ dữ liệu và hợp lệ thì trả **APPROVE** để chạy tiếp, kể cả khi có nhiệm vụ đang chờ.

## PHẦN 3: TRIỂN KHAI & THỰC NGHIỆM (07:55 – 10:40)

### Slide 15 — Kiến trúc hệ thống USE-JaCaMo (`07:55 – 08:30 · 35 giây`)
*[Chỉ 2 khối tiến trình ở cột giữa (trên: USE, dưới: JaCaMo) và khối Vết kiểm chứng ở góc phải dưới]*

Về cài đặt, em xây dựng plugin **USE-JaCaMo** theo kiến trúc **hai tiến trình tách biệt**: phần mềm **USE** nằm ở tiến trình phía trên để đánh giá, còn hệ đa tác tử **JaCaMo** chạy riêng ở tiến trình bên dưới. Hai bên trao đổi ảnh chụp và quyết định qua kênh liên lạc. Cách tách này tránh xung đột thư viện, đồng thời lưu toàn bộ ảnh chụp và kết quả thành **vết kiểm chứng** để đánh giá lại mà không cần chạy lại JaCaMo.

### Slide 16 — Bốn kịch bản đấu giá ngược (`08:30 – 08:55 · 25 giây`)
*[Lướt nhanh 4 dòng bảng TN01–TN04]*

Em thiết kế bốn kịch bản trên hai phiên **a1**, **a2** chạy xen kẽ, đối ứng với ba câu hỏi nghiên cứu: **TN01** chạy chuẩn kiểm tra tách riêng hai phiên; **TN02** đánh giá lại 58 bản ghi đã lưu; **TN03** tạo lỗi tăng giá từ 10 lên 20; và **TN04** ẩn đi thuộc tính giá tốt nhất.

### Slide 17 — TN01 · Hai phiên đấu giá tại mốc 41 (`08:55 – 09:30 · 35 giây`)
*[Chỉ thẳng vào dòng cuối ObserveBid của bảng trái (PENDING) và bảng phải (FULFILLED)]*

Kết quả **TN01** trả lời câu hỏi thứ nhất. Tại cùng mốc 41, sự tách biệt thể hiện rất rõ: phiên **a1** bên trái chưa có giá mới nên nhiệm vụ ghi nhận giá cải thiện vẫn ở trạng thái **PENDING** — đang chờ; trong khi **a2** bên phải đã có giá thấp hơn nên chuyển sang **FULFILLED**. Dù a1 đang chờ, USE vẫn trả **APPROVE** để chạy tiếp, và đến mốc 58 cả hai phiên đều hoàn thành độc lập.

### Slide 18 — TN02 · Đánh giá lại vết đã lưu (`09:30 – 10:00 · 30 giây`)
*[Chỉ vào 2 hộp kết quả "Khớp ở 58/58 mốc"]*

Sang **TN02** để trả lời câu hỏi thứ ba về tính tái hiện. Em cho USE đánh giá lại ngoại tuyến toàn bộ 58 bản ghi của TN01 trên cùng đặc tả và ánh xạ. Ở cả **58 trên 58 mốc**, mọi quyết định của USE cùng danh sách mục tiêu, nhiệm vụ đã đạt đều trùng khớp hoàn toàn với lần chạy đầu — trong phạm vi vết đã lưu của TN01.

### Slide 19 — TN03 và TN04 · Hai lý do tạm dừng (`10:00 – 10:40 · 40 giây`)
*[Chỉ đối chiếu nửa trái (HOLD_FAILURE) và nửa phải (HOLD_UNVERIFIED)]*

Cặp kịch bản cuối trả lời câu hỏi thứ hai: **phân biệt lỗi thật với thiếu dữ liệu**. Ở **TN03** bên trái, khi giá bị ghi đè từ 10 lên 20, dù 20 vẫn là số dương hợp lệ, công cụ vẫn dựa vào lịch sử để phát hiện vi phạm mục tiêu giá không tăng và dừng ngay tại mốc 22 với **HOLD_FAILURE**. Ngược lại, ở **TN04** bên phải, khi ẩn giá tốt nhất, công cụ dừng kịp thời với **HOLD_UNVERIFIED** kèm lý do thiếu thuộc tính. Hai tình huống được tách bạch hoàn toàn.

## PHẦN 4: KẾT LUẬN, ĐÓNG GÓP & CẢM ƠN (10:40 – 12:00)

### Slide 20 — Đóng góp của khóa luận (`10:40 – 11:05 · 25 giây`)
*[Nhấn gọn 2 thẻ 01 và 02]*

Tóm lại, khóa luận có hai đóng góp chính. Thứ nhất là đề xuất phương pháp **JCM2USE**, kết nối trực tiếp kiểm tra trạng thái dữ liệu–tổ chức với theo dõi tiến độ mục tiêu lúc JaCaMo đang chạy. Thứ hai là xây dựng phần mở rộng cho USE và kiểm chứng tính khả thi qua bốn kịch bản đấu giá.

### Slide 21 — Giới hạn và hướng phát triển (`11:05 – 11:45 · 40 giây`)
*[Nói điềm tĩnh, cầu thị; chỉ theo 3 hàng của bảng]*

Khóa luận vẫn còn ba giới hạn rõ rệt. Thứ nhất, ánh xạ XML còn khai báo thủ công — hướng tới sẽ xây dựng các mẫu ánh xạ tái sử dụng. Thứ hai, thời điểm chụp phụ thuộc nhóm kế hoạch và lúc chuyển giao nên chụp cuối nhóm có thể bỏ lỡ giá trung gian như 10 trước 20 — hướng cải tiến là cho phép đặt mốc theo sự kiện nghiệp vụ như mỗi lần trả giá. Cuối cùng, hệ thống mới thử trên một máy nên bước tiếp theo sẽ mở rộng đa máy và đo độ trễ kiểm chứng.

### Slide 22 — Cảm ơn (`11:45 – 12:00 · 15 giây`)
*[Cúi chào nhẹ, giữ nụ cười]*

Trên đây là toàn bộ phần trình bày của em. Em xin chân thành cảm ơn quý thầy cô trong hội đồng đã lắng nghe và rất mong nhận được góp ý cùng câu hỏi của quý thầy cô ạ.

---

## PHỤ LỤC HỎI ĐÁP (Q&A) — KHÔNG TÍNH VÀO 12 PHÚT

### A. Gợi ý trình bày nhanh 5 slide Backup (B1–B5)

#### [B1] Luồng tương tác giữa JaCaMo và USE
Plugin biên dịch CSL sang mô hình trong lõi USE và phân tích iStar trước khi chạy. Tại mỗi mốc, JaCaMo tạm dừng, gửi ảnh chụp và chờ phản hồi. JaCaMo chỉ chạy tiếp khi tất cả yêu cầu trong đợt dừng đều nhận **APPROVE**; nếu có lệnh dừng, hết thời gian chờ hoặc lỗi liên lạc, hệ thống vẫn giữ trạng thái tạm dừng an toàn.

#### [B2] Theo dõi một phiên đấu giá trên USE
Giao diện chia đôi để đối chiếu trực tiếp: bên trái là dữ liệu từ JaCaMo (Project, Agents, Artifacts, Console), bên phải là kết quả trong USE. Em chọn mốc ở thẻ **Checkpoints**, xem trạng thái đối tượng ở **OAL State**, rồi sang **iStarSCN** để chuyển giữa a1 và a2 tại cùng một thời điểm.

#### [B3] Thời điểm kiểm tra ảnh hưởng thế nào đến kết quả?
Nếu kiểm tra lúc chuyển giao (**AGENT_HANDOFF**), công cụ thấy đủ cả giá 10 và 20 nên chặn kịp tại mốc 22. Nếu chỉ kiểm tra cuối nhóm kế hoạch (**PLAN_COMPLETED**) thì chỉ còn thấy giá 20, bỏ lỡ bằng chứng giá tăng. Khi thiếu giá ở TN04, cả hai cách đều phát hiện nhưng chụp cuối nhóm xảy ra sau khi bước kế tiếp đã chạy.

#### [B4] Trạng thái CSL tại mốc 47 và mô hình iStar của Auction
Ba khung bên trái cùng biểu diễn một trạng thái CSL duy nhất ở mốc 47: khung trên là quan hệ phạm vi chứa đựng, khung giữa là thành viên và vai trò, khung dưới là quan hệ quan sát của tác tử. Bên phải là mô hình mục tiêu iStar dùng chung, nhưng tiến độ của a1 và a2 được theo dõi tách biệt.

#### [B5] Bằng chứng kiểm chứng trực tiếp trên USE
Cột giữa là bằng chứng giá tăng trong TN03: hai ảnh trên ghi nhận giá lần lượt là 10 và 20; tại mốc 22, cả 17 lượt kiểm tra bất biến OCL đều PASS, nhưng mục tiêu duy trì **BidNeverIncreases** bị VIOLATED nên USE trả **HOLD_FAILURE**. Cột phải là TN04: thiếu thuộc tính **best_bid** nên USE trả **HOLD_UNVERIFIED** với mã `ATTRIBUTE_VALUE_MISSING`.

### B. Gợi ý trả lời 4 câu hỏi trọng tâm Hội đồng thường hỏi

**Câu 1: Ranh giới giữa phần kế thừa (USE, CSL, iStar mở rộng) và phần đóng góp của em là gì?**
Em kế thừa nền tảng USE, ngôn ngữ CSL và mô hình iStar mở rộng có ngữ nghĩa thời gian (từ nghiên cứu của nhóm SME Lab). Đóng góp của khóa luận là kết nối trực tiếp tiến trình chạy JaCaMo với USE: Thuật toán 1 chọn ranh giới điểm kiểm tra ổn định, Thuật toán 2 chiếu ảnh chụp có bảo toàn định danh và cặp trạng thái trước–sau, thích ứng trạng thái PENDING cùng cơ chế tách phiên theo `@csl-context`, cơ chế phản hồi 3 mức (`APPROVE`, `HOLD_FAILURE`, `HOLD_UNVERIFIED`), và cài đặt hoàn chỉnh plugin `USE-JaCaMo` kèm chế độ Replay.

**Câu 2: Tại sao mới thử nghiệm trên bài toán Auction và chưa đo độ trễ kiểm chứng?**
Bài toán Auction tuy gọn trên không gian cục bộ nhưng hội tụ đủ các thách thức cốt lõi của đề tài: nhiều phiên chạy xen kẽ (`a1`, `a2`), ràng buộc nối dữ liệu với vai trò tổ chức, mục tiêu duy trì dùng `@pre` và nhiệm vụ kéo dài nhiều mốc. Do ưu tiên kiểm chứng tính đúng đắn cơ chế trước, việc mở rộng sang hệ phân tán nhiều nút và đo đạc chi phí độ trễ được xác định là hướng phát triển tiếp theo (Slide 21).

**Câu 3: Nếu chụp cuối nhóm kế hoạch có thể bỏ sót giá trung gian 10 → 20 thì độ tin cậy đến đâu? (Mở B3)**
Theo lý thuyết kiểm chứng lúc chạy (Mục 1.5.3), kiểm chứng dựa trên ảnh chụp chỉ khẳng định trong phạm vi độ phân giải các mốc đã quan sát. Đối chứng ở Backup B3 cho thấy rõ: mốc `AGENT_HANDOFF` giữ đủ cặp 10 và 20 và chặn kịp bước kế tiếp; hướng cải tiến tự nhiên là cho phép đặt mốc theo sự kiện nghiệp vụ cụ thể như mỗi lần trả giá.

**Câu 4: Chứng minh ở TN03 các bất biến OCL vẫn PASS nhưng lỗi nằm ở lịch sử? (Mở B5)**
Trên Backup B5 (cột giữa): hai ảnh nguồn ghi nhận giá lần lượt là 10 rồi 20; tại mốc 22, bảng OCL xác nhận 17/17 lượt đánh giá bất biến đều PASS (vì 20 vẫn không âm), nhưng bảng `iStarSCN` đánh dấu mục tiêu `BidNeverIncreases` là `VIOLATED` và trả `HOLD_FAILURE`.
