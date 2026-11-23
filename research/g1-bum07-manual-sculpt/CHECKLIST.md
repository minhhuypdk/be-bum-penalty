# G1 — Checklist chuẩn bị và nghiệm thu tương lai

## Bộ công cụ hiện tại

| Mục | Trạng thái | Bằng chứng / giới hạn |
|---|---|---|
| Nhánh research/g1-bum07-manual-sculpt từ aa3f95c | PASS khi commit/push | Parent đúng, chỉ thêm thư mục G1 |
| Before nguyên byte P5.5, working độc lập | PASS kỹ thuật | SHA và inode khác; working chỉ thêm text/metadata G1 |
| Cage/UV/10 keys/refs/H/cameras/clay | PASS kiểm chuẩn bị | Inventory before/working bằng nhau, không Basis delta |
| G1-after | CHƯA CÓ | Không native hoặc ảnh after; folder chỉ README |
| Hướng dẫn 7 vùng, notes, intake | ĐÃ CHUẨN BỊ | Chưa có người làm hoặc notes thủ công đã điền |
| Audit/gate | PASS self-test chuẩn bị | Baseline/working được đọc; unchanged copy và notes rỗng bị từ chối |
| Audit/render-pair positive với sculpt thật | NOT_RUN | Chưa có submission; không tạo mesh giả để test |
| Sculpt silhouette G1 | CHƯA THỰC HIỆN | Workspace prep không phải sản phẩm sculpt |
| Mỹ thuật G1 | CHƯA NGHIỆM THU | Không chấm 9/10 hoặc tự PASS |
| main/Pages/PR #2 Draft/Supabase/lịch sử | Giữ nguyên | Chỉ thêm hồ sơ mới; 0 request Supabase, không merge |

## Khi có file người sculpt — tiêu chí riêng

| Nhóm | Cần kiểm | FAIL / giữ chờ |
|---|---|---|
| Provenance / thao tác thật | Human notes, version/hash, Basis đổi thực | Metadata/preset/transform-only; chưa xác nhận người làm |
| Bảo toàn data | UV/keys/topology 318/316; preset 0, active Basis | Mất UV/keys, đổi topology; không xóa để PASS |
| Geometry | Finite/manifold/face area/volume, tỷ lệ và delta được báo | Lỗi geometry; không tự rescale/cleanup |
| Phép so | Fixed setup bốn góc, world/clay/light/Subsurf/transform | Khác camera/lighting/shading che form |
| Sọ / trán / chẩm | Oval trẻ em, volume hợp lý ở front/profile/back | Phẳng/khối hộp/phồng quá hoặc chỉ đẹp một góc |
| Thái dương / má | Chuyển mềm, không bọng dán/gò má trưởng thành | Pinch, lõm gắt hoặc lệch nhận diện B |
| Hàm / cằm | Thu oval, cằm bo, profile không mấu | Hàm vuông/người lớn, V nhọn hoặc mấu cằm B1 |
| Nhận diện | B — Gió Sân Cỏ; không A/C/Scott/preset anime | Donor hoặc preset được gọi là BUM khi chưa sculpt phù hợp |
| Phạm vi | Chỉ silhouette đầu bảy vùng | Chuyển chi tiết G2/G3/rig/animation/GLB/game |
| Quyết định | Chủ dự án duyệt ảnh 0/45/90/180 và notes | READY_FOR_OWNER_REVIEW không phải G1 PASS |

Manifold check không chứng minh hết self-intersection hoặc chất lượng artistry. Không đặt ngưỡng số thuần túy thay phán đoán mỹ thuật. File tên G1-after vẫn chỉ là candidate chờ duyệt.
