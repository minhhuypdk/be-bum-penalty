# BUM 07 — G1 Manual Silhouette Sculpt Support

Baseline `aa3f95c` · Nhánh `research/g1-bum07-manual-sculpt` · Chuẩn bị ngày 23/11/2026 (Asia/Saigon).

**Đã chuẩn bị công cụ, CHƯA THỰC HIỆN SCULPT G1.** Chưa có file người sculpt gửi, chưa có G1-after, ảnh after hoặc nghiệm thu mỹ thuật. Concept duy nhất là B — Gió Sân Cỏ.

## Bàn giao

- [G1-working — mở và Save As để người sculpt làm việc](working/G1-working.blend).
- [G1-before — snapshot nguyên byte P5.5](checkpoints/G1-before.blend).
- [Hướng dẫn sculpt tay theo bảy vùng](MANUAL-SCULPT-GUIDE.md).
- [Cách gửi file và chạy audit/render khi có file thật](INTAKE.md).
- [Checklist chuẩn bị / nghiệm thu tương lai](CHECKLIST.md).
- [Mẫu notes JSON](templates/SCULPT-NOTES.template.json) và [mẫu ghi chú vùng chỉnh](templates/CHANGE-NOTES.template.md).
- [Công cụ Blender](tools/g1_tools.py), [hợp đồng đọc scene](tools/scene_contract.py), [kiểm thử công cụ trên baseline](evidence/preparation-test/preparation-test.json).

## Checkpoint hiện tại

| Checkpoint | Trạng thái | Ý nghĩa |
|---|---|---|
| checkpoints/G1-before.blend | Có, bất biến theo SHA | Nguyên byte P5.5, không phải hard link |
| working/G1-working.blend | Có, bản sao độc lập | Chỉ thêm hướng dẫn/metadata G1; chưa thay hình dáng đầu |
| after/G1-after.blend | **Không tồn tại** | Chỉ tạo khi có file đã sculpt thủ công thật; không tự xem là approved |
| reviews/ | Chỉ có README | Không báo cáo/ảnh review after giả |
| incoming/ | Chỉ có README | Chưa có submission; binary/notes tương lai mặc định gitignore |

Cage 318 đỉnh / 316 quad, UVMap, 10 key blocks, reference board, datums H và bốn camera ORTHO giữ nguyên từ P5.5. Nguồn Head Generic của Paul Kotelevets, CC0; [provenance/license gốc](../p55-bum07-sculpt-foundation/PROVENANCE.md). Working giữ UI P5.5 và thêm text `G1_HUMAN_SCULPT_GUIDE_VI` trong tab BUM07_README. Nhãn donor cũ chỉ provenance ban đầu, không chứng nhận G1.

Ảnh donor trước đã có tại [P5.5](../p55-bum07-sculpt-foundation/renders/). Không render thêm hoặc đặt chúng thành ảnh G1-after. Tất cả preset ở 0 / Basis active; không có thao tác chỉnh vertex, sculpt, xóa UV/keys, retopo hoặc fitting mặt tự động trong giai đoạn này.

## Công cụ kiểm tra và giới hạn

`g1_tools.py` chạy bằng Blender, autoexec tắt. Phần audit chỉ đọc candidate và ghi JSON; không save hoặc chỉnh candidate. Phần render chỉ đổi camera/HUD trong RAM sau preflight, giữ geometry và fixed setup. `prepare-working` là bước khởi tạo kỹ thuật đã chạy một lần, chỉ ghi working mới; nó từ chối ghi đè nếu file không còn là bản sao ban đầu.

Gate kiểm Basis delta thực, không dùng filehash khác làm bằng chứng sculpt. File chỉ đổi UI/metadata/preset/transform bị từ chối và không tạo review/render after. Notes người làm là bắt buộc, nhưng **geometry và notes không tự chứng minh tác giả thủ công hoặc chất lượng mỹ thuật**. G1 chỉ được chủ dự án nghiệm thu sau khi xem ảnh và ghi chú.

Giữ topology, UV và layout keys; không xóa dữ liệu để “pass”. Khi có thay đổi thật nhưng setup/geometry lỗi, audit báo cần sửa thủ công; renderer từ chối. Công cụ không tự rescale cho đủ H, không khôi phục camera/UV bằng cách sửa file gửi, không tự chuyển G2/G3.

**Đã kiểm:** syntax, mở cả hai file, inventory trước/working, bảo toàn dữ liệu/setup, từ chối bản working metadata-only và notes rỗng; không sinh file/ảnh after. **Chưa kiểm positive path** trên submission artist hoặc render-pair thực tế, vì chưa có file manual. Không tạo mesh giả để giả kiểm thử thành công.

Chạy lại self-test chuẩn bị vào thư mục mới (không đè evidence đã bàn giao):

```bash
blender -b --disable-autoexec -t 2 --python-exit-code 1 \
  --python research/g1-bum07-manual-sculpt/tools/g1_tools.py -- self-test \
  --out /tmp/g1-preparation-test-new
```

Self-test chỉ đọc baseline/working và từ chối unchanged như trên, **không phải audit hoặc nghiệm thu sculpt G1**. Sau khi người sculpt đã sửa working, không chạy self-test này để bắt working quay về baseline; dùng intake/audit dành cho submission thật.

`python3 research/g1-bum07-manual-sculpt/tools/verify-preparation.py` xác nhận checksum bộ chuẩn bị, không đánh giá sculpt.

## Quy tắc lưu phiên bản

Người sculpt Save As theo artist/ngày/v001, tăng version; không lưu đè before hoặc P5.5. Chuyển Object Mode trước Save/gửi. Giữ các snapshot gốc và notes thật; không đặt tên Approved khi chưa được duyệt. So trước/sau bằng chính bốn camera/đèn/clay, không đổi perspective/crop để che lỗi. Xem INTAKE.md cho lệnh có actual candidate/notes; đừng dùng template chưa điền làm submission.

## Điểm dừng

Dừng sau bộ công cụ để người sculpt thực hiện G1. Không tự sculpt, tạo ảnh AI, tuyên bố G1 đạt, chuyển G2/G3/rig/GLB/game, merge PR #2 hoặc sửa main/Pages/Supabase/ba nhân vật/lịch sử. Không có yêu cầu mua asset hoặc thuê artist trong giai đoạn này.
