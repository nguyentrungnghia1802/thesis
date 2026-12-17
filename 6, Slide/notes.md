# Ghi chú Chi tiết Chỉnh sửa Slide & Kịch bản (`notes.md`)

* **Tệp slide cần cập nhật:** `thesis-slide.pptx` (22 slide chính + 5 Backup `B1–B5`, giữ nguyên tổng số 22 slide chính để đảm bảo nhịp 12 phút).
* **Tệp kịch bản cần cập nhật:** `script-thesis.md` (nội dung tương ứng với `Script Thesis.pdf`).
* **Mục tiêu chỉnh sửa:**
  1. Gỡ bỏ hoàn toàn các chi tiết của bài toán *Đấu giá ngược (Auction)* khỏi Phần 1 (Slide 3, 4, 6) để giữ đúng tính tổng quát cho bài toán kiểm chứng hệ đa tác tử (MAS).
  2. Chuẩn hóa cách gọi **JaCaMo** (*nền tảng lập trình hướng đa tác tử — MAOP, Boissier et al., 2013*) và sửa câu đặt vấn đề ở Slide 3 cho chính xác về mặt kỹ thuật (không phủ nhận khả năng điều phối lược đồ của Moise).
  3. Chuyển **Slide 6** thành cầu nối **Định hướng giải pháp & 3 Mục tiêu đóng góp (`i`, `ii`, `iii`)** dẫn tự nhiên sang Phương pháp JCM2USE (Slide 7).
  4. Chuyển **3 Câu hỏi nghiên cứu thực nghiệm (`RQ1–RQ3`)** về đúng vị trí đầu phần Thực nghiệm trên **Slide 16** (ngay trên bảng 4 kịch bản `TN01–TN04`).

---

## PHẦN A: THAY ĐỔI CHI TIẾT TRÊN SLIDE (`thesis-slide.pptx`)

### 1. Slide 2 — Nội dung trình bày
* **Sửa mục `01`:** Đổi `Đặt vấn đề & Câu hỏi nghiên cứu` → **`Đặt vấn đề & Mục tiêu`**.
* Giữ nguyên các mục `02`, `03`, `04`.

### 2. Slide 3 — Hệ đa tác tử và nền tảng JaCaMo
* **Thẻ 2 (`Ba chiều của JaCaMo`):** Bổ sung định nghĩa chuẩn và năm công bố:
  * *"Nền tảng lập trình hướng đa tác tử (MAOP, 2013), tích hợp Jason (tác tử), CArtAgO (môi trường) và Moise (tổ chức)."*
* **Thẻ 3 (`Vì sao cần kiểm chứng?`):** Thay toàn bộ nội dung cũ (*"Khi nhiều phiên cùng diễn ra, cần biết mỗi thay đổi thuộc phiên nào"*) bằng nội dung tổng quát và chặt chẽ:
  * *"Dù JaCaMo điều phối tốt ba chiều, khi vận hành thực tế vẫn thiếu cơ chế kiểm chứng hình thức thống nhất để đồng thời kiểm tra **tính hợp lệ trạng thái** và **bằng chứng tiến độ mục tiêu**."*
* Giữ nguyên sơ đồ 3 tầng `Moise – Jason – CArtAgO` bên phải.

### 3. Slide 4 — Thách thức khi kiểm chứng hệ đa tác tử lúc chạy
* **Giữ nguyên bố cục 3 cột (`01`, `02`, `03`) và 3 sơ đồ minh họa bên dưới**, nhưng **xóa toàn bộ chữ dính tới "phiên đấu giá / giá / giá tốt nhất"**, nâng lên mức tổng quát của MAS:
  * **Cột `01` — Hành vi động & xen kẽ:**
    * Nội dung: *"Nhiều tác tử và tiến trình chạy song song, cập nhật hiện vật (artifact) liên tục."*
    * Câu hỏi nhấn: **`Thay đổi mới thuộc về ngữ cảnh nào?`**
    * Sơ đồ mini: Đổi `Phiên A / Phiên B` thành **`Tiến trình A / Tiến trình B`** (hoặc giữ `Ngữ cảnh A / Ngữ cảnh B`) chạy xen kẽ trên trục thời gian $t$.
  * **Cột `02` — Kiểm chứng đa chiều theo lịch sử:**
    * Nội dung: *"Tính đúng đắn phụ thuộc đồng thời vào dữ liệu hiện vật, vai trò tổ chức và mục tiêu qua nhiều mốc."*
    * Câu hỏi nhấn: **`Dữ liệu, vai trò và tiến độ mục tiêu có nhất quán?`**
    * Sơ đồ mini: Giữ nguyên 3 hộp `Dữ liệu (hiện vật)`, `Tổ chức (nhóm, vai trò)`, `Mục tiêu (tiến độ theo lịch sử)` trong khung `Cùng một lần chạy`.
  * **Cột `03` — Bất định & thiếu dữ liệu quan sát:**
    * Nội dung: *"Dữ liệu thu thập lúc chạy có thể bị thiếu thuộc tính bắt buộc."*
    * Câu hỏi nhấn: **`Thiếu dữ liệu có đủ để kết luận vi phạm không?`**
    * Sơ đồ mini: Đổi hộp `Bản ghi tại mốc t` từ `trạng thái: mở / giá tốt nhất: ?` thành **`trạng thái: hợp lệ / thuộc tính X: ?`** → **`Lỗi logic (✗) ≠ Thiếu dữ liệu (?)`**.

### 4. Slide 5 — Nghiên cứu liên quan và vấn đề đặt ra
* **Giữ nguyên** bảng 4 hướng nghiên cứu (`MCMAS`, `RV4JaCa`, `USE/OCL`, `iStar/piStar`) và khung chốt đáy slide.

### 5. Slide 6 — ĐỔI TỪ "Ba câu hỏi nghiên cứu" SANG "Định hướng giải pháp & Mục tiêu"
* **Tiêu đề slide:** Đổi thành **`Định hướng giải pháp JCM2USE & Mục tiêu`**.
* **Câu dẫn ngắn trên cùng:** *"Kết hợp thế mạnh kiểm tra ràng buộc của USE/OCL và mô hình mục tiêu của iStar ngay khi JaCaMo thực thi:"*
* **3 thẻ ngang (giữ kiểu đánh số `i)`, `ii)`, `iii)`):**
  * **`i)` Đặc tả thống nhất:** Kết hợp ngôn ngữ **CSL** (dữ liệu + tổ chức) với **iStar mở rộng** (điều kiện OCL & ngữ nghĩa thời gian).
  * **`ii)` Đồng bộ & Đánh giá lúc chạy:** Bảo toàn định danh khi chạy xen kẽ; phân biệt 3 mức (**hợp lệ / vi phạm / thiếu dữ liệu**).
  * **`iii)` Triển khai & Kiểm chứng:** Xây dựng plugin **USE-JaCaMo** (hỗ trợ lưu vết & Replay) và đánh giá qua bài toán thực nghiệm.

### 6. Slide 16 — Bốn kịch bản đấu giá ngược (Tích hợp `RQ1–RQ3`)
* **Đổi tiêu đề:** Thành **`Câu hỏi nghiên cứu & Bốn kịch bản thực nghiệm`**.
* **Thêm dải 3 thẻ nhỏ (pills) ngay phía trên bảng `TN01–TN04`** (giữ font gọn để không tràn bảng):
  * **`RQ1 (TN01):`** Giữ đúng định danh, vai trò & tách biệt lịch sử từng phiên?
  * **`RQ2 (TN03, TN04):`** Phát hiện kịp thời vi phạm & phân biệt với thiếu dữ liệu?
  * **`RQ3 (TN02):`** Đánh giá lại (Replay) có khớp hoàn toàn kết quả gốc?
* **Giữ nguyên bảng 4 kịch bản `TN01–TN04`** bên dưới (có thể lược bớt dòng phụ *"Năm tác tử tham gia..."* lên gọn 1 dòng hoặc đưa vào lời nói để slide thoáng).

### 7. Các slide giữ nguyên
* **Slide 1, Slide 7–15, Slide 17–22, Backup `B1–B5`:** Giữ nguyên 100% nội dung và bố cục.

---

## PHẦN B: THAY ĐỔI CHI TIẾT TRONG KỊCH BẢN (`script-thesis.md`)

Chỉ cập nhật lời thoại của **Slide 2, 3, 4, 5, 6, 7 và Slide 16** trong `script-thesis.md` (giữ nguyên toàn bộ các slide còn lại và phần Phụ lục Q&A; tổng thời lượng vẫn giữ chuẩn **12 phút 00 giây**):

### Slide 2 – Nội dung trình bày (00:20 – 00:40 | 20 giây)
`[Lướt nhanh qua 4 mục]`
Bài trình bày của em gồm bốn phần: trước hết là đặt vấn đề và mục tiêu của đề tài; tiếp theo là phương pháp JCM2USE; thứ ba là triển khai công cụ cùng kết quả thực nghiệm; và cuối cùng là đóng góp cùng hướng phát triển.

### Slide 3 – Hệ đa tác tử và nền tảng JaCaMo (00:40 – 01:15 | 35 giây)
`[Chỉ vào sơ đồ 3 tầng bên phải: giữa (Jason) → dưới (CArtAgO) → trên (Moise)]`
Thầy cô có thể hình dung hệ đa tác tử như một đội nhóm tự chủ: mỗi thành viên tự quyết định hành động nhưng phối hợp để đạt mục tiêu chung. Để xây dựng hệ thống như vậy, nền tảng lập trình hướng đa tác tử JaCaMo — ra mắt năm 2013 — tích hợp ba chiều: Jason cho từng tác tử, CArtAgO cho môi trường hiện vật dùng chung, và Moise cho cấu trúc tổ chức. Dù JaCaMo điều phối tốt cả ba chiều, khi hệ thống chạy thực tế vẫn thiếu một cơ chế kiểm chứng hình thức thống nhất để vừa kiểm tra tính hợp lệ trạng thái, vừa đối chiếu bằng chứng tiến độ mục tiêu.

### Slide 4 – Thách thức khi kiểm chứng hệ đa tác tử lúc chạy (01:15 – 01:50 | 35 giây)
`[Chỉ lần lượt 3 hình minh họa ở nửa dưới của 3 cột 01, 02, 03]`
Khi kiểm chứng hệ đa tác tử ngay lúc chạy, ta gặp ba thách thức lớn. Thứ nhất là hành vi động và xen kẽ: nhiều tác tử và tiến trình chạy song song, cập nhật hiện vật liên tục khiến ta dễ nhầm thay đổi mới thuộc về ngữ cảnh nào. Thứ hai là kiểm chứng đa chiều theo lịch sử: không chỉ nhìn dữ liệu hiện tại, mà phải ghép cùng vai trò tổ chức và đối chiếu tiến độ mục tiêu qua nhiều mốc thời gian. Thứ ba là sự bất định khi quan sát: dữ liệu thu về có thể bị thiếu thuộc tính bắt buộc, lúc đó là chưa đủ căn cứ chứ không thể vội kết luận vi phạm.

### Slide 5 – Nghiên cứu liên quan và vấn đề đặt ra (01:50 – 02:25 | 35 giây)
`[Lướt nhanh bảng 4 hàng, nhấn giọng ở khung chốt đáy slide]`
Để giải quyết ba thách thức đó, em đã khảo sát các hướng nghiên cứu hiện có và thấy mỗi hướng mới giải quyết tốt một mảnh ghép riêng lẻ. Kiểm chứng mô hình như MCMAS kiểm tra trước khi chạy nhưng dễ bùng nổ trạng thái; RV4JaCa giám sát được lúc JaCaMo chạy nhưng chủ yếu theo dõi luồng thông điệp; USE/OCL mạnh về kiểm tra bất biến dữ liệu còn iStar mạnh về mô tả mục tiêu, nhưng cả hai chưa gắn vào tiến trình đang chạy. Khoảng trống đặt ra là cần một giải pháp kết nối kiểm tra trạng thái với theo dõi mục tiêu ngay khi JaCaMo thực thi.

### Slide 6 – Định hướng giải pháp JCM2USE & Mục tiêu (02:25 – 03:00 | 35 giây)
`[Đếm nhịp 1 – 2 – 3 tương ứng 3 thẻ i), ii), iii)]`
Từ khoảng trống đó, em tận dụng thế mạnh của USE/OCL và iStar để đề xuất phương pháp JCM2USE với ba mục tiêu chính. Thứ nhất, đặc tả thống nhất dữ liệu và tổ chức bằng CSL, gắn với mô hình mục tiêu iStar mở rộng có ngữ nghĩa thời gian. Thứ hai, xây dựng cơ chế đồng bộ bảo toàn định danh khi chạy xen kẽ và đánh giá phân biệt rõ ba mức: hợp lệ, vi phạm và thiếu dữ liệu. Thứ ba, cài đặt thành công plugin USE-JaCaMo có hỗ trợ lưu vết, đánh giá lại và kiểm chứng qua thực nghiệm.

### Slide 7 – Tổng quan phương pháp JCM2USE (03:00 – 03:40 | 40 giây)
`[Đi con trỏ theo mũi tên Bước 1 → Bước 2 → Bước 3 → Bước 4 → APPROVE / HOLD]`
Cụ thể, phương pháp JCM2USE hoạt động như một trọng tài theo dõi từng bước chạy qua bốn giai đoạn. Bước 1, nạp bộ đặc tả luật và mục tiêu vào USE trước khi chạy. Bước 2, khi JaCaMo vận hành, công cụ tạm dừng ở các mốc ổn định để chụp trạng thái. Bước 3, chuyển ảnh chụp sang biểu diễn thống nhất trong USE, giữ cả trạng thái trước và sau. Bước 4, đánh giá đồng thời luật trạng thái và tiến độ mục tiêu: hợp lệ thì APPROVE chạy tiếp, còn vi phạm hoặc thiếu dữ liệu thì HOLD dừng ngay.

### Slide 16 – Câu hỏi nghiên cứu & Bốn kịch bản thực nghiệm (08:30 – 09:00 | 30 giây)
`[Chỉ nhanh 3 thẻ RQ1–RQ3 ở trên rồi lướt 4 dòng bảng TN01–TN04]`
Để đánh giá phương pháp và công cụ vừa xây dựng, em đặt ra ba câu hỏi nghiên cứu thực nghiệm tương ứng với bốn kịch bản trên hai phiên đấu giá a1, a2 chạy xen kẽ: RQ1 kiểm tra việc theo dõi tách biệt từng phiên qua kịch bản chạy chuẩn TN01; RQ2 kiểm tra khả năng phát hiện kịp thời vi phạm và phân biệt với thiếu dữ liệu qua TN03 tăng giá từ 10 lên 20 và TN04 ẩn giá tốt nhất; còn RQ3 kiểm tra tính tái hiện qua TN02 đánh giá lại 58 bản ghi đã lưu.