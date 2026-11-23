# BUM 07 — G1-AI Actual Silhouette Sculpt

Baseline `62bcb3f55c5b14c347a6acb36114607a2c0e4b59` · Nhánh `research/g1-bum07-ai-sculpt` · 23/11/2026 (Asia/Saigon).

**Đã chỉnh geometry thật, đủ hai vòng G1-AI.** Không phải bộ chuẩn bị workspace. Không khai báo human/manual sculpt và không chờ artist ngoài. Concept giữ B — Gió Sân Cỏ.

**Kỹ thuật: PASS theo phạm vi kiểm. Mỹ thuật tự đánh giá: FAIL_G1_ART_TARGET_WITH_PARTIAL_GEOMETRIC_PROGRESS.** Depth/cằm có cải thiện cục bộ, nhưng silhouette còn quá generic và chuyển má–hàm chưa mềm, chưa đủ đạt mục tiêu B. Dừng sau hai vòng để chủ dự án xem ảnh, không tự chuyển G2 hoặc chấm9/10.

## Xem kết quả thật trước

- [G1-AI-after.blend](final/G1-AI-after.blend): Basis đã đổi,318vertex thay đổi so donor; chỉ một mesh Head Generic.
- Bốn PNG Blender cuối: [0°](final/head-front-000.png), [45°](final/head-three-quarter-045.png), [90°](final/head-profile-090.png), [180°](final/head-back-180.png).
- [PDF so sánh donor / G1-AI](BUM07-G1AI-BEFORE-AFTER.pdf), cùng camera/ánh sáng/clay/thước H.
- [CSV tọa độ trước/sau từng vertex](final/vertex-deltas.csv), [audit đọc lại native cuối](evidence/final-audit.json).
- [Báo cáo geometry và mỹ thuật](REPORT.md), [checklist tách kỹ thuật/mỹ thuật](CHECKLIST.md).
- Giữ riêng [vòng1](rounds/round1/) và [vòng2](rounds/round2/) với native, script provenance, render và review sau mỗi vòng.

## Thay đổi có kiểm chứng

318/318vertex khác donor trên ngưỡng0.00001H; max delta0.086514H, mean0.030127H, RMS0.034241H. Vòng2 sửa thêm197vertex so vòng1, max increment0.031423H. Topology318đỉnh/316quad, UV,9design key ngoàiBasis, giá trịpreset0, cameras/lights/clay/Subsurf giữ nguyên. Head vẫn2528tri evaluated, không tăng subdivision.

Header label trong native cuối đổi thành `G1-AI R2 / NOT APPROVED`; chỉ là caption, không đổi geometry so round2. Camera/H/material/light không đổi. AI adapter chỉ cho khác body của đúng title này theo whitelist; không dùng nó để bỏ qua shader, camera hoặc hình học.

PNG before là render Blender P5.5 được giữ nguyênbyte và xác minh hash, không phải ảnhAI. PNG after xuất mới từ round2 bằng Blender4.3.2 CyclesCPU32samples,1200×1600,seed0; một model cho cả bốn góc. Chỉ caption khác ngoài geometry, không retouch. PDF là bố cục tài liệu so sánh các PNG gốc.

## Nguồn và quyền

Dùng đúng Head - Generic Topology của Paul Kotelevets, Blender Human Base Meshes1.4.1, CC0, từ workspace P5.5/G1. Không dùng mesh Scott/B1, không ghép sphere/ellipsoid thay donor. [Provenance/license nguồn](../p55-bum07-sculpt-foundation/PROVENANCE.md) giữ nguyên. Geometry derivative trong vòng này chỉnh bởi Codex qua Blender Python; method **AI_ASSISTED_BLENDER_GEOMETRY_EDIT**. Giữ metadata author/license nguồn và ghi rõ thay đổi, không ngụ ý tác giả bảo trợ.

Giữ toàn bộ key blocks; chỉ Basis và mesh vertices tương ứng được chỉnh. Chín key design cũ giữ nguyên coordinate và ởvalue0. Vì Basis đổi, việc mix các preset cũ **chưa được kiểm chứng**, không coi chúng là facial rig. Chưa có tóc, facial expression, rig, animation, GLB hoặc body mới.

## Công cụ và giới hạn vòng

- `scripts/sculpt-round1.py`: bốn bước G1.1front, G1.2profile, G1.3blend displacement45°, G1.4back; chỉ sửa coordinate Basis của donor.
- `scripts/sculpt-round2.py`: từ round1, chỉ sửa lower cheek/jaw/chin theo ART-REVIEW vòng1. Không ghi đè round1, không vòng3.
- `scripts/ai_adapter.py`: adapter riêng nhận provenanceAI; tái dùng hàm structural read-only từ G1manual. **Không sửa g1_tools.py, notes hoặc hồ sơ manual**.
- `scripts/render-round.py`: render từng round từ saved native, không đổi head hoặc save file; kiểm fingerprint mỗi góc.
- `scripts/finalize-delivery.py`: đóng gói round2 + caption/provenance, raw geometry/key/UV giống hệt round2; không vòng geometry thứ ba.

Các script tạo round từ chối overwrite output đã có. Không chạy lại để tạo thêm biến thể trên dossier đã bàn giao; nếu tái lập, dùng bản sao riêng và ghi rõ đó là replay, không vòng nghiên cứu mới. `verify-artifacts.py` chỉ kiểm integrity và dữ liệu đã có, không sculpt.

H đo theo donor reference, after có chiều cao0.983102H do chỉnh cằm; **không rescale để che độ lệch**. Định hướng body5H giữ nhưng chưa có toàn thân để đo. Finite/manifold/volume không chứng minh hết self-intersection, deformation hoặc chất lượng mỹ thuật. Không có kết quả iPhone/FPS/GLB trong G1.

## Bảo vệ / điểm dừng

Chỉ thêm thư mục này trên nhánh mới. Không sửa main, Pages, Supabase, PR#2Draft, ba nhân vật khác hoặc lịch sử G1manual/P5.5. Không merge, mua/thuê, tích hợp game. **Đã dừng tại G1-AI sau2/2 vòng, chờ chủ dự án nghiệm thu render; chưa G2.**
