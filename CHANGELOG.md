# Nhật ký cập nhật

## 2026-12-02
- Nạp toàn văn QCVN 01:2026/BXD (ban hành kèm Thông tư 46/2026/TT-BXD, thay QCVN 01:2021/BXD) vào khung Hỏi Claude của bản chính: văn bản cắt thành 152 đoạn theo mục (hằng số QC01, đặt trong khối "ask Claude" nên không vào bản công khai). Mỗi câu hỏi tự chọn các đoạn liên quan (tối đa khoảng 26.000 ký tự) kèm mục lục; Claude dẫn số mục, số bảng và nhắc mốc hiệu lực 01/01/2027, quy định chuyển tiếp mục 5.4. Nguồn: bản PDF Duke cung cấp. Script cắt đoạn: tools/chunk_qcvn01.py.
- Thêm câu hỏi gợi ý về mật độ xây dựng theo QCVN 01:2026.
- Sửa: câu hỏi dùng thuật ngữ tiếng Anh hoặc viết tắt (GFA, FAR, BCR, setback…) không tìm ra đoạn nào. Thêm bảng quy đổi thuật ngữ; tách phần giải thích từ ngữ 1.4 thành từng thuật ngữ (1.4.1–1.4.33); khi từ khóa khớp yếu, Claude tự chọn đoạn cần đọc từ danh sách mục; câu hỏi nối tiếp lấy thêm ngữ cảnh câu trước; cuối câu trả lời ghi các mục QCVN 01 đã đọc.

## 2026-12-01 (rà soát hằng tháng)
- Thêm Luật Phát triển đô thị 18/2026/QH16 (thông qua 24/8/2026, hiệu lực 01/10/2026): cơ chế đặc thù cho TP.HCM, định nghĩa và cơ chế riêng cho TOD. Thêm mục LAW.ptdt và bước riêng "Phát triển đô thị theo định hướng giao thông công cộng (TOD)" sau bước 2 của loại Quy hoạch, khu đô thị. Nguồn: https://english.luatvietnam.vn/law-on-urban-development-dated-august-24-2026-of-the-national-assembly-no-18-2026-qh16-446150-doc1.html ; https://congly.vn/luat-phat-trien-do-thi-co-hieu-luc-tp-hcm-mo-duong-bang-tang-toc-541482.html
- Luật sửa đổi Luật Quản lý, sử dụng vũ khí... và Luật PCCC và CNCH: Quốc hội thông qua 20/11/2026, hiệu lực 01/03/2027, chưa công bố số hiệu; bỏ thủ tục kiểm tra công tác nghiệm thu PCCC, chủ đầu tư tự nghiệm thu. Đổi LAW.pccc sang "chg", cập nhật bước 8 và khung bộ văn bản PCCC. Nguồn: https://nhandan.vn/bo-thu-tuc-kiem-tra-cong-tac-nghiem-thu-ve-phong-chay-chua-chay-post1004292.html ; https://daibieunhandan.vn/quoc-hoi-thong-qua-4-luat-ve-an-ninh-phong-chay-chua-chay-cuu-nan-cuu-ho-dinh-danh-va-xac-thuc-dien-tu-10444344.html
- Luật sửa đổi, bổ sung một số điều của Luật Đầu tư: cổng văn bản Chính phủ ghi Luật 24/2026/QH16, hiệu lực 01/03/2027; báo chí ghi thông qua 20/11/2026, hiệu lực 31/3/2027. Chưa khớp, đánh dấu LAW.dt "chg" kèm ghi chú. Nguồn: https://vanban.chinhphu.vn/?pageid=27160&docid=219356&classid=1&orggroupid=1 ; https://www.vietnamplus.vn/tao-co-che-phan-ung-nhanh-va-linh-hoat-trong-thu-hut-dau-tu-post1149666.vnp
- Luật Nhà ở, KDBĐS, Đất đai, sửa Luật BVMT, Luật Du lịch (thông qua 21/11/2026): vẫn chưa công bố số hiệu, giữ nguyên.
- QCVN 06: văn bản hợp nhất 92/2026/VBHN-TT-BXD (28/9/2026) chỉ gồm QCVN 06:2022/BXD và Sửa đổi 1:2023; chưa có sửa đổi mới ban hành.
- Cập nhật đoạn tóm tắt ở mục Văn bản.

## 2026-11-24 (rà soát hằng tháng, sau bế mạc Kỳ họp thứ 2 Quốc hội khóa XVI ngày 21/11/2026)
Các luật dưới đây đã được Quốc hội thông qua nhưng chưa công bố số hiệu; giữ tình trạng "Đang sửa đổi" và ghi chú, chưa thay nội dung đang hiệu lực.
- Luật Nhà ở (sửa đổi): hiệu lực 01/07/2027; tỷ lệ đất ở dành cho nhà ở cho thuê, nhà ở xã hội do Chính phủ quy định. Cập nhật LAW.no, bước NOXH của Chung cư. Nguồn: https://luatvietnam.vn/tin-van-ban-moi/da-thong-qua-luat-nha-o-sua-doi-hieu-luc-tu-01-7-2027-186-116028-article.html
- Luật Kinh doanh bất động sản (sửa đổi): hiệu lực 01/07/2027; đặt cọc ≤5%, thanh toán lần đầu ≤30%, trước bàn giao ≤70%, vốn chủ sở hữu 20%/15%. Cập nhật LAW.kd, bước bán nhà hình thành trong tương lai của Chung cư. Nguồn: https://luatvietnam.vn/tin-van-ban-moi/sang-21-11-quoc-hoi-thong-qua-luat-kinh-doanh-bat-dong-san-sua-doi-186-116027-article.html
- Luật Đất đai (sửa đổi): hiệu lực 01/07/2027 (trừ khoản 4, 5 Điều 109); giá đất áp dụng từ 01/01/2028. Cập nhật LAW.dd, bước 3. Nguồn: https://www.vietnamplus.vn/quoc-hoi-chinh-thuc-thong-qua-luat-dat-dai-sua-doi-voi-nhieu-diem-moi-post1149780.vnp
- Luật sửa đổi, bổ sung một số điều của Luật BVMT: hiệu lực 01/03/2027 (trừ khoản 2 Điều 3); cắt giảm đối tượng ĐTM, giấy phép môi trường. Cập nhật LAW.bvmt, bước 4. Nguồn: https://baoxaydung.vn/cat-giam-nhieu-doi-tuong-phai-thuc-hien-danh-gia-tac-dong-moi-truong-tang-hau-kiem-192261121111249053.htm ; https://daibieunhandan.vn/quoc-hoi-thong-qua-luat-tai-nguyen-moi-truong-bien-va-hai-dao-sua-doi-luat-sua-doi-bo-sung-mot-so-dieu-cua-luat-bao-ve-moi-truong-luat-dat-dai-sua-doi-10444409.html
- Luật sửa đổi 7 luật văn hóa, thể thao, du lịch (có Luật Du lịch): hiệu lực 01/03/2027; Nghị quyết cơ chế đặc thù phát triển du lịch hiệu lực 01/01/2027–31/12/2036. Cập nhật LAW.dl, bước xếp hạng sao của Khách sạn. Nguồn: https://congthuong.vn/quoc-hoi-thong-qua-luat-sua-doi-7-luat-ve-van-hoa-the-thao-du-lich-482131.html ; https://daibieunhandan.vn/quoc-hoi-thong-qua-co-che-dac-thu-phat-trien-du-lich-va-luat-sua-7-luat-linh-vuc-van-hoa-10444430.html
- Cập nhật đoạn tóm tắt ở mục Văn bản.

## 2026-11-24
- Thêm mục Tính nhanh: dân số nhà chung cư (TP.HCM QĐ 32/2025/QĐ-UBND; Hà Nội QĐ 34/2024/QĐ-UBND) và chỗ đỗ xe (QCVN 04:2021/BXD mục 2.2.17; QCVN 01:2021/BXD Bảng 2.18, 2.19).
- Ghi nhận QCVN 01:2026/BXD (Thông tư 46/2026/TT-BXD ngày 30/6/2026, hiệu lực 01/01/2027) thay thế QCVN 01:2021/BXD.
- Ghi nhận Sửa đổi 01:2026 QCVN 04:2021/BXD (Thông tư 31/2026/TT-BXD, hiệu lực 15/12/2026): bổ sung chỗ để xe điện, khu vực đổi pin.
- Ghi nhận Luật 19/2026/QH16 sửa đổi Luật Kiến trúc, hiệu lực 01/03/2027.
- Đổi font sang Be Vietnam Pro.

## 2026-11
- Phát hành bản công khai đầu tiên: vòng đời pháp lý cho 5 loại dự án, cây quyết định, trích yếu văn bản, PCCC, quy trình làm việc với operator.
- Căn cứ chính: Luật Xây dựng 135/2025/QH15, NĐ 217/2026/NĐ-CP, Luật Đầu tư 143/2025/QH15, Luật Quy hoạch đô thị và nông thôn 47/2024/QH15, Luật PCCC và CNCH 55/2024/QH15, QCVN 06:2022/BXD kèm Sửa đổi 1:2023.
