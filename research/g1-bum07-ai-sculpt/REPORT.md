# G1-AI — Báo cáo geometry thực và tự đánh giá

## Phạm vi / phương pháp

Chủ dự án cho phép Codex thực hiện AI geometry edit, thay quyết định chờ người sculpt ở giai đoạn manual. Method: `AI_ASSISTED_BLENDER_GEOMETRY_EDIT`. Không tự khai báo manual_human_sculpt. Hồ sơ G1manual cũ giữ nguyên; chỉ import hàm capture/compare read-only cho adapter mới.

Nguồn chính xác là bản G1-working từ baseline62bcb3f, Head Generic của Paul Kotelevets(CC0), không Scott hoặc B1. Có một mesh đầu; không tạo sphere/ellipsoid/cap để thay mesh. Chỉnh trực tiếp Basis và matching mesh coordinates, không tạo/xóa vertex/face/UV/key.

## Hai vòng đã thực hiện

1. **Round1:** front oval (má/temple đầy nhẹ, hàm thu, chinU); profile giảm posterior và carry mặt trước/trán/cằm bằng field vùng lớn;45° blend displacement trên adjacency, không smooth bề mặt chi tiết;back cân đối khối sau.318vertex đổi, max0.086514H. Depth/height0.952024→0.835732. Đã xem4render và ghi ART-REVIEW trước round2.
2. **Round2:** chỉ xử lý lỗi nhận ra từ render: cằm dưới còn nhọn, má–hàm45° phẳng. Carry chin lùi/lên, bù lower-jaw/lower-cheek volume;197vertex đổi thêm trên ngưỡng1e-5H, maxincrement0.031423H. Không thiết kế lại chẩm hoặc thêm chi tiết mặt. Đã xem đủ4render và dừng đúng2vòng.

Field proportional có đuôi ảnh hưởng suy giảm liên tục; vì vậy phạm vi “lower cheek/jaw/chin” là vùng ảnh hưởng chính, không giả rằng mọi vertex ngoài mask tuyệt đối bất động. Không có dedicated eyelid/lip/teeth/expression sculpt. Code/controls và số vertex theo stage trong provenance.json; CSV ghi tọa độ từng vertex để kiểm lại.

## Số đo sau cùng so donor

| Đại lượng | Donor P5.5 | G1-AI round2/final |
|---|---:|---:|
| Cage vertices / quad |318/316|318/316|
| Evaluated triangles, Subsurf1 |2528|2528|
| Width(Hreference) |0.736401|0.747276|
| Depth(Hreference) |0.952024|0.837303|
| Height(Hreference) |1.000000|0.983102|
| Width/height |0.736401|0.760120|
| Depth/height |0.952024|0.851694|
| MinZ / maxZ |4 /5|4.016898 /5|
| Raw non-manifold / tiny faces(<1e-12local²) |0/0|0/0|

Chiều sâu tuyệt đối giảm≈12.05%; height giảm≈1.69% vì cằm được nâng. Camera, object transform và thướcH không đổi; không tự scale after cho đủ1H. Không có body để xác nhận5H toàn thân.

318vertex vượtdelta1e-5H; max0.086514H, mean0.030127H, median0.028749H, RMS0.034241H, p950.062448H. Các số này chứng minh geometry khác thật, **không chứng minh đẹp hoặc9/10**.

UVhash và topologyindices giữ nguyên. Chỉ keyBasis đổi,9designkeys còn lại giữ nguyên coordinate, layout10blocks và value0. Preset/biểu cảm không được dùng; future preset mixing chưa test. Geometry finite, volume signed dương, head visible,1mesh,0armatures/actions/drivers; không chèn model ẩn. Đây không phải exhaustive self-intersection hoặc deformation test.

## Camera / lighting / ảnh so sánh

Bốn camera ORTHO thật P55_000/045/090/180, scale1.5H, target(0,0,4.5). Fixed setup kiểm bằng inventory đầy đủ camera/light/world/clay nodes/color management/head matrix/modifier. Subdivision1, smoothingflags như donor. Không dùng shader/lighting/subdivision để giả khác hình khối.

Before PNG nguồn P5.5 byte-preserved, hash xác minh; inputG1 geometry/setup so trước bằngP5.5 theo dossier baseline. After mới render round2 từ cùng native, CyclesCPU32samples/seed0/1200×1600. HeaderAI/notapproved là caption; final native chỉ đổi caption/sceneprovenance so với snapshotround2, rawdata giống hệt. Adapter whitelist duy nhất textbody HEAD_ONLY_LABEL đã định trước, không bỏ qua các field khác. PNGfinal là bản sao nguyênbyte renderround2; PDF chỉ dàn trang trước/sau.

## Kỹ thuật và mỹ thuật là hai kết luận khác nhau

**Kỹ thuật: PASS_SCOPED_GEOMETRY_AND_SETUP_CHECKS.** Saved final mở lại thành công; Basisdelta thật, data/setup được giữ, negativegate từ chối source không đổi dù cóprovenanceAI. Không sửa giấy tờ manual để giả đáp ứng human gate.

**Mỹ thuật tự đánh giá: FAIL_G1_ART_TARGET_WITH_PARTIAL_GEOMETRIC_PROGRESS.**

- Profile bớt sâu, cằm thấp lùi/lên và bớt nhọn: có cải thiện cục bộ.
- Front vẫn có cảm giác generic; contour thái dương–má–hàm chưa đọc thành oval trẻ em mềm của B đủ rõ.
-45° chuyển khối còn phẳng/cứng, chưa đủ tinh tế; không coi displacement lớn là tiến bộ nghệ thuật.
- Back cân đối nhưng chưa là lý do để PASS toàn silhouette.
- Không thấy mấu cằm tách kiểuB1 trong ảnh cuối, nhưng chưa khẳng định đã đạt độ bo tự nhiên hoàn toàn.

Không đánh giá mắt/tóc hoặc lấy thiếu chúng làm lý doFAIL. Facet shading cố định cũng không tự được coi là lỗi sculpt; nhận định nhắm vào đường viền/chuyển khối lớn. Hai vòng chưa đủ cải thiện tổng thể theoB để tự nghiệm thu; vì vậy kết luậnFAIL mục tiêu art và dừng, không vòng3/không chờ artist bên ngoài thay thế việc đã giao.

## Bảo vệ

NguồnHeadGeneric CC0 giữ credit/provenance P5.5; lịch sửG1manual và các phiên bản khác không thay. Không sửa main/Pages/Supabase/PR#2Draft/3nhân vật, không merge/rig/GLB/body/game. Không có muaasset hoặc thuêartist. Chủ dự án xem actualnative/PNG/PDF và quyết định; chưa có lệnh sangG2.
