# Checklist feasibility và cổng dừng reconstruction

## G1-V đã thực hiện

- PASS: xem P5.1B và bốn góc P5.2R, đọc consistency report và proportions gốc.
- PASS: 37 landmark annotation có tọa độ ảnh gốc, loại evidence, sai số đề xuất; không gọi là 3D ground truth.
- PASS: tỷ lệ front đo từ annotation; tách giá trị thiết kế H khỏi pixel đo ảnh.
- PASS: phân biệt contour thật, điểm trên bề mặt, tóc và tọa độ sọ ước lượng.
- PASS: đề xuất đúng hai phương án khác nhau (cage optimization / section-surface construction).
- NOT_TESTED: pose calibration, contour tracing đầy đủ, solver convergence, lỗi reprojection và render reconstruction.
- NOT_PROVEN: khả năng đạt ngoại hình đẹp hơn G1-AI. Không tự PASS mỹ thuật, không chấm9/10.
- PASS phạm vi: chỉ ảnh annotation/dữ liệu/hồ sơ/script2D; không tạo/sửa model hoặc vòng sculpt thứ3.

## Tiêu chí thử nghiệm nếu sau này được duyệt

1. Trước dựng: cố định tập contour visible và dung sai, camera model/bounds, tập45°hold-out, checkpoint donor/G1-AI, một phương án đã chọn. Không giảm dung sai sau để hợp thức kết quả.
2. Chỉ cho phép một phép thử phương pháp đã duyệt và một lượt sửa có mục tiêu được chỉ rõ bằng residual/render; không tự mở chuỗi nhánh mới hoặc đổi concept.
3. Technical gate: finite geometry, không face flip/collapse hoặc self-intersection mới; camera bounded/frozen khi so sánh; report raw contour/landmark residual theo từng view, không chỉ một loss tổng. Đường contour quan sát trong band dung sai; điểmẩn không tính như chứng cứ PASS. Không dùng shader/tóc để che lỗi.
4. Hold-out: 45° phải có đường má–hàm liên tục, cằm không nhô mấu, sọ không bị bóp; giảm lỗi front/profile nhưng làm45°xấu hơn là FAIL. So render cùng clay/scale/camera, thêm overlay thay vì chỉ crop đẹp.
5. Sensitivity: đổi mốc trong dung sai và một prior chẩm hợp lý; nếu silhouette45°thay đổi lớn hơn band contour dù front/profile vẫn fit, báo underconstrained, không coi đầu được tái dựng đáng tin cậy.
6. Cổng mỹ thuật riêng: đối chiếu B/P5.2R và G1-AI, nhận diện oval trẻ em và độ mềm má–hàm phải tiến bộ rõ ởfront/45/profile, không trưởng thành hóa. Chủ dự án quyết định nghiệm thu; residual tốt không thay đánh giá hình ảnh.
7. DỪNG/FAIL nếu solver chỉ hội tụ bằng camera ngoài bounds, geometry hỏng, ép sọ vào envelope tóc, che chin bằng góc quay, hoặc sau phép thử/lượt sửa vẫn generic/không tiến bộ rõ. Báo dữ liệu thiếu, không tạo một mesh generic rồi đổi tên thành tiến bộ.
8. Nếu cần thêm thông tin: đề nghị duyệt đường cong sọ trần và profile cằm/forehead hoặc bản vẽsection có mốc trước thử tiếp. Đây là lựa chọn thiết kế mới được ghi rõ, không giả rằng trích từ ảnh hiện có, không yêu cầu bắt buộc phải thuê artist.

**Trạng thái hiện tại: STOP G1-V. Chưa thực hiện bất kỳ bước reconstruction nào trong checklist tương lai. Không G2/G3, rig, GLB hoặc game.**
