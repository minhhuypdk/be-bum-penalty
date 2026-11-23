# Nhận file sculpt thủ công — CHƯA CÓ SUBMISSION

Hiện chỉ có bộ công cụ. Không có G1-after giả. Chỉ thực hiện quy trình bên dưới **khi người sculpt đã chỉnh hình dáng thật**.

## Người sculpt gửi gì

1. Save As file sau G1 có tên artist/ngày/version. Chuyển **Object Mode rồi Save** để dữ liệu Edit/Sculpt được cập nhật; không ghi đè before hoặc P5.5.
2. Giữ UV, 10 key blocks, topology 318 đỉnh / 316 quad, active Basis và preset 0. Không Apply Transforms, đổi Subsurf/cameras/đèn/clay. Đây là G1 cage, chưa G2/G3.
3. Điền `templates/SCULPT-NOTES.template.json` bằng thông tin thật; dùng markdown để ghi chi tiết nếu cần. Artist là người trực tiếp thao tác. `completed_at` dùng ISO8601 kèm timezone. `known_issues` phải có nội dung, kể cả “chưa phát hiện”. Không dùng template rỗng hoặc xác nhận manual nếu chỉ đổi UI/preset/transform.
4. Gửi `.blend` và notes qua phiên chat/repository đúng nhánh G1, hoặc đặt trong `incoming/`. Không gửi credentials. Reference đã pack; Codex không chạy script đi kèm file gửi.

Nếu dùng Git: clone/fetch và checkout `research/g1-bum07-manual-sculpt`; chỉnh working/copy riêng, không checkout/commit main. `incoming/*` mặc định bị ignore để tránh publish nhầm. Không tự force-add file riêng tư. File hiện khoảng 15MB; nếu tương lai vượt giới hạn GitHub thì chọn cách lưu phù hợp, không xóa texture/keys nhằm giảm size.

## Codex nhận nguyên file

Lưu candidate/notes theo version và hash nguyên byte. Không ghi đè before/P5.5 hoặc file artist. Nếu nhận qua upload, tải đúng file vào workspace, kiểm hash rồi mới dùng.

Audit tắt autoexec, không thay vertex/UV/keys/transform/material để “pass”. So Basis theo các vertex tương ứng: **filehash khác không chứng minh sculpt**. Chỉ đổi metadata, preset, transform hoặc Save As mà không có Basis delta sẽ bị từ chối và không có review/render after.

Thay đổi hình học cũng không tự chứng minh tác giả thủ công hoặc chất lượng. Cần notes thật và chủ dự án xác nhận thao tác/nhận diện.

## Audit chỉ đọc khi có file thật

Từ root repo, thay đường dẫn bằng candidate và notes thực. Không chạy với template chưa điền:

```bash
blender -b --disable-autoexec -t 2 --python-exit-code 1 \
  --python research/g1-bum07-manual-sculpt/tools/g1_tools.py -- audit \
  --candidate /absolute/path/artist-G1.blend \
  --notes /absolute/path/SCULPT-NOTES.json \
  --out research/g1-bum07-manual-sculpt/reviews/artist-v001-audit
```

Output phải là thư mục **mới** dưới reviews, không ghi đè. Chưa có notes thật hoặc không có Basis delta vượt 0.00001H: refuse, không tạo review. Ngưỡng này chỉ loại unchanged/nhiễu số học, **không là ngưỡng mỹ thuật**.

Có sculpt thực nhưng UV/keys/topology/setup sai: audit báo `NEEDS_MANUAL_TECHNICAL_REPAIR` và trả mã khác 0. Người sculpt sửa trên bản copy mới; Codex không xóa dữ liệu/tự chỉnh mặt để vượt kiểm tra. `READY_FOR_OWNER_REVIEW` chỉ đủ điều kiện kỹ thuật để xem xét, không phải PASS mỹ thuật.

Audit báo raw/evaluated geometry, finite/manifold/volume/tiny faces, tỷ lệ H, UV hash, layout/values/data-diffs của keys, camera/light/clay/world, refs và Basis delta. Không bao quát mọi self-intersection, chất lượng artistry hoặc deformation animation. Tỷ lệ lệch được báo để chủ dự án xem, không tự rescale về mốc.

## Render trước/sau — sau preflight

Dùng file/notes thực đã kiểm, output run mới khác audit:

```bash
blender -b --disable-autoexec -t 3 --python-exit-code 1 \
  --python research/g1-bum07-manual-sculpt/tools/g1_tools.py -- render-pair \
  --candidate /absolute/path/artist-G1.blend \
  --notes /absolute/path/SCULPT-NOTES.json \
  --out research/g1-bum07-manual-sculpt/reviews/artist-v001-render
```

Tool preflight cả hai file trước khi tạo ảnh. Camera, ánh sáng, clay, world, color management, render settings, Subsurf và transform phải giống baseline. Trong RAM chỉ đổi active camera, parent HUD, nhãn chữ và seed cố định; **không thay đầu hoặc save native**.

Xuất 0/45/90/180 cho before/after, metadata/PNG hash, kiểm fingerprint đầu trong mỗi render. Ảnh sau ghi MANUAL AFTER / NOT APPROVED. Không AI/retouch; render thành công không chứng minh 9/10.

**Positive path render-pair chưa chạy trong giai đoạn chuẩn bị**, vì chưa có manual file. Không sinh mesh hoặc notes giả để test. Khi có submission, phải kiểm PNG/metadata trực quan và báo lỗi nếu gặp; syntax/self-test/refusal không được gọi là đã thử render-after thành công.

## Khi nào có G1-after

Chỉ sau khi nhận file chỉnh thủ công thật, notes và audit xác nhận Basis đổi, Codex mới sao chép **nguyên byte candidate** thành `after/G1-after.blend` khi được giao đóng gói. SHA phải bằng file gửi; tên after không có nghĩa approved. Không copy working chưa sculpt thành after.

Báo cáo/checklist/ảnh review chỉ tạo lúc đó. Chủ dự án nghiệm thu silhouette riêng. Nếu artist vô tình đổi setup, trả ghi chú để sửa trong copy; không âm thầm sửa file gửi để tạo phép so thiếu minh bạch.

Trước commit kiểm git diff, chỉ add đúng nhánh G1. Incoming/reviews bị ignore có chủ đích; soát nội dung rồi add từng file cần thiết, không force-add hàng loạt. Không merge/chỉnh PR #2, main, Pages, Supabase hoặc nhân vật khác; không chuyển G2/G3/rig/GLB.
