# BUM07 G1-R — Multi-view Constrained Cage Fitting

Baseline `213edc67991d236fbcf105253e5f03cfd8f9fff6`; nhánh `research/g1r-bum07-constrained-fitting`. Thực hiện 23/11/2026 (Asia/Saigon), sớm hơn cửa sổ mục tiêu24–30/11. Không tạo tác vụ chạy tương lai hoặc cam kết lịch ngầm.

**Đã thực hiện fitting geometry thật: một phép thử + đúng một lượt sửa. Kết luận tổng thể G1-R: FAIL.** Geometry/integrity PASS trong phạm vi kiểm; contour profile chưa đạt dung sai; chưa tạo được cải thiện mỹ thuật rõ theo B. Không chuyển phương án2 hoặc G2, không tự PASS mỹ thuật.

## Xem / tải kết quả

- [G1-R-after.blend](final/G1-R-after.blend) — file chỉnh sửa được, Basis đã đổi trên Head Generic CC0; không phải workspace trống.
- Render Blender thật: [0°](final/renders/head-front-000.png), [45°](final/renders/head-three-quarter-045.png), [90°](final/renders/head-profile-090.png), [180°](final/renders/head-back-180.png).
- So sánh P5.5 / G1-AI / G1-R: [front](final/comparison/comparison-000.png), [45°](final/comparison/comparison-045.png), [profile](final/comparison/comparison-090.png), [back](final/comparison/comparison-180.png).
- Overlay ảnh concept và mesh evaluated: [front](final/overlays/front-overlay.png), [profile](final/overlays/profile-overlay.png). Nền là ảnh AI đã khóa, đường mesh lấy từ geometry Blender; **overlay không phải render Blender của concept**.
- [Báo cáo solver/geometry/mỹ thuật](REPORT.md), [checklist](CHECKLIST.md), [audit geometry](final/geometry-audit.json), [đọc lại native](final/native-readback.json), [residual evaluated](final/evaluated-residual.json).

Chỉ thêm thư mục này. Giữ nguyên lịch sử P5.5/G1-AI/G1-V; không main/Pages/Supabase/PR2 hoặc nhân vật khác. Không rig/animation/GLB/body/game. **Đã dừng G1-R để chủ dự án xem render.** Gameplay hiện có không bị sửa; vòng này không thực hiện module gameplay song song.

## Công cụ tái lập / kiểm tra

Python3 + NumPy/SciPy/Pillow; Blender4.3.2, CyclesCPU. Scripts ghi rõ trial/repair, guard từ chối ghi đè geometry array hiện có. Tái lập chỉ trong bản sao riêng, không chạy lại để tạo vòng mỹ thuật thứ ba. `verify-artifacts.py` kiểm hồ sơ hiện tại, không sửa mesh. `verify-native.py` mở native bằng Blender để đối chiếu dữ liệu. `landmark-sensitivity.py` là diagnostic, không tạo Blender candidate. Nguồn procedural chung không được dùng: fitting giải cage bằng dữ liệu contour và regularization như báo cáo.
