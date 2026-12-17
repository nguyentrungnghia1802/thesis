# KỊCH BẢN THUYẾT TRÌNH BẢO VỆ KHÓA LUẬN TỐT NGHIỆP (12 PHÚT)

- **Đề tài:** Nghiên cứu mở rộng công cụ USE hỗ trợ đặc tả và kiểm chứng hệ thống đa tác tử (JCM2USE)
- **Sinh viên:** Nguyễn Trung Nghĩa — Khóa QH-2023-K68I-IT20
- **GVHD:** PGS. TS. Đặng Đức Hạnh
- **Cấu trúc:** 22 slide chính (+ 7 slide Backup B1–B7) · **Tổng thời lượng mục tiêu:** 12 phút 00 giây

## Tóm tắt mốc thời gian kiểm soát nhịp nói

- **00:00 – 03:00:** Mở đầu & Đặt vấn đề (Slide 1 – 6)
- **03:00 – 07:35:** Phương pháp JCM2USE (Slide 7 – 14)
- **07:35 – 10:35:** Triển khai & Thực nghiệm (Slide 15 – 19)
- **10:35 – 12:00:** Kết luận & Đóng góp (Slide 20 – 22)

## PHẦN 1: MỞ ĐẦU & ĐẶT VẤN ĐỀ (00:00 – 03:00)

### Slide 1 — Trang bìa (`00:00 – 00:20 · 20 giây`)
*[Đứng thẳng, nhìn bao quát hội đồng, mỉm cười tự tin]*

Kính thưa quý thầy cô trong hội đồng. Em là Nguyễn Trung Nghĩa. Hôm nay em xin trình bày khóa luận tốt nghiệp: **Nghiên cứu mở rộng công cụ USE hỗ trợ đặc tả và kiểm chứng hệ thống đa tác tử**, dưới sự hướng dẫn của PGS. TS. Đặng Đức Hạnh.

### Slide 2 — Nội dung trình bày (`00:20 – 00:40 · 20 giây`)
*[Lướt nhanh qua 4 mục]*

Bài trình bày của em gồm bốn phần: trước hết là đặt vấn đề và mục tiêu của đề tài; tiếp theo là phương pháp JCM2USE; thứ ba là triển khai công cụ cùng kết quả thực nghiệm; và cuối cùng là đóng góp cùng hướng phát triển.

### Slide 3 — Hệ đa tác tử và nền tảng JaCaMo (`00:40 – 01:15 · 35 giây`)
*[Chỉ vào sơ đồ 3 tầng bên phải: giữa (Jason) → dưới (CArtAgO) → trên (Moise)]*

Thầy cô có thể hình dung hệ đa tác tử như một đội nhóm tự chủ: mỗi thành viên tự quyết định hành động nhưng phối hợp để đạt mục tiêu chung. Để xây dựng hệ thống như vậy, nền tảng lập trình hướng đa tác tử JaCaMo — ra mắt năm 2013 — tích hợp ba chiều: Jason cho từng tác tử, CArtAgO cho môi trường hiện vật dùng chung, và Moise cho cấu trúc tổ chức. Dù JaCaMo điều phối tốt cả ba chiều, khi hệ thống chạy thực tế vẫn thiếu một cơ chế kiểm chứng hình thức thống nhất để vừa kiểm tra tính hợp lệ trạng thái, vừa đối chiếu bằng chứng tiến độ mục tiêu.

### Slide 4 — Thách thức khi kiểm chứng hệ đa tác tử lúc chạy (`01:15 – 01:50 · 35 giây`)
*[Chỉ lần lượt 3 hình minh họa ở nửa dưới của 3 cột 01, 02, 03]*

Khi kiểm chứng hệ đa tác tử ngay lúc chạy, ta gặp ba thách thức lớn. Thứ nhất là hành vi động và xen kẽ: nhiều tác tử và tiến trình chạy song song, cập nhật hiện vật liên tục khiến ta dễ nhầm thay đổi mới thuộc về ngữ cảnh nào. Thứ hai là kiểm chứng đa chiều theo lịch sử: không chỉ nhìn dữ liệu hiện tại, mà phải ghép cùng vai trò tổ chức và đối chiếu tiến độ mục tiêu qua nhiều mốc thời gian. Thứ ba là sự bất định khi quan sát: dữ liệu thu về có thể bị thiếu thuộc tính bắt buộc, lúc đó là chưa đủ căn cứ chứ không thể vội kết luận vi phạm.

### Slide 5 — Nghiên cứu liên quan và vấn đề đặt ra (`01:50 – 02:25 · 35 giây`)
*[Lướt nhanh bảng 4 hàng, nhấn giọng ở khung chốt đáy slide]*

Để giải quyết ba thách thức đó, em đã khảo sát các hướng nghiên cứu hiện có và thấy mỗi hướng mới giải quyết tốt một mảnh ghép riêng lẻ. Kiểm chứng mô hình như MCMAS kiểm tra trước khi chạy nhưng dễ bùng nổ trạng thái; RV4JaCa giám sát được lúc JaCaMo chạy nhưng chỉ theo dõi luồng thông điệp; USE/OCL mạnh về kiểm tra bất biến dữ liệu còn iStar mạnh về mô tả mục tiêu, nhưng cả hai chưa gắn vào tiến trình đang chạy. Khoảng trống đặt ra là cần một giải pháp kết nối kiểm tra trạng thái với theo dõi mục tiêu ngay khi JaCaMo thực thi.

### Slide 6 — Định hướng giải pháp JCM2USE & Mục tiêu (`02:25 – 03:00 · 35 giây`)
*[Đếm nhịp 1 – 2 – 3 tương ứng 3 thẻ i), ii), iii)]*

Từ khoảng trống đó, em tận dụng thế mạnh của USE/OCL và iStar để đề xuất phương pháp JCM2USE với ba mục tiêu chính. Thứ nhất, đặc tả thống nhất dữ liệu và tổ chức bằng CSL, gắn với mô hình mục tiêu iStar mở rộng có ngữ nghĩa thời gian. Thứ hai, xây dựng cơ chế đồng bộ bảo toàn định danh khi chạy xen kẽ và đánh giá phân biệt rõ ba mức: hợp lệ, vi phạm và thiếu dữ liệu. Thứ ba, cài đặt thành công plugin USE-JaCaMo có hỗ trợ lưu vết, đánh giá lại và kiểm chứng qua thực nghiệm.


## PHẦN 2: PHƯƠNG PHÁP JCM2USE (03:00 – 07:35)

### Slide 7 — Tổng quan phương pháp JCM2USE (`03:00 – 03:45 · 45 giây`)
*[Đi con trỏ theo 3 đầu vào → Bước 1 → Bước 2 → Bước 3 → Bước 4 → APPROVE / HOLD]*

Cụ thể, JCM2USE tập trung kiểm chứng trên chính lần chạy đang quan sát của hệ thống, hoạt động như một trọng tài qua bốn bước. Đầu vào gồm bộ đặc tả yêu cầu, chương trình JaCaMo và bộ dữ liệu kịch bản chạy. Bước 1, nạp và biên dịch đặc tả vào USE trước khi chạy. Bước 2, khi JaCaMo vận hành, Thuật toán 1 tạm dừng ở các mốc ổn định để chụp trạng thái. Bước 3, Thuật toán 2 chiếu ảnh chụp sang trạng thái CSL trong USE, giữ cả trạng thái trước và sau. Bước 4, đánh giá đồng thời luật trạng thái và tiến độ mục tiêu: hợp lệ thì APPROVE chạy tiếp, còn vi phạm hoặc thiếu dữ liệu thì HOLD dừng ngay.

### Slide 8 — Vai trò của CSL trong JCM2USE (`03:45 – 04:20 · 35 giây`)
*[Đi từ trái (JaCaMo) → giữa (CSL) → 2 nhánh phải (OCL và iStar)]*

Thành phần đặc tả thứ nhất là ngôn ngữ CSL. Trong hệ đa tác tử JaCaMo, thông tin nằm phân tán ở nhiều nơi: hiện vật giữ thuộc tính dữ liệu, còn tổ chức giữ danh sách nhóm và vai trò. CSL vừa đóng vai trò bản thiết kế đầu vào, vừa là khuôn mẫu để tệp ánh xạ XML gom toàn bộ thông tin đó về một trạng thái thống nhất trong USE lúc chạy. Từ chung một trạng thái này, OCL kiểm tra các bất biến hợp lệ, còn iStar đọc dữ liệu để theo dõi tiến độ mục tiêu.

### Slide 9 — Minh họa mô hình CSL của Auction (`04:20 – 04:55 · 35 giây`)
*[Giới thiệu ngắn Auction rồi chỉ 3 khối Entity – Role – OrgCtx trên sơ đồ]*

Để minh họa cụ thể, em lấy ví dụ bài toán đấu giá ngược — nơi người tổ chức mở các phiên đấu giá và người tham gia gửi mức giá thấp dần để thắng. Trên mô hình CSL của bài toán này, cả ba thành phần nằm ngay cạnh nhau: bên trái là thực thể Auction chứa giá tốt nhất và trạng thái đóng mở; ở giữa là hai vai trò người tổ chức và người tham gia; bên phải là cấu trúc nhóm auctionGroup. Nhờ kết nối sẵn như vậy, OCL có thể kiểm tra trực tiếp xem phiên đang mở có đúng người tổ chức đang theo dõi hay không.

### Slide 10 — Mô hình mục tiêu iStar mở rộng (`04:55 – 05:35 · 40 giây`)
*[Chỉ hai cột phía trên, sau đó lần theo sơ đồ nhiệm vụ từ trái sang phải.]*

CSL cho biết trạng thái của hệ thống. Với iStar mở rộng, ta còn theo dõi được tiến độ. Mục tiêu lá có thể gắn một điều kiện OCL. Nhiệm vụ lá có tiền điều kiện và hậu điều kiện. Khi cần so sánh với mốc trước, ta dùng `@pre`.

Có bốn cách đánh giá mục tiêu. Achieve chỉ cần đạt một lần. Maintain phải đúng ở mọi mốc. Sustain yêu cầu duy trì sau khi đạt, còn None chỉ xét mốc hiện tại.

Với nhiệm vụ, khi tiền điều kiện đã thỏa mà hậu điều kiện chưa thỏa, USE ghi nhận PENDING, tức đang chờ. Khi hậu điều kiện thỏa, nhiệm vụ chuyển sang FULFILLED.

### Slide 11 — Minh họa mô hình iStar của Auction (`05:35 – 06:10 · 35 giây`)
*[Quét tay theo 3 tầng đã khoanh vùng từ trên xuống dưới]*

Áp dụng vào bài toán đấu giá, ta có sơ đồ mục tiêu ba tầng từ trên xuống: tầng trên là mục tiêu chung của nhóm như hoàn thành phiên và duy trì giá không tăng; tầng giữa phân công xuống vai trò người tổ chức và người tham gia; tầng dưới cụ thể hóa thành các nhiệm vụ lá như ghi nhận giá cải thiện và đóng phiên. Khi nhiều phiên chạy song song, chúng dùng chung thiết kế này nhưng được theo dõi tiến độ hoàn toàn độc lập.

### Slide 12 — Thuật toán 1. Chọn điểm kiểm tra và gom nhóm kế hoạch (06:10 – 06:30 · 20 giây)
*[Chỉ PLAN_ENTRY và PLAN_EXIT.]*

Thuật toán một gom các kế hoạch cùng ý định. Khi kế hoạch gốc kết thúc, công cụ tạo yêu cầu kiểm tra cho cả nhóm. Tại mốc đã chọn, JaCaMo tạm dừng, chờ trạng thái ổn định rồi gửi ảnh chụp sang USE.

### Slide 13 — Thuật toán 2. Chiếu ảnh chụp nguồn sang trạng thái CSL (06:30 – 06:55 · 25 giây)
*[Chỉ findOrCreate và cặp trạng thái trả về.]*

Thuật toán hai dùng ánh xạ XML để dựng lại đối tượng và liên kết trong USE. Nhờ giữ nguyên định danh, công cụ nhận ra cùng một đối tượng qua nhiều mốc và lưu được trạng thái trước và sau cập nhật. USE cũng đồng bộ một phiên iStar riêng cho từng đối tượng ngữ cảnh.

### Slide 14 — Đánh giá trạng thái và mục tiêu (`06:55 – 07:35 · 40 giây`)
*[Chỉ hai nội dung kiểm tra, sau đó lần lượt chỉ ba dòng từ trên xuống.]*

Sau khi đồng bộ, USE kiểm tra các bất biến OCL trên trạng thái hiện tại và cập nhật tiến độ mục tiêu iStar theo lịch sử từng phiên. Để so sánh hai mốc, USE dùng @pre để đọc giá trị trước đó.

USE ưu tiên báo vi phạm và yêu cầu tạm dừng. Nếu chưa thấy vi phạm nhưng thiếu dữ liệu, JaCaMo cũng tạm dừng để tránh kết luận sai. Khi đủ dữ liệu và không có vi phạm, JaCaMo được chạy tiếp, kể cả khi còn nhiệm vụ đang chờ, tức PENDING. USE lặp lại việc kiểm tra ở mốc tiếp theo hoặc xuất kết quả khi kết thúc.


## PHẦN 3: TRIỂN KHAI & THỰC NGHIỆM (07:35 – 10:35)

### Slide 15 — Kiến trúc hệ thống USE-JaCaMo (`07:35 – 08:10 · 35 giây`)
*[Chỉ 2 khối tiến trình ở cột giữa (trên: USE, dưới: JaCaMo) và khối Vết kiểm chứng ở góc phải dưới]*

Về cài đặt, em xây dựng plugin **USE-JaCaMo** theo kiến trúc **hai tiến trình tách biệt**: phần mềm **USE** nằm ở tiến trình phía trên để đánh giá, còn hệ đa tác tử **JaCaMo** chạy riêng ở tiến trình bên dưới. Hai bên trao đổi ảnh chụp và quyết định qua kênh liên lạc. Cách tách này tránh xung đột thư viện, đồng thời lưu toàn bộ ảnh chụp và kết quả thành **vết kiểm chứng** để đánh giá lại mà không cần chạy lại JaCaMo.

### Slide 16 — Câu hỏi nghiên cứu & Bốn kịch bản thực nghiệm (`08:10 – 08:45 · 35 giây`)
*[Chỉ nhanh 3 thẻ RQ1–RQ3 ở trên rồi lướt 4 dòng bảng TN01–TN04]*

Để đánh giá phương pháp và công cụ vừa xây dựng, em đặt ra ba câu hỏi nghiên cứu thực nghiệm tương ứng với bốn kịch bản trên hai phiên đấu giá a1, a2 chạy xen kẽ: RQ1 kiểm tra việc theo dõi tách biệt từng phiên qua kịch bản chạy chuẩn TN01; RQ2 kiểm tra khả năng phát hiện kịp thời vi phạm và phân biệt với thiếu dữ liệu qua TN03 tăng giá từ 10 lên 20 và TN04 ẩn giá tốt nhất; còn RQ3 kiểm tra tính tái hiện qua TN02 đánh giá lại 58 bản ghi đã lưu.

### Slide 17 — TN01 · Hai phiên đấu giá tại mốc 41 (`08:45 – 09:20 · 35 giây`)
*[Chỉ thẳng vào dòng cuối ObserveBid của bảng trái (PENDING) và bảng phải (FULFILLED)]*

Kết quả **TN01** trả lời câu hỏi thứ nhất. Tại cùng mốc 41, sự tách biệt thể hiện rất rõ: phiên **a1** bên trái chưa có giá mới nên nhiệm vụ ghi nhận giá cải thiện vẫn ở trạng thái **PENDING** — đang chờ; trong khi **a2** bên phải đã có giá thấp hơn nên chuyển sang **FULFILLED**. Dù a1 đang chờ, USE vẫn trả **APPROVE** để chạy tiếp, và đến mốc 58 cả hai phiên đều hoàn thành độc lập.

### Slide 18 — TN02 · Đánh giá lại vết đã lưu (`09:20 – 09:50 · 30 giây`)
*[Chỉ vào 2 hộp kết quả "Khớp ở 58/58 mốc"]*

Sang **TN02** để trả lời câu hỏi thứ ba về tính tái hiện. Em cho USE đánh giá lại ngoại tuyến toàn bộ 58 bản ghi của TN01 trên cùng đặc tả và ánh xạ. Ở cả **58 trên 58 mốc**, mọi quyết định của USE cùng danh sách mục tiêu, nhiệm vụ đã đạt đều trùng khớp hoàn toàn với lần chạy đầu — trong phạm vi vết đã lưu của TN01.

### Slide 19 — TN03 và TN04 · Hai lý do tạm dừng (`09:50 – 10:35 · 45 giây`)
*[Chỉ đối chiếu nửa trái (HOLD_FAILURE) và nửa phải (HOLD_UNVERIFIED)]*

Cặp kịch bản cuối trả lời câu hỏi thứ hai: **phân biệt lỗi thật với thiếu dữ liệu**. Ở **TN03** bên trái, khi giá bị ghi đè từ 10 lên 20, dù 20 vẫn là số dương hợp lệ, công cụ vẫn dựa vào lịch sử để phát hiện vi phạm mục tiêu giá không tăng và dừng ngay tại mốc 22 với **HOLD_FAILURE**. Ngược lại, ở **TN04** bên phải, khi ẩn giá tốt nhất, công cụ dừng kịp thời với **HOLD_UNVERIFIED** kèm lý do thiếu thuộc tính. Hai tình huống được tách bạch hoàn toàn.


## PHẦN 4: KẾT LUẬN & ĐÓNG GÓP (10:35 – 12:00)

### Slide 20 — Đóng góp của khóa luận (`10:35 – 11:00 · 25 giây`)
*[Nhấn gọn 2 thẻ 01 và 02]*

Tóm lại, khóa luận có hai đóng góp chính. Thứ nhất là đề xuất phương pháp **JCM2USE**, kết nối trực tiếp kiểm tra trạng thái dữ liệu–tổ chức với theo dõi tiến độ mục tiêu lúc JaCaMo đang chạy. Thứ hai là xây dựng phần mở rộng cho USE và kiểm chứng tính khả thi qua bốn kịch bản đấu giá.

### Slide 21 — Giới hạn và hướng phát triển (`11:00 – 11:45 · 45 giây`)
*[Nói điềm tĩnh, cầu thị; chỉ theo 3 hàng của bảng]*

Khóa luận vẫn còn ba giới hạn rõ rệt. Thứ nhất, ánh xạ XML còn khai báo thủ công — hướng tới sẽ xây dựng các mẫu ánh xạ tái sử dụng. Thứ hai, thời điểm chụp phụ thuộc nhóm kế hoạch và lúc chuyển giao nên chụp cuối nhóm có thể bỏ lỡ giá trung gian như 10 trước 20 — hướng cải tiến là cho phép đặt mốc theo sự kiện nghiệp vụ như mỗi lần trả giá. Cuối cùng, hệ thống mới thử trên một máy nên bước tiếp theo sẽ mở rộng đa máy và đo độ trễ kiểm chứng.

### Slide 22 — Cảm ơn & Q&A (`11:45 – 12:00 · 15 giây`)
*[Cúi chào nhẹ, giữ nụ cười]*

Trên đây là toàn bộ phần trình bày của em. Em xin chân thành cảm ơn quý thầy cô trong hội đồng đã lắng nghe và rất mong nhận được góp ý cùng câu hỏi của quý thầy cô ạ.

---

## PHỤ LỤC HỎI ĐÁP (Q&A) — KHÔNG TÍNH VÀO 12 PHÚT

### A. Gợi ý trình bày nhanh 7 slide Backup (B1–B7)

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

#### [B6–B7] Giả mã đầy đủ
Thuật toán 1 ở trang 40 và Thuật toán 2 ở trang 41. Đọc cột trái trước rồi đến cột phải.

### B. Gợi ý trả lời 4 câu hỏi trọng tâm Hội đồng thường hỏi

**Câu 1: Ranh giới giữa phần kế thừa (USE, CSL, iStar mở rộng) và phần đóng góp của em là gì?**
Em kế thừa nền tảng USE, ngôn ngữ CSL và mô hình iStar mở rộng có ngữ nghĩa thời gian (từ nghiên cứu của nhóm SME Lab). Đóng góp của khóa luận là kết nối trực tiếp tiến trình chạy JaCaMo với USE: Thuật toán 1 chọn ranh giới điểm kiểm tra ổn định, Thuật toán 2 chiếu ảnh chụp có bảo toàn định danh và cặp trạng thái trước–sau, thích ứng trạng thái PENDING cùng cơ chế tách phiên theo `@csl-context`, cơ chế phản hồi 3 mức (`APPROVE`, `HOLD_FAILURE`, `HOLD_UNVERIFIED`), và cài đặt hoàn chỉnh plugin `USE-JaCaMo` kèm chế độ Replay.

**Câu 2: Tại sao mới thử nghiệm trên bài toán Auction và chưa đo độ trễ kiểm chứng?**
Bài toán Auction tuy gọn trên không gian cục bộ nhưng hội tụ đủ các thách thức cốt lõi của đề tài: nhiều phiên chạy xen kẽ (`a1`, `a2`), ràng buộc nối dữ liệu với vai trò tổ chức, mục tiêu duy trì dùng `@pre` và nhiệm vụ kéo dài nhiều mốc. Do ưu tiên kiểm chứng tính đúng đắn cơ chế trước, việc mở rộng sang hệ phân tán nhiều nút và đo đạc chi phí độ trễ được xác định là hướng phát triển tiếp theo (Slide 22).

**Câu 3: Nếu chụp cuối nhóm kế hoạch có thể bỏ sót giá trung gian 10 → 20 thì độ tin cậy đến đâu? (Mở B3)**
Theo lý thuyết kiểm chứng lúc chạy (Mục 1.5.3), kiểm chứng dựa trên ảnh chụp chỉ khẳng định trong phạm vi độ phân giải các mốc đã quan sát. Đối chứng ở Backup B3 cho thấy rõ: mốc `AGENT_HANDOFF` giữ đủ cặp 10 và 20 và chặn kịp bước kế tiếp; hướng cải tiến tự nhiên là cho phép đặt mốc theo sự kiện nghiệp vụ cụ thể như mỗi lần trả giá.

**Câu 4: Chứng minh ở TN03 các bất biến OCL vẫn PASS nhưng lỗi nằm ở lịch sử? (Mở B5)**
Trên Backup B5 (cột giữa): hai ảnh nguồn ghi nhận giá lần lượt là 10 rồi 20; tại mốc 22, bảng OCL xác nhận 17/17 lượt đánh giá bất biến đều PASS (vì 20 vẫn không âm), nhưng bảng `iStarSCN` đánh dấu mục tiêu `BidNeverIncreases` là `VIOLATED` và trả `HOLD_FAILURE`.
