# Quan sát ảnh và tỷ lệ

## Thứ tự tham chiếu

P5.1 `concepts/B-gio-san-co.png`: ý đồ mỹ thuật, mắt hạnh nhân, oval trẻ em, mái thấp; ảnh cười có miệng mở. P5.2R front neutral/turnaround: neo chiều ngang và jaw taper. P5.2R profile: ràng buộc chiều sâu nhìn thấy. 45°: kiểm tra hold-out; back: tóc/tai/cổ, **không phải bản đồ sọ trần**. Đã xem trực tiếp P5.1, bốn turnaround P5.2R; dùng báo cáo consistency P5.2R để đối chiếu giới hạn. Không tái mở A/C.

## Đo trên ảnh khác với đo mesh

Ảnh gốc đều 1024×1536. CSV ghi x sang phải, y xuống, origin góc trái trên. Annotation crop cố định x300–700/y25–420 rồi phóng 2×; không kéo giãn riêng từng góc. Sai số đánh dấu là khoảng dung sai chủ quan, không phải khoảng tin cậy thống kê. L/R trong tên landmark là **bên ảnh**, không bên giải phẫu.

| Đại lượng | Giá trị | Ý nghĩa / giới hạn |
|---|---:|---|
| Front rộng contour má F02–F03 | 167px, dung sai ±14px | Mốc thấy được, vị trí cao nhất của má chưa chắc chính xác |
| Front rộng hàm F04–F05 | 123px, ±14px | Một tiết diện minh họa; không phải góc xương hàm |
| Front khoảng hai tâm mắt F09–F10 | 85px, ±8px | Tâm nhìn thấy, phụ thuộc hướng nhìn; không phải tâm nhãn cầu 3D |
| Hàm/má | 0,737; biên worst-case ~0,602–0,895 | Từ (123±14)/(167±14), dung sai rộng, không ép solver đến ba chữ số |
| Khoảng mắt/má | 0,509; biên ~0,425–0,608 | Chỉ proxy để phát hiện quá rộng/hẹp |
| Head width/H theo hồ sơ | 0,74H | **PROPOSED_NOT_MESH**, không đo lại được vì sọ che tóc |
| Head depth/H theo hồ sơ | 0,78H | **PROPOSED_NOT_MESH**, chẩm che tóc; không đặt mặc định thành ground truth |
| Toàn thân | mục tiêu 5H | Không đo chính xác từ silhouette có tóc/pose/giày |

Không so thẳng các pixel front/profile: scale, yaw, pitch và vị trí camera chưa biết. Không suy chiều sâu sọ từ chiều rộng tóc. Không lấy vùng sáng/tối trên má làm contour hình học.

## Kiểm tra nhất quán

| Vùng | Quan sát cụ thể | Mức sử dụng / xử lý |
|---|---|---|
| Mặt oval/cằm | Front cằm tròn, jaw thuôn. Profile có chiều nhô cằm và đoạn dưới cằm rõ hơn ảnh front | Dùng contour front và profile với dung sai; không có bằng chứng hai cằm xung đột tuyệt đối vì góc khác nhau |
| Trán | Front lộ một mảng da hẹp dưới mái; profile có contour trán thật | F06 và P02 **không cùng một điểm giải phẫu**; không triangulate chúng thành một vertex |
| Má/45° | Má gần 45° là bề mặt có bóng; má xa mới tạo contour | Q02 là SURFACE_NOT_CONTOUR; không coi là silhouette hoặc điểm tương ứng F02 |
| Mũi | Front thể hiện chiều ngang; profile thể hiện projection mũi; 45° thấy cả hai mắt | Mốc hình ảnh hỗ trợ pose/identity; chi tiết mũi chưa thuộc G1. Yaw chính xác không suy ra từ nhãn45° |
| Tai | Tương quan tai–mắt thay đổi khi quay; back thấy hai tai, profile thấy một tai | Không có calibrated correspondence để kết luận độ sâu tai đã khớp. Chỉ dùng mốc phụ trọng số thấp |
| Chẩm/đỉnh sọ | Tất cả các góc che bởi tóc; back mái tóc rộng, profile tóc phồng sau | **Thiếu dữ liệu**. P08/P09/F12/B07 là giả thuyết với ±30–35px, không đưa vào loss như quan sát thật |
| Hairline | Mái thấp và ngôi lệch nhất quán về ý đồ, nhưng tóc phía sau không nối được bằng ảnh độc lập | Không dựng tóc ở G1-V. Chỉ giữ envelope tham chiếu và khoảng trống sọ chưa xác định |
| Biểu cảm | P5.1 cười mở khác P5.2R neutral khép; má và cằm đổi theo biểu cảm | Không trộn landmark miệng/má P5.1 với neutral để ép một cấu trúc cứng |
| Scale/crop | Bố cục toàn thân tương tự nhưng không có metadata lens/pose; 45° nhìn thấy mắt xa khá nhiều | Bất định camera; không tự gọi orthographic chuẩn hoặc kết luận góc chính xác chỉ qua chữ trên ảnh |

**Không tìm được cơ sở để tuyên bố bộ ảnh mâu thuẫn đến mức không dựng được. Cũng không có cơ sở tuyên bố chúng là bộ multi-view nhất quán chính xác.** Các tỉ lệ ảnh chỉ dùng nội bộ một view; reconstruction phải công khai các lựa chọn 3D chưa xác định.
