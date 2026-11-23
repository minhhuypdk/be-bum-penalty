# G1-R — checklist nghiệm thu tách riêng

| Kiểm tra | Kết quả | Bằng chứng / giới hạn |
|---|---|---|
| Geometry thực sự thay đổi | PASS |318Basis vertices, native-readback và delta-summary |
| Geometry finite / face collapse | PASS scoped |Blender raw audit; evaluated tinytriangle0 |
| Normal reversal | PASS scoped |Cage0; evaluated triangle0 so donor |
| Không self-intersection mới được phát hiện | PASS scoped |Cage + evaluatedBVH; không phải exact collision proof |
| Topology / UV | PASS |318đỉnh/316quad; hash giữ nguyên |
| Shape keys | PASS integrity |9key ngoàiBasis giữ coords, allvalue0; mixkeyNOT_TESTED |
| Camera / material / lighting | PASS |Native-readback; chỉ captiontitle khác |
| Contour da / mốc bị che | PASS phạm vi dữ liệu |Không fit tóc/tai/hidden/ảnh45°; forehead bị che dùngprior |
| Residualfront evaluated | PASS theo bandđãđặt |100/100sample trong±7px, RMS3.84px |
| Residualprofile evaluated | **FAIL** |75/100sample trong±8px, max33.33px |
| Volume | PASS theo bound, không exact |+8.48%; bound±20% |
| Sensitivitylandmark / priorchẩm | ĐÃ CHẠY, chưa chứng minh ổn định |Projection45°max9.70px theo landmarkband,8.25px theo prior |
| Ovaltrẻem/front | CHƯA ĐẠT MỸ THUẬT |Hàm đầy hơn nhưng vẫn generic |
| Cằm/profile | **FAIL mục tiêu hình dáng** |Transition chưa tự nhiên; overlay cònlệch |
| Hold-out45° | CHƯA ĐẠT MỸ THUẬT |Không fit trực tiếp; má–hàm chưa mềm/nét trẻem đủrõ |
| Chủ dự án nghiệm thu | PENDING |Codex không tựPASSmỹthuật |
| Giới hạn vòng | PASS |1trial+1repair; sensitivity không chọn thànhcandidate |
| Dừng | PASS |Không phươngán2/G2/G3/rig/GLB/game |

**Kết luận tổng thể FAIL G1-R.** Geometry integrity PASS không thay thế độ khớp contour hay đánh giá mỹ thuật. Toàn bộ file và render vẫn bàn giao để kiểm tra.
