# P5.5 — Checklist PASS / FAIL

PASS dưới đây chỉ thuộc phạm vi **sculpt foundation**, không nghiệm thu ngoại hình BUM.

| Tiêu chí | Kết quả | Bằng chứng / giới hạn |
|---|---|---|
| Baseline2f96d88, nhánh mới | PASS khi commit/push | Chỉ thêm thư mục P5.5; không đổi lịch sử |
| Đúng ZIP/đúng object/tác giả | PASS | ZIP khớp P5.4; library append đúng Head Generic; Paul Kotelevets/CC0 |
| Phạm vi license rõ | PASS đúng asset | Metadata+README; giữ Rain notice riêng, không nhập rig hoặc gán RainCC0 |
| Donor nguyên data và R giữ nguyên | PASS | Source/archive SHA; snapshot geometry/UV/keys/original transform; R khớp manifest lịch sử |
| Một mesh đầu, không asset ngoài phạm vi | PASS | Audit object count; không armature/action; reference images khác với model |
| Cage318vertices/316quad/UV/10keys | PASS | Signature từng data như source; tất cảpreset0 |
| Camera orthographic thật4góc | PASS | Camera objects + projection1H + render metadata |
| Mốc H/các trục rõ | PASS | Evaluated donor head1H, Z4..5, sceneunitsNONE; +Zup/−Yface/+Xleft |
| Tỷ lệ toàn thân BUM5H | NOT_TESTED | Chỉ có đầu; mục tiêu thiết kế vẫn5H, chưa dựng body |
| Reference board hoạt động | PASS theo GUI/audit |7packed images; AI/R phân biệt, screenshot native; không cần ảnh ngoài |
| File mở/chỉnh sửa được | PASS | Native readback, vào–ra Edit Mode không đổi data; GUI mở thành công |
| G1/G2/G3 sẵn collection/hướng dẫn | PASS chuẩn bị | G1 donor unsculpted; G2/G3/Approved trống có nhãn; guide VN/EN đóng gói |
| Sculpt thủ công đã thực hiện | KHÔNG THỰC HIỆN | Chưa brush hoặc fit mặt; không giả nhận có artist |
| Silhouette/face/hair của BUM được duyệt | CHƯA ĐƯỢC DUYỆT | Render là donor Basis, không đạt/chấm9/10 |
| Rig/animation/GLB/game/iPhone | NGOÀI PHẠM VI / NOT_RUN | Không tạo hoặc suy đoán kết quả |
| main/Pages/PR2Draft/Supabase/nhân vật khác | Giữ nguyên | Snapshot readonly+diff trước/sau push;0request Supabase |
| Mua/thuê/chuyển sản xuất | KHÔNG THỰC HIỆN | Dừng tại P5.5, chờ người làm và cho phép rõ ràng |

Nếu file thiếu refs/keys, projectionH sai hoặc source hash không khớp thì FAIL kỹ thuật và phải báo. Workspace đạt các điều kiện kiểm chứng không thay cho nghiệm thu nghệ thuật; không tự chuyển G1 sản xuất hoặc giai đoạn kế tiếp.
