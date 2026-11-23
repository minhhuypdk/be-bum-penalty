# G1-R — báo cáo kết quả thực nghiệm

## Kết luận và giới hạn nghiệm thu

**FAIL tổng thể G1-R sau một trial và một repair.** Có geometry mới và render thật; geometry/integrity PASS theo kiểm tra hiện có, nhưng profile còn vượt dung sai và hình dáng chưa tiến bộ rõ về mỹ thuật so G1-AI. Chủ dự án chưa nghiệm thu. Không gán9/10 hoặc dùng export thành công làm bằng chứng mỹ thuật.

Front tròn/đầy phần hàm hơn trial, cằm không được sửa triệt để ởprofile; chuyển tiếp má–hàm45° vẫn là các mảng lớn thiếu nét mềm trẻ em, vùng thấp mặt vẫn generic. Không có tóc/mắt hoàn thiện trong G1, nhưng cũng không dùng việc thiếu các chi tiết đó để miễn tiêu chí silhouette. Sọ/chẩm chưa đủ dữ liệu, không suy rằng regularization đã khôi phục đúng concept B.

## Input và cách fit thực sự

Donor chính xác là `research/g1-bum07-ai-sculpt/G1-AI-working.blend`, tức checkpoint donor P5.5/G1manual, Head Generic của Paul Kotelevets/CC0. Không dùng Scott/B1/sphere/ellipsoid. Xem provenance/license gốc tại P5.5; file nguồn không ghi đè. G1-AI được dùng để so sánh, không ghi đè bằng G1-R.

37 landmark G1-V được dùng làm hướng dẫn quan sát; chỉ các mốc liên quan contour/pose front và profile được chuyển sang input. F01–F05 hướng dẫn contour cằm/má/hàm; F09/F10/F11 làm eye/nose anchor trọng số thấp; P02–P05 hướng dẫn profile. Các mốc45°, back, tai, tóc, hidden không được dùng trong loss. Đây không phải 37constraint3D, không có phép triangulation giả.

Trace bổ sung gồm9điểm front và14điểm profile trong `data/contours.json`, nội suy thành40tiết diện mỗi view khi repair. Confidence front0.8/±7px, profile0.7/±8px là giả định đánh dấu thủ công; không phải xác suất thống kê. Không lấy tóc/tai làm contour da. Phần mũi/môi profile chỉ giữ trọng số0.25 để không sculpt chi tiết ngoài G1. Tâm mắt/nhô mũi chỉ là neo phụ, không tuyên bố tâm nhãn cầu đã được tái dựng.

Camera overlay là **weak perspective cố định**:265px/H, source frontcenterx505, profiledepthoriginx470, sourcey345→worldz4, yaw0/90, pitch/roll0. Tất cả camera variables khóa, không tối ưu/lách giới hạn. Đỉnh sọ dưới tóc giả định gần sourcey80; không dùng nó làm target. H là reference donor, không phải đo sọ thực từ ảnh. Calibration này có thể sai; không tuyên bố đã phục hồi lens hoặc pose ảnh AI. Camera render dùng nguyên bốn ORTHO P55, scale1.5H, clay/đèn/world/subdivision/render32samples/seed0 giữ nguyên. Hai hệ camera có chức năng riêng: fitting reprojection trong tọa độ source và render so sánh cố định, không giả overlay là ghép ảnh của cùng camera thực.

Solver local/global ARAP: SVD rotation mỗi vertex, sparse LSQR giải đồng thời coordinates, soft symmetry, hidden/ear anchors, visible contour/landmark constraints. Không có trường proportional Gaussian hoặc chỉ chỉnh vài đỉnh. Giai đoạn đầu dùng silhouette sign-change edges: **lỗi chọn cả cạnh hốc mắt bên trong**, residual lớn; đã lưu nguyên native/render/review trial. Repair duy nhất thay bằng section-envelope ở độ cao cố định, front chọn ngoài cùngx trong vùng da phía trước, profile chọn ytrước nhất gần midsagittal. Đây là xấp xỉ có mask, không phải segmentation ảnh hoặc silhouette raster chính xác.

ARAP/symmetry/anchor chống sụp và méo; repair thêm linearized globalvolume penalty + hard bound0.8–1.2 donor, edge-length ratio0.5–1.8 và line-search chống normal reversal/area nhỏ. Volume giữ gần đúng, **không bảo toàn tuyệt đối**. 24iteration cap là bước tối ưu nội bộ, không phải24vòng mỹ thuật. Chỉ hai native ứng viên: trial và repair. Các solve sensitivity là diagnostic không được chọn/đổi thành ứng viên khác.

## Residual cuối — tách cage và evaluated

| Dữ liệu / view | RMS | Max | Ý nghĩa |
|---|---:|---:|---|
| Cage repair / front40sample |1.50px|2.58px|Envelope cage; chưa qua Subsurf |
| Cage repair / profile40sample |6.15px|21.90px|Còn outlier, không PASS dung sai toàn contour |
| Evaluated Subsurf1 / front100sample |3.84px|5.34px|100%sample trong±7px |
| Evaluated Subsurf1 / profile100sample |8.46px|33.33px|75%sample trong±8px; **FAIL** |

Residual là sai khác ngang tại các độ cao cố định trên edge-section, không IoU hay full raster-silhouette distance. Không trộn cage residual với evaluated để chọn số nhỏ. Trial có RMSfront31.21/profile22.91px theo bộ extractor bị lỗi, vì vậy **không dùng hai con số trial này để chứng minh tỷ lệ cải thiện solver**. Overlay sau repair cho thấy trán/mũi/cằm còn lệch; không giấu phần không đạt bằng crop hoặc camera.

## Geometry / dữ liệu

- 318/318Basis vertices đổi từ donor, max0.087993H, mean0.027576H; so G1-AI318vertex đổi, max0.132297H. Có native và NumPycoordinates lưu riêng.
- 318vertices/316quads, UVhash/topologyhash giữ nguyên;2528triangles evaluated. Chín designkey ngoàiBasis byte-signature giữ nguyên và mọi value0; mix preset sau khi Basisđổi **NOT_TESTED**, không giả facialrig.
- Finite, manifold/tinyface audit đọc từ Blender; cage first-triangle orientation reversal0. Reopen finalnative xác nhận rawcoords đúng audit và kiểm normals trên evaluated triangles riêng.
- Volume ratio1.084823 (~+8.48%) so donor, nằm trong bound nhưng không coi thể tích hoàn toàn bất biến. Sọẩn/ears có softanchor, không hardlock tuyệt đối.
- BVH kiểm cage polygon và evaluated triangles, loại cặp sharedvertex: **không phát hiện cặp giao cắt mới** so donor. Đây là kiểm overlap với epsilon1e−7, không chứng minh collision hoàn hảo hoặc deformation khi rig. Xem rawpairs trong audit.
- Camera/light/clay/headmatrix/modifier giữ nguyên khi đọc lại native; chỉ title `G1-R REPAIR / NOT APPROVED` khác để không giả nguồn. PNG từ một model final duy nhất, không AI render, không retouch bề mặt. PNG donor/G1-AI là render lịch sử với hash nguồn ghi trong comparison-sources.json.

## Độ nhạy / tính thiếu xác định

Thử lại diagnostic từ cùng trial initialization và cùng iterationcap, không lưu thêm native để nghiệm thu:

- Weights theo dung sai0.75×/1.5×: projection45°delta tối đa1.61/2.51px.
- Prior chẩm±0.02H: projection45°delta tối đa3.18/8.25px. Đây là shiftprior của vùngẩn theo trụcY, không thay shape thành asset khác.
- Dịch contour visible theo band±7pxfront/±8pxprofile: projection45°delta tối đa9.70/5.58px, RMS3.36/2.05px. Band thay đổi pointdata thật, tách riêng testweight.

45°chỉ là projection diagnostic và render hold-out, **không dùng ảnh45°trong objective**. Các độ lệch cục bộ vượt band cho thấy prior và annotation vẫn ảnh hưởng đáng kể; chưa đủ cơ sở gọi reconstruction đáng tin cậy hoặc khớp duy nhất. Không suy thành độ nhạy full rendered silhouette hoặc kết quả iPhone.

## Dừng

Một trial + một repair đã hết phạm vi. FitprofileFAIL, mỹ thuật tự đánh giáFAIL/chưa tiến bộ rõ. Không chọn kết quả sensitivity để lách giới hạn, không chạy phương án2, không G2/G3. Cần chủ dự án xem ảnh và quyết định bước sau; không tạo thêm meshgeneric hoặc báo cáo thay cho geometry. Workspace và mọi history giữ nguyên; không yêu cầu thuê artist để kết thúc vòng này.
