# Thẩm định kỹ thuật và đề xuất dựng thử

## Kết luận

Có thể chuyển đường viền nhìn thấy thành ràng buộc xây dựng hình khối **có kiểm soát**, thay cho tiếp tục chỉnh Gaussian/proportional theo cảm giác như hai vòng G1-AI. Không thể khôi phục duy nhất head surface: ba ảnh AI không cùng camera đã biết, tóc che sọ, má bên trong không tạo silhouette. Nhiều hình 3D khác nhau vẫn có thể khớp front/profile và khác mạnh ở45°. Chưa có thí nghiệm solver/mesh trong G1-V, nên lợi ích hình ảnh là giả thuyết cần kiểm chứng, không phải kết quả đạt.

## Landmark sử dụng được

- Contour front: cằm, má trái/phải, hai mốc hàm. Dùng để phác polyline da nhìn thấy, không lấy contour tai làm contour sọ.
- Profile: contour trán thấy được, projection cằm, chuyển hàm–cổ; mũi/ear là mốc pose phụ. Đo được x/y trên ảnh, **không đo được tọa độ3D**, skull thickness hay độ sâu hốc mắt.
- 45°: contour má xa, jaw/cằm; kiểm tra thể tích má gần bằng quan sát, không giả một surface point có chiều sâu chính xác.
- Back: envelope tóc và vị trí tai. Chẩm/sọ dưới tóc chỉ là prior; không dùng như target đo được.

Đánh dấu điểm đơn lẻ chưa đủ: nếu cho phép prototype, phải trace thêm các đoạn contour da có confidence, loại tóc/tai/occlusion và lấy 30–60sample/đoạn. Không dùng toàn bộ mask nhân vật vì tóc sẽ ép sọ to sai. Các điểm ẩn không được nhận cùng trọng số với contour thật.

## Phương án 1 — Multi-view constrained cage fitting (đề xuất ưu tiên)

Giữ donor Head Generic làm cage thấp. Khác G1-AI: giải đồng thời vertex từ mục tiêu projection/đường viền có dung sai, không áp trường proportional chung.

1. Khóa identity front P5.2R. Đặt hệ tọa độ rõ ràng, normalize mặt theo proxy nhìn thấy; giữ H dưới tóc là biến/prior, không kết luận đã đo.
2. Fit scale/translation/roll từng ảnh bằng mốc phụ; cho yaw/pitch có khoảng thử hẹp. So sánh weak-perspective và perspective đơn giản, báo độ nhạy; không cho camera đổi vô hạn để che mesh sai. Chưa thể quyết định lens thật từ ảnh này.
3. Lập correspondence contour phù hợp view, cập nhật silhouette candidate theo visibility; không ép cùng vertex là contour ở mọi góc. Dùng robust distance-to-polyline/chamfer có maskconfidence. Mốc hidden trọng số0 trong data term.
4. Minimize `E = wC*contour + wL*visible_landmarks + wA*ARAP + wS*symmetry + wV*volume/barrier`. ARAP bảo toàn lân cận và volume barrier chống sụp/flip; symmetry mềm giữ nét trẻ em. Trọng số chọn theo pixel uncertainty rồi báo residual, không định nghĩa một bộ số tùy ý thành chứng cứ.
5. Front/profile để fit; **45° giữ lại** để xem liệu thể tích mới có tốt khi không được trực tiếp fit. Back chỉ kiểm tra consistency, phần sọẩn dùng bounded anatomical prior ghi rõ. Xuất contour overlay + displacement map + raw residual cùng render clay cố định.

Khả thi thư viện: Blender Python xuất/đọc cage và camera; NumPy/SciPy least-squares hoặc sparse solver ngoài Blender; silhouette non-differentiable cần outer-loop correspondences/finite differences. 318vertex thuận thử nhỏ, nhưng solver có thể rơi local minimum hoặc kéo đúng contour/sai interior. Không gọi đó là sculpt điện ảnh.

**Cơ sở cải thiện có thể có:** frontjawtaper và profilechinprojection được ràng buộc riêng nhưng giải chung; hạn chế méo khi nhìn45° bằng regularization và hold-out. **Chưa chứng minh cải thiện.** Điều kiện UV/key: giữ connectivity/UV nếu dùng cage cũ; thay Basis làm design presets cũ không còn được coi là đúng khi bật. Chưa làm facial keys trong phép thử silhouette.

## Phương án 2 — Contour-section surface construction (khác topology fitting)

Dựng một surface đầu nghiên cứu từ mạng đường cong/tiết diện, không deform donor. Không ghép sphere/ellipsoid và không tạo model trong vòng feasibility.

1. Trace front half-width theo độ cao và profile front/back envelope nhìn thấy. Đỉnh/chẩmẩn là các đường cong thiết kế do lựa chọn, có ít nhất hai envelope giả thuyết được vẽ trước; không gọi chúng là dữ liệu từ ảnh.
2. Dùng các tiết diện closed periodic B-spline 6–10cao độ; frontwidth ràng buộc bán kính ngang, profile ràng buộc extent trước/sau; điều khiển riêng fullnessmá và taperhàm bằng controlpoints. Không mặc định mọi tiết diện đều ellipse: chính ellipse tổng quát dễ quay lại đầu generic.
3. Loft một surface liên tục, kiểm continuity, pole/jawturn và curvature. Điều chỉnh ít controlpoints dựa trên contour evidence; 45° vẫn hold-out. Sau này nếu cần mới tạo cage/retopology, UV/keys mới; không giả nó giữ topology donor318.

**Cơ sở cải thiện có thể có:** silhouette là đầu vào xây dựng, thoát giới hạn vị trí edge-loop donor. **Rủi ro cao hơn:** khối má có thể đúng contour nhưng rỗng/ống khi nhìn xiên; topology/UV/key không kế thừa; bản vẽsectionthiếu từ ảnh phải được thiết kế. Không có bảo đảm phương án này tốt hơn1. Chưa tạo surface hoặc phần mềm prototype.

## Quyết định đề xuất và giới hạn

Chọn **phương án1 cho một phép thử có cổng nghiệm thu**, chỉ khi chủ dự án cho phép sau G1-V. Nó dùng được dữ liệu visible hiện có, giữ truy vết donor và dễ so sánh G1-AI. Phương án2 chỉ là lựa chọn thay thế nếu cage fitting bị giới hạn rõ; không tự chuyển từ1sang2 hoặc mở chuỗi thử vô hạn.

Không đề xuất photogrammetry/NeRF từ ba ảnh AI: không có ảnh cùng vật thật/camera, texture và tóc không bảo đảm tương ứng. Không đưa image-to-3D dịch vụ ngoài vào làm phương án thứ ba, không tải dữ liệu/chi phí ngoài.

Kết quả dự kiến chỉ là silhouette study, không head hoàn thiện. Giữ định hướng B/5H nhưng không suy 5H hoặc Hsọ chính xác từ tóc. Dừng trước reconstruction hiện tại; không G2/G3/rig/GLB/game.
