# P5.5 — Nguồn, license và tính toàn vẹn

## Nguồn chính xác

- Asset: **Head - Generic Topology** (tên object trong Blender, dấu gạch nối ASCII), tác giả **Paul Kotelevets**.
- Bundle: **Blender Human Base Meshes v1.4.1**, [trang phát hành](https://www.blender.org/download/demo-files/), [ZIP download chính thức đã tải](https://download.blender.org/demo/asset-bundles/human-base-meshes/human-base-meshes-bundle-v1.4.1.zip).
- SHA256 ZIP: `811f43accbb31a88266d932f8f5563b2d13586fca0ba2693aad1f5fe582b3515`,50,643,039bytes, trùng P5.4. Tải lại trong phần đầu P5.5 ngày20/11; tiếp tục kiểm/bàn giao23/11, không bắt đầu lại dự án.
- Native gốc: `human_base_meshes_bundle.blend`, SHA trong `evidence/build-provenance.json` khớp native đã audit P5.4. Archive/native gốc giữ riêng trong `/workspace/bum07-source-archives`, không bị save/ghi đè. Các file này không nhập nguyên bundle vào scene P5.5.

## Phạm vi quyền

Metadata của **đúng object** ghi `author=Paul Kotelevets`, `license=CC0`; README bundle ghi các assets được cung cấp là public domain theo CC0. [CC0](https://creativecommons.org/publicdomain/zero/1.0/) cho dùng game thương mại, sửa và phân phối mesh/GLB/blend; không bắt buộc credit. Vẫn ghi nguồn/tác giả/license/hash để bảo toàn provenance; không ngụ ý tác giả bảo trợ BÉ BUM.

Native bundle còn text `License` nói riêng **Rain Rig CC BY4.0**. Đã giữ notice này trong snapshot làm chứng cứ, không xóa hoặc biến nó thànhCC0. P5.5 chỉ append object Head Generic có grant CC0 riêng và text notices cần thiết; **không Rain Rig, Snow/Scott, thân hoặc rig khác**. Không suy license phần mềm Blender hoặc code/add-on thành license geometry. Xem metadata/notices nguyên văn đã lưu trong [audit P5.4](../p54-bum07-artist-workflow/evidence/human-bundle-audit.json).

Reference AI B/P5.2R và render R là tài liệu lịch sử dự án, ghi nhãn trong native; không gán chúng là ảnh model P5.5. Font DejaVu cho ruler được pack; copyright/license kèm ở `reference/DejaVu-font-copyright.txt`.

Credit khuyến nghị nếu dùng asset sau này: `Head – Generic Topology by Paul Kotelevets / Blender Human Base Meshes v1.4.1 — CC0 — source URL. Modified: [ghi thao tác thực tế khi có].` P5.5 chỉ thêm scene/camera/Hguide/reference/clay; chưa có sculpt BUM.

## Snapshot và workspace khác nhau thế nào

`donor/head-generic-source-snapshot.blend` là **container mới của object được chọn**, không phải file bundle byte-identical. Snapshot giữ nguyên object name, original transform,318vertices/316quads, UV,10shape-key blocks và metadata. Không có parent/child/rig hoặc body ngoài phạm vi.

`bum07-p55-sculpt-workspace.blend` dùng cùng data, đặt lại object transform **uniform**, không apply vào coordinate cage/keys. Thêm clay presentation, camera/guide, reference images, editor layout và hướng dẫn. Subsurf viewport/render đặt cùng1 để phép đo H và render nhất quán; modifier không apply. Thay đổi editor/scene không phải sculpt hoặc kết quả mỹ thuật.

Signature SHA riêng cho vertex coordinates, polygon indices, mọi UV loop và coordinate từng key block được so trước/sau. Các preset đều0. `evidence/build-provenance.json` ghi original/working modifiers, normalization matrix và signature; `workspace-audit.json` kiểm lại file cuối và khả năng Edit Mode. Không dùng SHA cả native mới để giả nói container giống native nguồn.

## H và camera

Đo min/max Z của **evaluated head neutral ở Subsurf1**, không có cổ; crown/chin kiểm trong render. Uniform scale đưa khoảng Z này thành1H, minZ4/maxZ5. Nguyên coordinate cage local được giữ; object transform thay đổi có chủ đích. Mốc này chuẩn bị sculpt, không chứng minh donor đã khớp tất cả tỷ lệ khuôn mặt B.

0/45/90/180 dùng camera ORTHO thật, công thức orbit từ P5.2R/P5.4, target mới(0,0,4.5), scale1.5H. Không gọi là camera pixel-identical bản R target cũ. Projection1H được kiểm cả bốn camera. Ruler HUD camera-local thay parent/angle label giữa các render; head geometry/transform/key values không đổi. References là image empties viewport-only, không che đầu render; head làm việc luôn visible.

## Giới hạn kiểm chứng

Đã mở và vào–ra Edit Mode không sửa vertex; đã kiểm GUI/reference board và render donor. **Chưa sculpt thử bằng brush**, chưa có G1 silhouette BUM, G2face hoặc G3hair; không thử rig/deformation/GLB/iPhone. Subsurf/cage/UV hợp lệ không bảo đảm sculpt đạt mỹ thuật, topology cuối hoặc chất lượng9/10. Người làm3D vẫn phải thực hiện thủ công theo guide và được chủ dự án duyệt.

## Sửa một lỗi ghi nhận transform trong audit

Lần ghi metadata đầu đọc `matrix_world` ngay sau library append trước dependency update nên nhận cached identity. Kiểm lại đúng source hash sau update cho thấy snapshot giữ transform gốc đúng; đã sửa bản ghi và thêm update vào script, **không di chuyển/sửa geometry donor để vượt kiểm tra**. `evidence/source-transform-diagnosis.json` lưu matrix trước/sau và đối chiếu snapshot.
