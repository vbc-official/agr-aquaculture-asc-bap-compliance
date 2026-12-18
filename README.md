# Tuân thủ tiêu chuẩn nuôi trồng thủy sản bền vững ASC / BAP

> **Nhóm chuyên môn:** Nông nghiệp, OCOP, HTX & ESG Xanh | **Kho độc lập:** `vbc-official/agr-aquaculture-asc-bap-compliance` | **Giấy phép:** MIT

Hướng dẫn chuẩn bị hồ sơ môi trường, kiểm soát nguồn giống, thức ăn, kháng sinh, an toàn xã hội và truy xuất nguồn gốc để đạt chứng nhận nuôi trồng thủy sản có trách nhiệm quốc tế ASC (Aquaculture Stewardship Council) và BAP (Best Aquaculture Practices).

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Tuân thủ tiêu chuẩn nuôi trồng thủy sản bền vững ASC / BAP** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Trang trại hoặc hợp tác xã nuôi tôm (tôm sú, tôm thẻ chân trắng), cá tra, nghêu/nhuyễn thể cần đạt chứng nhận ASC hoặc BAP để xuất khẩu sang EU, Mỹ, Nhật.
- Doanh nghiệp chế biến thủy sản muốn hoàn thiện chuỗi 4 sao BAP (Nhà máy chế biến - Trang trại - Trại giống - Nhà máy thức ăn).
- Cần chuẩn hóa nhật ký ao nuôi, quản lý bùn thải, nước thải và loại bỏ hoàn toàn kháng sinh cấm.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `agr-aquaculture-asc-bap-compliance` để thực hiện: Tuân thủ tiêu chuẩn nuôi trồng thủy sản bền vững ASC / BAP."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Tuân thủ tiêu chuẩn nuôi trồng thủy sản bền vững ASC / BAP."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Tuân thủ tiêu chuẩn nuôi trồng thủy sản bền vững ASC / BAP."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Bộ tiêu chuẩn ASC (ASC Shrimp Standard, ASC Pangasius Standard...) về nuôi trồng thủy sản có trách nhiệm (7 nguyên tắc cốt lõi về pháp lý, môi trường, đa dạng sinh học, nguồn nước, giống/thức ăn, sức khỏe vật nuôi và trách nhiệm xã hội).
- Bộ tiêu chuẩn BAP (Best Aquaculture Practices) của Global Seafood Alliance (GSA) cho Trang trại nuôi trồng thủy sản (Farm Standard).
- Luật Thủy sản 2017, Nghị định 26/2019/NĐ-CP và các quy định về điều kiện cơ sở nuôi trồng thủy sản, quản lý kháng sinh cấm trong thủy sản của Bộ NN&PTNT.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin vùng nuôi & pháp lý** | Giấy chứng nhận quyền sử dụng đất/mặt nước, Giấy xác nhận đăng ký nuôi trồng thủy sản (đối tượng chủ lực), đánh giá tác động môi trường (ĐTM/Giấy phép MT). |
| **Hồ sơ con giống & thức ăn** | Chứng từ kiểm dịch giống, thông tin nguồn gốc thức ăn (chứng nhận bền vững đối với bột cá/dầu cá, FCR). |
| **Nhật ký ao nuôi & quan trắc nước** | Số liệu theo dõi pH, DO, độ mặn, NH3/NO2, lượng thức ăn hàng ngày và nhật ký sử dụng chế phẩm sinh học. |
| **Hồ sơ lao động & cộng đồng** | Hợp đồng lao động, bảng lương, độ tuổi lao động, bảo hiểm, hồ sơ tham vấn cộng đồng xung quanh vùng nuôi. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin vùng nuôi & pháp lý": "<Giấy chứng nhận quyền sử dụng đất/mặt nước, Giấy>",
  "Hồ sơ con giống & thức ăn": "<Chứng từ kiểm dịch giống, thông tin nguồn gốc th>",
  "Nhật ký ao nuôi & quan trắc nước": "<Số liệu theo dõi pH, DO, độ mặn, NH3/NO2, lượng >",
  "Hồ sơ lao động & cộng đồng": "<Hợp đồng lao động, bảng lương, độ tuổi lao động,>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra điều kiện pháp lý đất đai và đa dạng sinh học (Rừng ngập mặn)
  - Xác minh vùng nuôi không nằm trong khu vực rừng ngập mặn nguyên sinh hoặc khu bảo tồn bị phá hủy sau mốc thời gian quy định của ASC (thường mốc năm 1999 hoặc 2008 tùy tiêu chuẩn).
  - Hoàn thiện đầy đủ Giấy phép nuôi trồng thủy sản, hồ sơ môi trường và sơ đồ mặt bằng ao nuôi, ao lắng, ao xử lý nước thải.

### Bước 2: Kiểm soát nguồn giống, thức ăn (FFDR/FCR) và tuyệt đối cấm kháng sinh
  - Chỉ nhập giống từ cơ sở đạt chuẩn, có giấy kiểm dịch và truy xuất được nguồn bố mẹ; sử dụng thức ăn từ nhà máy có chứng nhận bền vững để đáp ứng chỉ số phụ thuộc bột cá (FFDR).
  - Loại bỏ 100% các loại kháng sinh nằm trong danh mục cấm và hạn chế tối đa kháng sinh dùng cho người (theo phân loại WHO) trong toàn bộ chu kỳ nuôi.

### Bước 3: Quản lý chất lượng nước thải, bùn đáy ao và sinh thái vùng nuôi
  - Thiết kế ao chứa bùn và ao xử lý nước thải sinh học trước khi xả ra nguồn tiếp nhận; thực hiện quan trắc định kỳ các chỉ tiêu TSS, BOD5, tổng Nitơ, tổng Phốt pho.
  - Lắp đặt lưới chắn chim/động vật hoang dã an toàn (không dùng bẫy gây chết động vật) và lưới chắn thất thoát vật nuôi ra môi trường tự nhiên.

### Bước 4: Thực thi trách nhiệm xã hội và đối thoại cộng đồng
  - Đảm bảo không sử dụng lao động trẻ em, lao động cưỡng bức; trả lương tối thiểu vùng, đóng BHXH và trang bị đầy đủ bảo hộ lao động, áo phao.
  - Tổ chức họp tham vấn định kỳ với cộng đồng dân cư địa phương để giải quyết các phản ánh về nguồn nước, tiếng ồn hoặc đường đi lại.

### Bước 5: Đánh giá nội bộ và tiếp đoàn kiểm định ASC / BAP
  - Tổng hợp hồ sơ truy xuất nguồn gốc từng ao nuôi (Mass Balance), kiểm tra chéo hóa đơn thức ăn với sản lượng thu hoạch.
  - Làm việc với Tổ chức chứng nhận quốc tế (CB), công bố báo cáo đánh giá công khai (đối với ASC) và khắc phục các điểm không phù hợp.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Hệ số chuyển đổi thức ăn (FCR - Feed Conversion Ratio) = Tổng lượng thức ăn sử dụng (kg) / Tổng sinh khối thủy sản thu hoạch tăng thêm (kg). ASC quy định ngưỡng trần FCR và FFDR chặt chẽ theo từng loài.
- Quy tắc không kháng sinh của ASC: Bất kỳ ao nuôi nào sử dụng kháng sinh bị cấm hoặc dùng kháng sinh điều trị vượt ngưỡng quy định sẽ không đủ điều kiện bán sản phẩm mang nhãn ASC.
- Tỷ lệ diện tích ao xử lý nước thải/ao chứa bùn: Thường phải đảm bảo tỷ lệ phù hợp (ví dụ >= 15% tổng diện tích vùng nuôi đối với nuôi thâm canh) để đạt chuẩn xả thải.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Xả trực tiếp bùn đáy ao sau thu hoạch ra sông rạch tự nhiên mà không qua ao lắng/xử lý bùn, vi phạm nghiêm trọng tiêu chí môi trường của ASC/BAP.
- [!] Sử dụng thuốc thú y thủy sản không rõ thành phần hoặc chứa hoạt chất kháng sinh cấm (như Chloramphenicol, Nitrofurans, Enrofloxacin) gây nhiễm mẫu.
- [!] Thiếu hồ sơ chứng minh nguồn gốc con giống và thiếu bằng chứng tham vấn cộng đồng dân cư xung quanh vùng nuôi.

### Checklist đầu ra bắt buộc
- [ ] Bảng tự đánh giá tuân thủ 7 nguyên tắc ASC hoặc tiêu chuẩn BAP Farm Standard
- [ ] Sơ đồ quy hoạch ao nuôi - ao lắng - ao xử lý bùn/nước thải đạt chuẩn xả thải
- [ ] Bộ mẫu Nhật ký ao nuôi, theo dõi FCR, quan trắc nước và kiểm soát kháng sinh
- [ ] Checklist hồ sơ nhân sự, an toàn lao động và biên bản tham vấn cộng đồng

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/agr-aquaculture-asc-bap-compliance.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\agr-aquaculture-asc-bap-compliance` (Windows) hoặc `~/.gemini/config/plugins/agr-aquaculture-asc-bap-compliance` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/agr-aquaculture-asc-bap-compliance/` vào `.agents/skills/agr-aquaculture-asc-bap-compliance` hoặc `.claude/skills/agr-aquaculture-asc-bap-compliance`.

### Cấu trúc tệp trong Repository
```text
agr-aquaculture-asc-bap-compliance/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/agr-aquaculture-asc-bap-compliance/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
