# Phân tích và thiết kế: mẫu in Sapo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| 1\. Xem các mẫu in | Chọn 1 ở menu chính (str) | Danh sách các mẫu đánh số từ 1, ví dụ 1. Khách: {ten_khach} - Đơn \[ma_don\] | Nếu danh sách rỗng (khi gọi hàm/trường hợp đặc biệt): không lỗi, in trống danh sách; nếu nhập sai menu chính: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. |
| 2\. Thêm mẫu in | Chọn 2 ở menu chính, sau đó nhập chuỗi mẫu in (str) | Đã thêm mẫu <n>. (thêm mẫu đã clean vào danh sách) | Mẫu trống/chỉ có khoảng trắng/> 200 ký tự: Lỗi: Mẫu in phải có từ 1 đến 200 ký tự; mẫu sai ngoặc/nháy kép: Lỗi: <thông báo lỗi đầu tiên kèm vị trí> |
| 3\. Kiểm tra một mẫu | Chọn 3 ở menu chính, chọn cách 1 hoặc 2, sau đó nhập chuỗi mẫu (str) | Cách 1: Hợp lệ; Cách 2: Hợp lệ | Sai cách chọn (!= "1" và != "2"): Lựa chọn không hợp lệ.; nhập mẫu sai độ dài: Lỗi: Mẫu in phải có từ 1 đến 200 ký tự; sai cú pháp ngoặc/nháy kép ở cách 1: Không hợp lệ, ở cách 2: <thông báo lỗi đầu tiên kèm vị trí> |
| 4\. Thoát | Chọn 4 ở menu chính (str) | Đã lưu các mẫu in. Tạm biệt! và kết thúc vòng lặp | Nhập sai lựa chọn menu chính (ví dụ 'x', '', '5'): Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. và tiếp tục vòng lặp |

### Chi tiết các bẫy (Edge Cases) trên check_template và luồng nhập

* Bẫy 1 — Đúng số lượng, sai thứ tự ((\[)\]): Đẩy '(' (vị trí 1), '\[' (vị trí 2). Gặp ')' ở vị trí 3, đỉnh ngăn xếp là '\[' (không khớp '('), báo: Vị trí 3: dấu ')' không khớp với '\[' ở vị trí 2.
* Bẫy 2 — Ngoặc trong nháy kép ("{" "}" và Lời cảm ơn "hẹn gặp lại): Khi gặp " mở ở vị trí q_quote, bật trạng thái đang trong nháy kép và lưu vị trí q_quote; bỏ qua mọi ký tự ngoặc bên trong cho đến khi gặp " đóng thì tắt trạng thái. Nếu hết chuỗi mà vẫn đang trong nháy kép, báo: Vị trí <q_quote>: dấu nháy kép chưa được đóng.
* Bẫy 3 — Lỗi đầu tiên (a)(): Quét từ trái sang phải (vị trí từ 1). Vị trí 1 là 'a', vị trí 2 là ')' khi ngăn xếp rỗng -> trả ngay Vị trí 2: dấu ')' không có dấu mở, không duyệt tiếp tới '(' ở vị trí 3.
* Bẫy 4 — Còn nhiều ngoặc mở ({\[(, Tổng: {tong_tien): Đẩy lần lượt '{' (1), '\[' (2), '(' (3). Hết chuỗi, ngăn xếp còn phần tử; đỉnh ngăn xếp chính là ngoặc mở gần cuối nhất -> báo Vị trí 3: dấu '(' chưa được đóng (với Tổng: {tong_tien báo Vị trí 7: dấu '{' chưa được đóng).
* Bẫy 5 — Nhập sai: clean(text) loại bỏ khoảng trắng hai đầu và kiểm tra 1 <= len(text) <= 200, nếu vi phạm ném ValueError("Mẫu in phải có từ 1 đến 200 ký tự"). Menu chính và menu phụ kiểm tra chuỗi lựa chọn hợp lệ và in đúng thông báo lỗi tương ứng mà không làm crash chương trình.

## 2. Luồng chương trình

1. Khởi tạo (main): Tạo danh sách templates = make_templates() và lặp vô hạn hiển thị show_menu().
2. Đọc lựa chọn menu chính (choice = input("Chọn chức năng (1-4): ").strip()):
   * Nếu choice == "1": Duyệt idx, tpl từ 1 bằng enumerate(templates, 1) và in f"{idx}. {tpl}".
   * Nếu choice == "2": Đọc raw = input("Nhập mẫu in: "). Gọi add_template(templates, raw) (bên trong gọi clean(text) rồi check_template(cleaned)). Nếu thành công in f"Đã thêm mẫu {len(templates)}."; nếu bắt ValueError as err in f"Lỗi: {err}".
   * Nếu choice == "3":
     * In "1. Chỉ báo đúng/sai  2. Chi tiết lỗi" và đọc mode = input("Chọn cách kiểm tra: ").strip().
     * Nếu mode not in ("1", "2"): in "Lựa chọn không hợp lệ." và quay lại menu chính.
     * Đọc raw = input("Nhập mẫu in: "). Thử cleaned = clean(raw) (nếu lỗi ValueError in f"Lỗi: {err}" và quay lại menu chính).
     * Gọi err_msg = check_template(cleaned):
       * Nếu mode == "1": in "Hợp lệ" nếu err_msg is None else "Không hợp lệ".
       * Nếu mode == "2": in "Hợp lệ" nếu err_msg is None else err_msg.
   * Nếu choice == "4": In "Đã lưu các mẫu in. Tạm biệt!" và break.
   * Trường hợp khác: In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.".

## 3. Chạy tay check_template

Quy ước lưu trên LinkedStack (đỉnh ở head): mỗi phần tử là cặp (ky_tu_mo, vi_tri). Bảng dưới biểu diễn ngăn xếp từ đáy đến đỉnh sau mỗi ký tự ngoặc:

| Mẫu | Ký tự (vị trí) | Ngăn xếp (đáy -> đỉnh) | Kết luận |
| --- | --- | --- | --- |
| Giảm (10%\] | '(' (vị trí 6) | \[('(', 6)\] | Đang mở ngoặc tròn tại vị trí 6 |
| Giảm (10%\] | '\]' (vị trí 10) | \[('(', 6)\] | Đỉnh là '(' != '\[' -> báo lỗi ngay |
| (\[)\] | '(' (vị trí 1) | \[('(', 1)\] | Đẩy '(' (vị trí 1) |
| (\[)\] | '\[' (vị trí 2) | \[('(', 1), ('\[', 2)\] | Đẩy '\[' (vị trí 2) |
| (\[)\] | ')' (vị trí 3) | \[('(', 1), ('\[', 2)\] | Đỉnh là '\[' != ')' -> báo lỗi ngay |

Kết quả chạy tay:

* Giảm (10%\]: Vị trí 10: dấu '\]' không khớp với '(' ở vị trí 6
* (\[)\]: Vị trí 3: dấu ')' không khớp với '\[' ở vị trí 2

## 4. Big-O, bộ nhớ

* Vì sao chỉ đếm số ngoặc là không đủ: Đếm tổng số ngoặc mở và ngoặc đóng chỉ kiểm tra điều kiện cần về số lượng (count('(') == count(')'), tương tự với \[\], {}), nhưng bỏ qua thứ tự xuất hiện và sự lồng nhau đúng cặp. Ví dụ (\[)\] có 1 ( khớp 1 ) và 1 \[ khớp 1 \], hoặc )( có 1 ( và 1 ), nhưng thứ tự sai khiến cấu trúc ngoặc bị chéo nhau.
* Độ phức tạp thời gian (Big-O) theo độ dài mẫu $n$:
  * LinkedStack.push, pop, peek, is_empty, size: $O(1)$ cho mỗi thao tác (thao tác trực tiếp trên self.head và biến đếm self.\_size, không duyệt danh sách).
  * check_template(text): Quét qua tối đa $n$ ký tự từ trái sang phải, mỗi ký tự thực hiện số thao tác $O(1)$. Thời gian xấu nhất là $O(n)$ (và cũng là $O(1)$ theo giới hạn độ dài tối đa 200 ký tự của clean).
* Bộ nhớ ngăn xếp nhiều nhất khi nào:
  * Ngăn xếp đạt kích thước lớn nhất khi chuỗi mẫu có nhiều dấu ngoặc mở liên tiếp (hoặc lồng nhau chưa kịp đóng) nhất, với độ sâu tối đa là $O(n)$ phần tử (mỗi nút lưu ký tự và vị trí). Trường hợp xấu nhất xảy ra khi toàn bộ $n$ ký tự đều là dấu ngoặc mở (ví dụ ((((...), ngăn xếp chứa đủ $n$ phần tử trước khi kết thúc chuỗi.
