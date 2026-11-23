# BUM 07 — P5.5 Head Generic Sculpt Foundation

Baseline `2f96d88` · Nhánh `research/p55-bum07-sculpt-foundation` · Bàn giao23/11/2026 (Asia/Saigon).

**Workspace kỹ thuật đã chuẩn bị; chưa sculpt ngoại hình BUM.** Đầu xám trong render là donor Basis, không phải nhân vật BUM07 được nghiệm thu. Concept vẫn là B — Gió Sân Cỏ; không mở lại A/C.

## File và ảnh để kiểm tra

- [Blender workspace P5.5](bum07-p55-sculpt-workspace.blend), ảnh/font và hướng dẫn đóng gói, không cần add-on.
- [Snapshot đúng donor object, giữ nguyên data gốc](donor/head-generic-source-snapshot.blend).
- Render donor thật: [0°](renders/donor-front-000.png), [45°](renders/donor-three-quarter-045.png), [90°](renders/donor-profile-090.png), [180°](renders/donor-back-180.png).
- [Hướng dẫn sử dụng và sculpt thủ công G1/G2/G3](SCULPT-GUIDE.vi.md).
- [Provenance/license và phép đo](PROVENANCE.md), [checklist](CHECKLIST.md).
- Kiểm tra GUI: [workspace sculpt](evidence/gui/workspace-sculpt.png), [reference board](evidence/gui/reference-board.png). Đây là screenshot Blender thật, không render BUM mới; ảnh màu là tham chiếu lịch sử AI/Blender có nhãn.

## Mở nhanh trong Blender

Dùng Blender4.3.2 hoặc tương thích, Auto Run Python Scripts tắt. File mở ở tab **BUM07_SCULPT**: reference bên trái, cage bên phải, shape keys trong Object Data. Tab **BUM07_REFERENCE_BOARD** chứa7ảnh đóng gói; **BUM07_README** chứa hướng dẫn, gồm text tiếng Việt `02_HUONG_DAN_SCULPT_VI`.

Một mesh đầu làm việc,318đỉnh/316quad, UVMap và10key blocks nguyên donor; mọi preset value0. Collection G2/G3/Approved Checkpoints đang **trống**, ghi rõ chưa làm/chưa được duyệt. Không có tóc, eyeballs riêng, facial rig, animation hoặc GLB.

+Z lên, mặt−Y, +X trái giải phẫu. Uniform transform chuẩn hóa evaluated donor neutral ở Subsurf1 thành1H, cằmZ4/đỉnh sọZ5. Scene không gán đơn vị mét. Camera ORTHO thật ở0/45/90/180, scale1.5H, target(0,0,4.5). Thước render là overlay camera-local đã đo đúng1H; datums world có trong native. **Chưa có cơ thể để xác nhận toàn thân5H.**

## Đã kiểm chứng

- ZIP tải lại từ Blender chính thức khớp SHA P5.4; object metadata Paul Kotelevets/CC0.
- Signature từng coordinate cage, polygon, UV và mọi key block giống donor; không áp preset, không sculpt.
- Mở lại cả native/snapshot và vào–ra Edit Mode không thay data; file không thiếu ảnh/font ngoài.
- Blender GUI thật đã kiểm layout và reference board trên Xvfb tạm, không phải shared desktop/iPhone test. Screenshot không retouch.
- Bốn PNG1200×1600 từ cùng donor, CyclesCPU32samples, không AI/postprocess. Fingerprint đầu giữ nguyên, chỉ camera và HUD đổi. Flat/faceted shading là donor trình bày kỹ thuật, không cải thiện mỹ thuật.

Đọc JSON trong `evidence/` cho số liệu và giới hạn; PASS kỹ thuật không thay nghiệm thu mỹ thuật hoặc chứng minh người sculpt sẽ đạt9/10. Chưa test brush bằng thao tác sculpt, retopo/deformation, Blink/Smile, GLB/browser/iPhone/FPS.

## Giữ nguồn và phục hồi

Archive bundle gốc giữ riêng ngoài git ở `/workspace/bum07-source-archives/human-base-meshes-bundle-v1.4.1.zip`, SHA trong provenance. Native bundle gốc cũng giữ ở cache cạnh đó; không save vào file này. Snapshot phân phối trong dossier chỉ gồm đúng object Head Generic và notices cần thiết, **không phải bản sao nguyên byte cả bundle**. Dữ liệu mesh/UV/keys/object transform gốc của snapshot được kiểm riêng.

R và mọi bản lịch sử không thay đổi. Muốn sculpt sau này phải có người thực hiện và được cho phép, Save As working copy mới; không ghi đè P5.5/snapshot/R. Chưa có checkpoint G1/G2/G3 được nghiệm thu.

## Tái kiểm tra

Từ root repo, audit chỉ đọc và render donor:

```bash
blender -b --disable-autoexec -t 3 --python-exit-code 1 --python research/p55-bum07-sculpt-foundation/scripts/audit-workspace.py
blender -b --disable-autoexec -t 3 --python-exit-code 1 --python research/p55-bum07-sculpt-foundation/scripts/render-checks.py
python3 research/p55-bum07-sculpt-foundation/scripts/verify-dossier.py
```

`build-workspace.py` là script tạo scene kỹ thuật từ archive đúng hash; `finalize-ui.py` chạy trong Blender GUI để bố trí editor và đóng gói hướng dẫn; `finalize-guide-margin.py` đặt thước ở lề, tránh chồng silhouette profile. Không gọi sculpt/fit mặt. Chỉ tái lập trong **bản sao thư mục** vì chúng ghi lại output P5.5; đừng chạy lên bộ đã bàn giao để mất checksum/đối chứng. Script dùng đường dẫn cache môi trường, máy khác cần điều chỉnh trên bản sao. Render không save native; nếu manual đổi active camera cần căn HUD như hướng dẫn.

## Điểm dừng và bảo vệ

Không mua/thuê artist, không sculpt sản xuất, không tóc hoàn thiện/rig/animation/GLB/integration. Không sửa main, Pages, Supabase, PR#2Draft, ba nhân vật khác hoặc lịch sử. Chỉ push hồ sơ nhánh này và **dừng tại P5.5**.
