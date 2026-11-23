# P5.5 — Hướng dẫn sử dụng sculpt workspace

**Đây là nền kỹ thuật, không phải ngoại hình BUM đã dựng hoặc được nghiệm thu.** Không có sculpt thủ công, tóc, facial rig, animation hay GLB trong P5.5. Concept chính thức vẫn là B — Gió Sân Cỏ; không dùng các preset người lớn/anime để tuyên bố là BUM.

## Mở và định hướng

Dùng Blender4.3.2 hoặc bản tương thích, mở `bum07-p55-sculpt-workspace.blend`, giữ Auto Run Python Scripts tắt. Không cần add-on, file ảnh hoặc font ngoài: reference/font đã pack.

- Tab **BUM07_SCULPT**: ảnh P5.2R ở trái, đầu làm việc ở phải; dropdown ảnh cho phép đổi sang concept B, profile/back hoặc R. Properties ở Object Data hiển thị các shape keys giữ từ donor.
- Tab **BUM07_REFERENCE_BOARD**: bảng7ảnh lịch sử trong viewport, có tên gắn nhãn AI hoặc Blender. Numpad1 về front, Home nếu cần frame scene; ảnh là Empty kiểu Image, không geometry đầu. Collection này không render, không phải che mesh lỗi.
- Tab **BUM07_README**: hướng dẫn tiếng Anh/nguồn; chọn text `02_HUONG_DAN_SCULPT_VI` trong Text Editor để đọc hướng dẫn này ngay trong native.
- Object làm việc duy nhất là `BUM07_G1_WORKING_HEAD__DONOR_BASIS_NOT_SCULPTED`. Đầu donor giữ318đỉnh/316quad, UVMap và10key blocks (Basis+9design keys). Mọi preset value bằng0. Không có Blink/Smile.

1đơn vị scene được dùng như1H, **không phải mét**. +Z lên, mặt−Y, +X bên trái giải phẫu. Đầu neutral evaluated ở Subsurf1 có cằmZ4 và đỉnh sọZ5; bbox donor không có cổ. Đây là đầu riêng; không có cơ thể mới để chứng minh toàn thân5H.

Bốn camera `P55_ORTHO_000/045/090/180` là orthographic thật, scale1.5H, target(0,0,4.5). Num0 xem camera active; chọn camera trong Outliner rồi Ctrl+Numpad0 đổi camera. HUD thước H là vật trình bày gần camera, được script reparent khi xuất bộ4góc. Nếu tự đổi camera trong GUI, render riêng có thể cần parent lại `CAMERA_LOCAL_TECHNICAL_RULER` về camera đó (local location0,0,−3); **không di chuyển đầu để sửa thước**. Các datums `H0_CHIN__Z4`, `H1_CROWN__Z5` là mốc world thật; bật Extras trong viewport để xem.

## Lưu checkpoint trước khi làm thủ công

P5.5 dừng ở chuẩn bị. Chỉ thực hiện các bước G1/G2/G3 khi có người thao tác Blender và được chủ dự án cho phép. Không ghi đè native P5.5, donor snapshot hoặc R.

1. File > Save As thành `bum07-G1-before-YYYYMMDD.blend` ở nhánh/thư mục mới được phép.
2. Giữ nguyên `donor/head-generic-source-snapshot.blend` và SHA. Có thể đánh dấu read-only bằng hệ điều hành trên máy artist, không dựa vào tên file để bảo vệ.
3. Sau mỗi buổi chỉnh lưu `...G1-after...`, ghi người làm, thao tác, camera/material thay đổi và số đoH. Không tạo nhãn APPROVED khi chưa có chủ dự án duyệt.
4. Collection `04_APPROVED_CHECKPOINTS__EMPTY` đang trống có chủ đích. Chỉ đưa bản sao vào đó sau nghiệm thu; lưu native riêng vẫn là cách phục hồi chính.

## G1 — Silhouette, bắt buộc thao tác thủ công

Chọn head, Basis active, mọi key khác0. Tab vào Edit Mode; bật Proportional Editing khi cần chỉnh khối lớn. Dùng Grab/Scale vùng chọn có phán đoán hình khối để chỉnh oval, trán, má–hàm/cằm và chiều sâu sọ theo concept B. Không tự động fit vài mốc ảnh AI và không chọn `Toon_Anime_Kid` làm BUM. Ảnh AI có sai khác giữa góc, phải dùng logic3D và hồ sơ P5.2R làm chuẩn, không ép pixel mù quáng.

Object có **uniform scale** để giữ raw cage/UV/key data đúng donor. G1 chỉnh Edit Mode được; không Apply Scale vào donor snapshot. Nếu cần Apply Scale cho thao tác sculpt sau này, làm trên **bản sao làm việc**, ghi thay đổi và kiểm lại worldH; không dùng checksum raw ban đầu để giả vờ coordinates chưa đổi.

Kiểm front/45/profile/back thường xuyên. Render cùng camera/đèn/H; profile không mấu cằm, mặt không trưởng thành, không chỉ đẹp front. Lưu before/after; **chờ chủ dự án duyệt silhouette** trước G2.

## G2 — Face, sau duyệt G1

Collection G2 hiện **trống**, không phải có sản phẩm đang bị ẩn. Không có bước này đã được làm trong P5.5.

- Giữ một checkpoint G1 còn đầy đủ keys. Duplicate approved head sang file/collection G2 mới. Với high-detail sculpt, chỉ trên COPY: dùng Shape Keys menu **Delete All Shape Keys (Apply Mix)** nếu phù hợp để bake trạng thái đã duyệt; kiểm lại silhouette. Các design key donor không phải facial rig, không cần cố giữ trong high sculpt nếu cản thao tác.
- Gỡ modifier Subsurf chưa apply trên copy trước khi thiết lập Multires. Tăng cấp vừa đủ và dùng Sculpt Mode; không Dyntopo/voxel remesh trên cage đang cần giữ shape keys. Không apply modifier/xóa keys trong donor hoặc checkpoint G1 gốc.
- Người sculpt phải trực tiếp tạo volume orbital/canthi/mí, cheeks, nose/alar, môi/khóe, cằm/tai. Đừng chỉ smooth, tăng polygon, đổi roughness hoặc lighting. P5.5 chưa thêm eyeballs/lids riêng hoặc mouth interior/teeth; phải thiết kế đúng ở giai đoạn được duyệt sau, không coi donor là cấu trúc Blink sẵn.
- Kiểm clay và vật liệu cơ bản ở0/45/90. Mắt có chiều sâu, mắt hạnh nhân theo B; môi có volume và liên hệ má, không đường cười phẳng. **Chờ duyệt face**, chưa rig/biểu cảm.

## G3 — Hair, sau duyệt face

Collection G3 đang **trống**; không có tóc hoàn thiện. Khi được phép, người sculpt thiết kế tóc rẽ trái giải phẫu (bên phải ảnh front), mái quét thấp sang phải nhân vật,5–7cụm lớn theo hướng dẫn P5.2R. Đó là ý đồ form, không số object bắt buộc. Hairline/gáy liên tục, có chiều sâu/taper, không cap/ống nhựa/rãnh song song.

Đánh giá0/45/90/180 và góc cao trước khi xin duyệt tóc. Không tự chuyển facial rig/animation/GLB/body hoặc game sau G3. Chưa tạo ba nhân vật khác.

## Xuất lại ảnh kiểm tra donor P5.5

Từ root repo, dùng Blender4.3.2:

`blender -b --disable-autoexec -t 3 --python-exit-code 1 --python research/p55-bum07-sculpt-foundation/scripts/render-checks.py`

Script chỉ đọc native, đổi camera/HUD và lưu PNG; không thay đầu/keys hoặc lưu native. Các PNG có nhãn **DONOR BASIS / NOT BUM**, không phải ảnh nghiệm thu mỹ thuật. Sau khi artist chỉnh trong working copy tương lai, phải dùng script/bản báo cáo phù hợp file mới; đừng ghi đè bộ P5.5 để mất đối chứng.

**Điểm dừng:** P5.5 chỉ chuẩn bị. Không tự bắt đầu sản xuất, mua asset, thuê artist, sửa main/Pages/Supabase/PR#2 hoặc tích hợp game.
