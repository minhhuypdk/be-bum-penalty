# G1 — Hướng dẫn cho người sculpt thủ công

Concept duy nhất: **B — Gió Sân Cỏ**. Đây là G1 silhouette, không G2 chi tiết mặt, không G3 tóc. Codex chuẩn bị công cụ; chưa có thao tác sculpt nào được thực hiện hoặc nghiệm thu.

## Mở đúng bản làm việc

Mở `working/G1-working.blend` bằng Blender4.3.2 hoặc tương thích. Auto Run Python Scripts tắt, không cần add-on. Workspace giữ Head Generic/UV/10key blocks,7ảnh tham chiếu đóng gói, font, thướcH và4camera P5.5. Tab BUM07_SCULPT: reference trái, cage phải. Tab REFERENCE_BOARD chứa conceptB/P5.2R (AI design only) và ảnh R (render Blender lịch sử).

Text P5.5 được giữ làm lịch sử; text mới **G1_HUMAN_SCULPT_GUIDE_VI** là hướng dẫn giai đoạn này. Quyền thực hiện G1 là dành cho người sculpt, không cho Codex tự chỉnh mặt. Tên object/source/P55camera được giữ để đối chiếu; tên P5.5 không có nghĩa đây là bản đã sculpt.

- **Không ghi đè** P5.5 hoặc `checkpoints/G1-before.blend`. File before là snapshot nguyên byte và kiểm bằng SHA, không phải hard link.
- Lưu một bản Save As `working/G1-working-<artist>-<YYYYMMDD>-v001.blend`, tăngv002/v003 trước thay đổi lớn. Không đặt tên `G1-after` cho bản chưa chỉnh.
- Chọn mesh đầu duy nhất, Basis active, mọi design key khác0. Giữ UVMap và10key blocks, không thêm/xóa/đổi tên keys hoặc vertex order. `Real_Kid/Toon_Anime_Kid` là ví dụ donor, không được áp rồi gọi là BUM.
- Giữ object transform/uniform scale, modifier Subsurf1, camera, đèn, clay, world/color management, render resolution và datums. **Không Apply Scale/Rotation, không remesh/decimate/retopo/Dyntopo/xóa keys để tiện sculpt** trong G1. Nếu cần đổi cấu trúc, ghi vấn đề và hỏi lại về phạm vi, đừng làm để vượt kiểm tra.

## Kỹ thuật thao tác

Với318đỉnh cage, bắt đầu ở **Edit Mode + Proportional Editing**, dùng Grab/di chuyển vùng chọn cỡ lớn. Orbit thường xuyên để kiểm chiều sâu; có thể dùng Sculpt Grab khi làm trên Basis nhưng không thay topology hoặc bật Dyntopo. Đây là thao tác bằng tay của người làm3D, không chạy script fit/preset/generator.

Mỗi vùng: lưu checkpoint trước, chỉnh ít và có chủ đích, xem0/45/90/180, ghi thao tác và đánh giá. Đối xứngX là công cụ hỗ trợ, không biến silhouette thành hai nửa cứng; chưa làm bất đối xứng biểu cảm. Không chỉnh vật liệu/ánh sáng để che form.

## Từng vùng G1

| Vùng | Thao tác thủ công / đích cần đọc | Lỗi cần tránh và góc kiểm |
|---|---|---|
| Sọ — skull | Dùng vùng chọn lớn điều chỉnh tương quan khối trước/sau, độ rộng/sâu; giữ đầu trẻ em oval mềm | Không chỉ scale cả object; không hộp/bóng cầu. Kiểmfront/profile/back |
| Trán — forehead | Làm trán đầy vừa và chuyển mượt lên đỉnh, giữ khoảng cân đối với má | Không trán phẳng như tấm hoặc phình kiểu sơ sinh. Kiểm0/45/90 |
| Thái dương — temples | Chỉnh chuyển tiếp trán–bên sọ–tai bằng vùng rộng, tránh bóp giữa mắt và tai | Không lõm gắt hoặc eo sọ. Kiểm45/profile vàđối xứngfront |
| Má — cheeks | Tạo volume má trẻ em nhẹ, đọc rõ ở45, nối mềm vào hàm | Không bọng tròn dán hoặc gò má trưởng thành. Chưa sculpt mí/khóe/biểu cảm |
| Hàm — jaw | Thu mềm về cằm theo oval, kiểm đường dưới hàm từfront vàprofile | Không hàm vuông/cơ trưởng thành hoặcVnhọn. Không kéo cổ vì donor này chỉ là đầu |
| Cằm — chin | Bo form thấp nhất và chuyển khối vào hàm bằng thao tác tay, giữ chiều sâu hợp lý | Không mấu móc như B1, không cằm bẹt/kéo dài. Kiểm0/45/90, không dịch cả đầu để giả tỷ lệ |
| Chẩm — occiput | Chỉnh độ đầy phía sau, liên tục từ đỉnh xuống đáy chẩm, kiểm hai bên | Không mặt sau phẳng hoặc phồng quá sâu. Kiểm90/180/góc cao bổ sung |

H = đỉnh sọ–cằm neutral, không tóc. P5.5 bắt đầu đầu evaluated1H tạiZ4..5; sceneunit không phải mét. Target toàn thân5H vẫn là thiết kế, **G1 chỉ có đầu nên không đo toàn thân**. Số rộng/sâu từ [P5.2R](../p52r-bum07-design-lock/MODEL-CONSTRUCTION-GUIDE.md) là tham chiếu thiết kế, không bằng chứng donor đã khớp. Nếu chiều cao/ratio thay đổi do sculpt, ghi delta và lý do; Codex chỉ báo số, không tự rescale hoặc tự đặt dung sai mỹ thuật.

## Kiểm bằng camera đã khóa

Bốn camera `P55_ORTHO_000/045/090/180`, ORTHO1.5H, target(0,0,4.5). Chọn camera rồi Ctrl+Numpad0; Num0 xem camera. Không dịch camera/cắt crop để làm góc xấu đẹp hơn. HUD thước camera-local khi render-pair được reparent kỹ thuật, không thay đầu; đừng chỉnh geometry thước. H0/H1 là datumworld.

Người sculpt có thể preview tại máy mình trong working file. Bộ ảnh review chính thức chỉ chạy sau khi nhận file chỉnh thật và qua preflight kỹ thuật; trước/sau dùng cùng camera/đèn/clay. Ảnh màu trong reference là concept/lịch sử, không phải ảnh sauG1.

## Hoàn tất một lượt thủ công

1. Giữ snapshotbefore; lưu file sau thao tác thực thành tên có artist/ngày/version. Không dùng filehash đổi vì Save As làm bằng chứng sculpt.
2. Điền `templates/SCULPT-NOTES.template.json` bằng thông tin thật: người làm, thời điểm, vùng chỉnh, công cụ, thay đổi/known issues, xử lý shape keys. Đừng xác nhận manual_sculpt nếu chỉ đổi UI/preset/transform.
3. Xem [quy trình nhận file](INTAKE.md). Chưa tự gọi G1PASS hoặc đưa vào collectionApproved.
4. Chờ chủ dự án xem silhouette4góc. Chưa chuyển chi tiết mặt/tóc/rig/GLB/game.

## Nếu công cụ báo lỗi

Không xóa UV/keys, sửa số liệu hoặc đổi source để đạtPASS. Giữ candidate nguyên vẹn; đọc báo cáo, người sculpt sửa trong bản sao mới. `READY_FOR_OWNER_REVIEW` chỉ là đủ điều kiện kỹ thuật để xem ảnh; không chứng minh đẹp, đạtB hoặc đạt9/10. Nếu file mới chỉ đổi preset/transform/metadata, công cụ từ chối và không xuất review sau giả.
