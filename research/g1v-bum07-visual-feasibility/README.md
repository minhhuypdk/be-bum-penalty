# BUM07 — G1-V Visual-guided reconstruction feasibility

Baseline `841fd7c424bce71ee7418c3cd7955feacfd4ff49`. Nhánh `research/g1v-bum07-visual-feasibility`. Ngày 23/11/2026 (Asia/Saigon).

**Kết luận: khả thi có điều kiện để thử dựng silhouette có ràng buộc ảnh; chưa đủ dữ liệu để tái dựng một đầu 3D duy nhất hoặc cam kết cải thiện mỹ thuật. Chưa chạy reconstruction.** Không phải vòng G1-AI thứ ba, không G2.

- [Bảng annotation bốn góc](annotations/LANDMARK-BOARD.png): [front](annotations/front-landmarks.png), [45°](annotations/045-landmarks.png), [profile](annotations/profile-landmarks.png), [back](annotations/back-landmarks.png).
- [Thẩm định và hai phương án kỹ thuật](FEASIBILITY.md).
- [Bảng tỷ lệ, sai khác và độ tin cậy](CONSISTENCY.md).
- [Landmark ở tọa độ ảnh gốc](data/landmarks.csv), [tỷ lệ ảnh](data/image-ratios.json), [nguồn/hash](data/sources.json).
- [Checkpoint và tiêu chí dừng](CHECKLIST.md).

Các ảnh nền là concept AI P5.2R đã khóa, không phải render Blender. Annotation chỉ đánh dấu quan sát 2D bằng Pillow, không tạo ảnh nhân vật mới. Tọa độ do Codex đánh dấu khi xem ảnh, không phải ground truth từ camera hay máy đo. Màu xanh chỉ mốc thấy được; màu vàng chỉ tóc, vùng bị che hoặc ước lượng. Đường tròn vàng thể hiện vùng bất định, không phải số đo sọ.

Không tạo/sửa `.blend`, mesh, rig, GLB, game; không chạy Supabase, không sửa PR #2/main/Pages hoặc dữ liệu lịch sử. Dừng tại feasibility để chủ dự án chọn có cho phép dựng thử hay không.
