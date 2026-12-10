# Đặc tả chi tiết Slide Bảo vệ Khóa luận (JCM2USE)

* **Đề tài:** Nghiên cứu mở rộng công cụ USE hỗ trợ đặc tả và kiểm chứng hệ thống đa tác tử (JCM2USE)
* **Sinh viên:** Nguyễn Trung Nghĩa — **GVHD:** PGS. TS. Đặng Đức Hạnh (UET-VNU, 2026)
* **Thời lượng:** 12 phút — **Số lượng:** 19 slide chính (+ 3 slide dự phòng Q&A)
* **Cấu trúc chuẩn:** Bối cảnh → Thách thức → Hạn chế → Đóng góp / Câu hỏi nghiên cứu (`i, ii, iii`) → Giải pháp (1. Tổng quan, 2. Chi tiết, 3. Kết quả) → Kết luận

---

## 1. QUY CHUẨN THIẾT KẾ & BỐ CỤC

* **Tỉ lệ khung hình:** 16:9.
* **Mật độ chữ:** Tối đa 30–40 từ/slide; dùng cụm từ khóa, mũi tên, bảng so sánh thay cho đoạn văn dài.
* **Bảng màu chuẩn UET-VNU:**
  * Màu chủ đạo: Xanh dương đậm `#003366` (tiêu đề, khung nhấn).
  * Màu phụ: Xanh dương sáng `#0066CC` (nhấn ý, mũi tên).
  * Màu ngữ nghĩa kiểm chứng: Xanh lá `#1B7F3B` (`APPROVE` / `FULFILLED`), Đỏ `#C62828` (`HOLD_FAILURE` / `VIOLATED`), Vàng cam `#D97706` (`HOLD_UNVERIFIED` / `PENDING`).
  * Nền: Trắng `#FFFFFF` hoặc xám rất nhạt `#F8FAFC`.
* **Xử lý ảnh chụp màn hình USE (Hình 3.5, 3.7, 3.10, 3.11):** Giữ tỉ lệ sắc nét, không bóp méo; thêm khung viền đỏ/xanh làm nổi bật dòng dữ liệu trọng tâm (`ObserveBid`, `BidNeverIncreases`, `HOLD_FAILURE`, `HOLD_UNVERIFIED`).

---

## 2. BẢNG ÁNH XẠ HÌNH ẢNH TỪ `thesis-fixx.tex` SANG SLIDE

| Slide | Hình trong luận văn | Từ khóa tìm trong `\caption{...}` | Mục đích sử dụng trên slide |
| :--- | :--- | :--- | :--- |
| **Slide 1** | Logo UET | Logo ĐH Công nghệ (trang bìa) | Trang bìa |
| **Slide 3** | Hình 1.10 *(tùy chọn)* | `Siêu mô hình JaCaMo` | Minh họa 3 chiều Jason – CArtAgO – Moise (hoặc vẽ sơ đồ 3 vòng tròn tối giản) |
| **Slide 7** | **Hình 2.1** | `Tổng quan phương pháp JCM2USE` | Sơ đồ chính chiếm 70–75% slide |
| **Slide 9** | **Hình 2.3** | `Mô hình CSL của Auction` | Minh họa mô hình CSL (cắt/lấy phần sơ đồ bên phải) |
| **Slide 10** | **Hình 2.6** | `Mô hình iStar đầy đủ của Auction` | Minh họa mô hình mục tiêu iStar mở rộng |
| **Slide 11** | **Hình 2.10 & 2.11** | `Vai trò trong nhóm agrp` & `Tác tử, vai trò và nhóm trong OAL State` | Minh họa trực quan phép chiếu Moise → CSL (`bob` giữ vai trò `auctioneer`) |
| **Slide 13** | **Hình 3.1** | `Tổng quan kiến trúc hệ thống kiểm chứng USE-JaCaMo` | Sơ đồ kiến trúc 2 tiến trình USE ↔ JaCaMo |
| **Slide 15** | **Hình 3.5 & 3.7** | `Hai đối tượng Auction trong OAL State` & `Đối chiếu tiến độ ghi nhận lượt trả giá` | Chứng minh bảo toàn trạng thái & cô lập ngữ cảnh `a1` / `a2` tại mốc 41 |
| **Slide 16** | **Hình 3.9, 3.10 & 3.11** | `Giá tốt nhất trước và sau`, `Vi phạm mục tiêu duy trì giá`, `Tạm dừng với quyết định HOLD_UNVERIFIED` | Đối chiếu song song TN03 (`HOLD_FAILURE`) và TN04 (`HOLD_UNVERIFIED`) |
| **Backup 1** | **Hình 3.2** | `Luồng tương tác giữa các thành phần` | Chi tiết luồng tương tác tuần tự trong 1 phiên kiểm chứng |
| **Backup 2** | **Hình 3.4** | `Giao diện theo dõi trực tiếp của USE` | Minh họa giao diện plugin USE-JaCaMo |

---

## 3. ĐẶC TẢ CHI TIẾT 19 SLIDE (CHUẨN 12 PHÚT)

### Nhóm 1: Mở đầu & Đặt vấn đề (Slide 1 – 6 | ~3 phút 00 giây)

#### Slide 1 — Trang bìa *(0:15)*
* **Bố cục:** Trang bìa chuẩn UET-VNU, logo ở góc trên, thanh màu xanh navy bên trái hoặc dưới đáy.
* **Nội dung:**
  * Tiêu đề: **NGHIÊN CỨU MỞ RỘNG CÔNG CỤ USE HỖ TRỢ ĐẶC TẢ VÀ KIỂM CHỨNG HỆ THỐNG ĐA TÁC TỬ**
  * Sinh viên: Nguyễn Trung Nghĩa
  * Giảng viên hướng dẫn: PGS. TS. Đặng Đức Hạnh
  * Khoa Công nghệ Thông tin – Trường Đại học Công nghệ, ĐHQGHN | 2026

#### Slide 2 — Nội dung trình bày *(0:15)*
* **Bố cục:** 4 khối ngang đánh số 01 → 04.
* **Nội dung:**
  1. **Đặt vấn đề & Câu hỏi nghiên cứu**
  2. **Phương pháp JCM2USE**
  3. **Triển khai & Kết quả thực nghiệm**
  4. **Đóng góp & Hướng phát triển**

#### Slide 3 — Bối cảnh: Hệ thống đa tác tử (MAS) & Tính cấp thiết *(0:40)*
* **Bố cục:** 2 cột (Trái: 3 ý ngắn; Phải: Sơ đồ 3 chiều JaCaMo).
* **Nội dung:**
  * **MAS là gì:** Tập hợp các tác tử tự chủ, tương tác và phối hợp đạt mục tiêu chung.
  * **Nền tảng JaCaMo:** Tích hợp 3 chiều — **Jason** (Tác tử), **CArtAgO** (Môi trường/Hiện vật), **Moise** (Tổ chức/Vai trò).
  * **Tầm quan trọng:** Phát triển mạnh cùng AI/LLM (robot tự hành, lưới điện vi mô) → đòi hỏi kiểm soát tính đúng đắn khi vận hành.

#### Slide 4 — Thách thức khi kiểm chứng MAS *(0:40)*
* **Bố cục:** 3 thẻ (cards) ngang có icon minh họa.
* **Nội dung:**
  1. **Hành vi động & đan xen:** Tác tử tự quyết định, nhiều tiến trình chạy song song trong môi trường biến đổi liên tục.
  2. **Kiểm chứng đa chiều:** Cần đồng thời kiểm tra *trạng thái dữ liệu*, *cấu trúc tổ chức* và *tiến độ mục tiêu* theo lịch sử.
  3. **Bất định khi quan sát:** Dữ liệu lúc chạy có thể bị thiếu hụt → khó phân định chắc chắn đúng/sai.

#### Slide 5 — Hạn chế của các nghiên cứu hiện có *(0:45)*
* **Bố cục:** Bảng so sánh ma trận (chiếm 80% slide) + 1 câu chốt bên dưới.
* **Nội dung bảng:**

| Hướng tiếp cận | Kiểm chứng lúc chạy | Dữ liệu & Tổ chức | Tiến độ mục tiêu (lịch sử) | Phân biệt thiếu dữ liệu |
| :--- | :---: | :---: | :---: | :---: |
| **Model Checking** (MCMAS) | ✗ *(Bùng nổ trạng thái)* | △ | △ | ✗ |
| **RV4JaCa** (JaCaMo) | ✓ *(Giao thức)* | ✗ | ✗ | △ |
| **USE / OCL** | ✗ *(Tĩnh)* | △ *(Thiếu vai trò)* | ✗ | ✗ |
| **iStar / piStar** | ✗ *(Tĩnh)* | △ | ✗ *(Chưa gắn dữ liệu)* | ✗ |
| **JCM2USE (Đề xuất)** | **✓** | **✓ (CSL)** | **✓ (iStar mở rộng)** | **✓ (3 quyết định)** |

* **Câu chốt:** *Chưa có giải pháp thống nhất kết nối kiểm tra hợp lệ trạng thái với theo dõi tiến độ mục tiêu ngay khi hệ thống đang chạy.*

#### Slide 6 — Câu hỏi nghiên cứu & Đóng góp cốt lõi *(0:45)*
* **Bố cục:** Danh sách 3 câu hỏi (`i`, `ii`, `iii`) + hộp tóm tắt đóng góp ở đáy.
* **Nội dung:**
  * **i) RQ1 — Bảo toàn & Cô lập:** Làm thế nào bảo toàn trạng thái, vai trò tổ chức và theo dõi độc lập mục tiêu khi nhiều tiến trình chạy xen kẽ?
  * **ii) RQ2 — Phát hiện & Phân biệt:** Làm thế nào phát hiện kịp thời vi phạm lịch sử và phân biệt lỗi vi phạm với thiếu dữ liệu quan sát?
  * **iii) RQ3 — Tính tái hiện:** Làm thế nào bảo đảm kết quả kiểm chứng nhất quán và tái hiện 100% khi đánh giá lại vết đã lưu?
* **Hộp đáy:** **Giải pháp:** Đề xuất phương pháp **JCM2USE** + Plugin **USE-JaCaMo** + Đánh giá trên bài toán **Auction**.

---

### Nhóm 2: Giải pháp — Tổng quan & Chi tiết (Slide 7 – 13 | ~5 phút 10 giây)

#### Slide 7 — Tổng quan phương pháp JCM2USE *(0:55)*
* **Bố cục:** **Hình 2.1** chiếm 75% phía trên/trái + 3 dòng tóm tắt ngắn.
* **Nội dung:**
  * **Đầu vào:** Đặc tả (`CSL`, `iStar`, `XML`) + Ứng dụng JaCaMo + Kịch bản `.jcm`.
  * **4 bước cốt lõi:** (1) Nạp & Biên dịch → (2) Thực thi & Chọn mốc → (3) Chiếu CSL & Đồng bộ iStar → (4) Đánh giá đồng thời.
  * **Đầu ra:** Phản hồi `APPROVE` (chạy tiếp) hoặc `HOLD` (tạm dừng kèm phản ví dụ / lý do thiếu dữ liệu).

#### Slide 8 — Ca dẫn dắt: Bài toán Đấu giá ngược (Auction) *(0:30)*
* **Bố cục:** Sơ đồ khối tối giản bên trái + 3 quy tắc cần kiểm chứng bên phải.
* **Nội dung:**
  * **Thiết lập:** `bob` (*Auctioneer*) mở đồng thời 2 phiên **`a1`**, **`a2`** chạy xen kẽ; 4 tác tử (*Participant*) trả giá **thấp hơn**.
  * **3 quy tắc kiểm chứng tiêu biểu:**
    1. *Trạng thái:* Giá không âm (`ValidBid`); phiên mở có Auctioneer theo dõi.
    2. *Lịch sử duy trì:* Giá tốt nhất không bao giờ tăng (`BidNeverIncreases`).
    3. *Nhiệm vụ nối tiếp:* Phiên phải từng mở rồi mới đóng (`StopAuction`).

#### Slide 9 — Chi tiết (1/5): Ngôn ngữ tổng hợp trạng thái CSL *(0:40)*
* **Bố cục:** 2 cột (Trái: 3 ý chính; Phải: **Hình 2.3**).
* **Nội dung:**
  * Mở rộng UML thống nhất **dữ liệu nghiệp vụ** (`Entity`) và **cấu trúc tổ chức** (`OrgCtx`, `Role`).
  * Biên dịch trực tiếp thành lớp UML/OCL trong lõi USE.
  * **Trạng thái hợp lệ** = đúng siêu mô hình + thỏa mọi bất biến OCL.

#### Slide 10 — Chi tiết (2/5): Mô hình mục tiêu iStar mở rộng *(0:45)*
* **Bố cục:** 2 cột (Trái: 3 mở rộng + đoạn OCL 2 dòng; Phải: **Hình 2.6**).
* **Nội dung:**
  * **Điều kiện OCL ở nút lá:** Mục tiêu gắn `condition`; nhiệm vụ gắn `pre` & `post` đọc trạng thái CSL.
  * **4 ngữ nghĩa thời gian:** `Achieve` · `Maintain` · `Sustain` · `None`.
  * **Thích ứng lúc chạy:** Thêm trạng thái **`PENDING`** + tách phiên độc lập theo **`@csl-context`** (`self = a1` hoặc `a2`).
  * **Ví dụ OCL (`@pre`):** `self.best_bid <= self.best_bid@pre` (`BidNeverIncreases`).

#### Slide 11 — Chi tiết (3/5): Đồng bộ trạng thái (Thuật toán 1 & 2) *(0:50)*
* **Bố cục:** 2 cột trên (Thuật toán 1 | Thuật toán 2) + dải minh họa dưới ghép **Hình 2.10 → Hình 2.11**.
* **Nội dung:**
  * **Thuật toán 1 (Chọn mốc — JaCaMo):** Gom nhóm kế hoạch; dừng tại ranh giới ổn định (`PLAN_COMPLETED`, `AGENT_HANDOFF`, `GOAL_FAILED`) để thu ảnh chụp.
  * **Thuật toán 2 (Chiếu CSL — USE):** Ánh xạ XML; **bảo toàn định danh** bằng `(runId, sourceId, targetType)`; lưu cặp trạng thái **(trước / sau)**; dựng 4 loại liên kết (phạm vi, thành viên, vai trò, quan sát).

#### Slide 12 — Chi tiết (4/5): Đánh giá theo lịch sử & Phản hồi quyết định *(0:45)*
* **Bố cục:** 2 cột (Trái: Sơ đồ 2 cờ nhiệm vụ; Phải: 3 mức ưu tiên quyết định).
* **Nội dung:**
  * **Cơ chế 2 cờ cho nhiệm vụ kéo dài:**
    `UNKNOWN` $\xrightarrow{\text{pre = true}}$ **`PENDING`** $\xrightarrow{\text{post = true}}$ **`FULFILLED`**
    *(VD: `StopAuction` chỉ đạt khi đã thấy `running = true` rồi `running = false`)*.
  * **Thứ tự ưu tiên 3 quyết định:**
    1. **`HOLD_FAILURE`** (Đỏ): Sai OCL hoặc mục tiêu `VIOLATED` → Dừng + phản ví dụ.
    2. **`HOLD_UNVERIFIED`** (Vàng): Thiếu dữ liệu bắt buộc / lỗi ánh xạ → Dừng + nguyên nhân.
    3. **`APPROVE`** (Xanh): Hợp lệ (kể cả khi còn `PENDING`) → Tiếp tục.

#### Slide 13 — Chi tiết (5/5): Kiến trúc triển khai USE-JaCaMo *(0:40)*
* **Bố cục:** **Hình 3.1** ở trung tâm + 3 thẻ thông số bên dưới.
* **Nội dung:**
  * **Hai tiến trình tách biệt (IPC):** Tận dụng lõi `use-core`, cô lập thư viện JaCaMo.
  * **Gói thực nghiệm `.mrv`:** Đóng gói đặc tả + mã nguồn JaCaMo trên USE 7.5.0.
  * **Chế độ Replay:** Tách thu ảnh và đánh giá → chạy lại kiểm chứng trên vết đã lưu.

---

### Nhóm 3: Giải pháp — Kết quả thực nghiệm (Slide 14 – 17 | ~2 phút 40 giây)

#### Slide 14 — Thiết lập thực nghiệm & 4 kịch bản kiểm thử *(0:30)*
* **Bố cục:** Thanh cấu hình trên cùng + bảng 4 dòng.
* **Môi trường:** USE 7.5.0 · Plugin JaCaMo 1.0.1 · JDK 21 · Auction (2 phiên `a1`, `a2`; 5 tác tử).
* **Bảng 4 kịch bản:**
  * **TN01** → *RQ1 (TC1–TC4):* Chạy chuẩn 2 phiên `a1`, `a2` xen kẽ.
  * **TN02** → *RQ3 (TC6):* Replay vết 58 ảnh chụp từ TN01.
  * **TN03** → *RQ2 (TC3–TC5):* Tiêm lỗi giá tăng $10 \rightarrow 20$ (đối chứng giữ 10).
  * **TN04** → *RQ2 (TC4–TC5):* Bỏ công bố thuộc tính bắt buộc `best_bid`.

#### Slide 15 — Kết quả RQ1 (TN01): Bảo toàn trạng thái & Cô lập ngữ cảnh *(0:45)*
* **Bố cục:** Ghép **Hình 3.5** (trên/trái) và **Hình 3.7** (dưới/phải) + hộp kết quả.
* **Nội dung:**
  * **Mốc 41 (OAL State):** `a1` giữ giá khởi tạo; `a2` cập nhật giá `105.11`.
  * **Mốc 41 (iStarSCN):** `a1`: `ObserveBid = PENDING`; `a2`: `ObserveBid = FULFILLED` → cả hai đều **`APPROVE`**.
  * **Kết quả:** Mốc cuối **58** hoàn thành độc lập cả `a1`, `a2` (**58/58 `APPROVE`**) → **Đạt TC1, TC2, TC3**.

#### Slide 16 — Kết quả RQ2 (TN03 & TN04): Vi phạm lịch sử vs Thiếu dữ liệu *(0:50)*
* **Bố cục:** Chia đôi màn hình (Trái: TN03 với **Hình 3.9 & 3.10** | Phải: TN04 với **Hình 3.11**).
* **Nội dung:**
  * **Trái — TN03 (Lỗi logic lịch sử):**
    * Giá tăng $10 \rightarrow 20$; **17/17 bất biến OCL vẫn `PASS`**, nhưng `BidNeverIncreases` bị **`VIOLATED`** → **`HOLD_FAILURE`** tại mốc 22.
    * *Nhận xét:* Mốc `AGENT_HANDOFF` chặn kịp; mốc cuối nhóm bỏ sót giá trung gian 10.
  * **Phải — TN04 (Thiếu dữ liệu):**
    * Thiếu thuộc tính `best_bid` → trả **`HOLD_UNVERIFIED`** (`ATTRIBUTE_VALUE_MISSING`), tách bạch hoàn toàn với lỗi logic.
* **Chốt:** **Đạt TC3, TC4, TC5** tại mốc chuyển giao.

#### Slide 17 — Kết quả RQ3 (TN02) & Tổng hợp đánh giá *(0:35)*
* **Bố cục:** Hộp highlight lớn cho TN02 ở trên + bảng tổng hợp 4 dòng bên dưới.
* **Nội dung:**
  * **TN02 (Replay):** Chạy lại 58 ảnh chụp từ TN01 → **Khớp 100%** quyết định và trạng thái mục tiêu trên mọi mốc (**Đạt TC6**).
  * **Bảng tổng hợp:** TN01 (RQ1: Đạt) · TN02 (RQ3: Đạt) · TN03 (RQ2: Đạt tại mốc chuyển giao) · TN04 (RQ2: Đạt tại mốc chuyển giao).

---

### Nhóm 4: Kết luận & Đóng góp (Slide 18 – 19 | ~0 phút 55 giây)

#### Slide 18 — Đóng góp chính, Hạn chế & Hướng phát triển *(0:45)*
* **Bố cục:** 2 cột cân đối.
* **Cột trái — Đóng góp chính:**
  * **i) Phương pháp JCM2USE:** Thống nhất trạng thái (CSL) + mục tiêu thời gian (iStar mở rộng), bảo toàn định danh và cô lập lịch sử theo ngữ cảnh.
  * **ii) Công cụ USE-JaCaMo:** Plugin 2 tiến trình, phân biệt 3 quyết định phản hồi và hỗ trợ Replay.
  * **iii) Thực nghiệm kiểm chứng:** Đáp ứng trọn vẹn TC1–TC6, trả lời RQ1–RQ3 trên ca Auction.
* **Cột phải — Hạn chế → Hướng phát triển:**
  * Ánh xạ XML thủ công → *Bộ luật ánh xạ mẫu tái sử dụng.*
  * Mốc gom nhóm dễ lỡ giá trị trung gian → *Đặt checkpoint theo sự kiện nghiệp vụ.*
  * Thử nghiệm cục bộ → *Đánh giá hệ phân tán quy mô lớn & hiệu năng.*

#### Slide 19 — Cảm ơn & Thảo luận (Q&A) *(0:10)*
* **Nội dung:**
  * **Trân trọng cảm ơn Quý Thầy/Cô Hội đồng đã lắng nghe!**
  * Mã nguồn: `https://github.com/nguyentrungnghia1802/use`

---

## 4. 3 BACKUP SLIDES (DỰ PHÒNG HỎI ĐÁP)

* **Backup 1:** Chi tiết luồng tương tác tuần tự trong 1 phiên kiểm chứng (**Hình 3.2**).
* **Backup 2:** Giao diện trực tiếp của plugin USE-JaCaMo (**Hình 3.4**).
* **Backup 3:** So sánh độ kịp thời giữa 2 chính sách chọn mốc (`AGENT_HANDOFF` vs `PLAN_COMPLETED`) trong TN03 & TN04.