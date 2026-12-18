# Phân tích 5 áp lực cạnh tranh Porter và xây dựng lợi thế bền vững (Moat)

> **Nhóm chuyên môn:** Chiến lược CEO, Quản trị & Khởi nghiệp | **Kho độc lập:** `vbc-official/ceo-competitive-moat-porter5` | **Giấy phép:** MIT

Đánh giá cấu trúc hấp dẫn của ngành theo mô hình 5 áp lực cạnh tranh của Michael Porter và thiết kế con hào kinh tế (Economic Moat) giúp doanh nghiệp bảo vệ biên lợi nhuận dài hạn trước sự sao chép của đối thủ.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Phân tích 5 áp lực cạnh tranh Porter và xây dựng lợi thế bền vững (Moat)** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp chuẩn bị gia nhập một thị trường mới hoặc đầu tư mở rộng công suất lớn.
- Biên lợi nhuận gộp đang bị xói mòn do cạnh tranh giảm giá gay gắt từ các đối thủ mới gia nhập.
- CEO cần trình bày luận điểm cạnh tranh dài hạn (Defensibility) với Hội đồng quản trị hoặc quỹ đầu tư.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ceo-competitive-moat-porter5` để thực hiện: Phân tích 5 áp lực cạnh tranh Porter và xây dựng lợi thế bền vững (Moat)."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Phân tích 5 áp lực cạnh tranh Porter và xây dựng lợi thế bền vững (Moat)."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Phân tích 5 áp lực cạnh tranh Porter và xây dựng lợi thế bền vững (Moat)."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Mô hình 5 áp lực cạnh tranh của Michael E. Porter (Porter's Five Forces).
- Khung phân tích Lợi thế cạnh tranh bền vững - Economic Moat (Morningstar / Hamilton Helmer 7 Powers).
- Phân tích chuỗi giá trị (Value Chain) và định vị chiến lược (Chi phí thấp nhất vs Khác biệt hóa).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Dữ liệu đối thủ cạnh tranh chính** | Top 3-5 đối thủ trực tiếp, thị phần ước tính, chiến lược giá và điểm mạnh/yếu. |
| **Cơ cấu khách hàng & Nhà cung cấp** | Mức độ tập trung của người mua, nhà cung cấp độc quyền và chi phí chuyển đổi. |
| **Báo cáo biên lợi nhuận ngành** | Biên lợi nhuận gộp, biên ròng của doanh nghiệp so với trung bình ngành. |
| **Tài sản vô hình & Lợi thế hiện có** | Bằng sáng chế, dữ liệu độc quyền, mạng lưới phân phối, thương hiệu hoặc hợp đồng dài hạn. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Dữ liệu đối thủ cạnh tranh chính": "<Top 3-5 đối thủ trực tiếp, thị phần ước tính, ch>",
  "Cơ cấu khách hàng & Nhà cung cấp": "<Mức độ tập trung của người mua, nhà cung cấp độc>",
  "Báo cáo biên lợi nhuận ngành": "<Biên lợi nhuận gộp, biên ròng của doanh nghiệp s>",
  "Tài sản vô hình & Lợi thế hiện có": "<Bằng sáng chế, dữ liệu độc quyền, mạng lưới phân>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Chấm điểm 5 áp lực cạnh tranh của ngành
  - Đánh giá từng áp lực trên thang điểm 1-5 (Thấp đến Rất cao): (1) Đối thủ hiện tại, (2) Nguy cơ gia nhập mới, (3) Quyền lực nhà cung cấp, (4) Quyền lực người mua, (5) Sản phẩm thay thế.
  - Xác định 2 áp lực lớn nhất đang trực tiếp đe dọa biên lợi nhuận của doanh nghiệp.

### Bước 2: Kiểm toán các nguồn Con hào kinh tế (Economic Moat)
  - Đối chiếu doanh nghiệp với 5 nguồn Moat cốt lõi: Chi phí chuyển đổi (Switching Costs), Hiệu ứng mạng (Network Effects), Tài sản vô hình (Thương hiệu/Bằng sáng chế/Giấy phép), Lợi thế quy mô/chi phí (Scale Economies) và Quy trình/Văn hóa độc đáo.
  - Phân biệt rõ đâu là lợi thế tạm thời (dễ bị sao chép trong 6-12 tháng như tính năng phần mềm, chạy ads) và đâu là Moat thực sự.

### Bước 3: Thiết kế chiến lược đào sâu Moat trong 12-36 tháng
  - Chọn 1-2 loại Moat phù hợp nhất với bản chất ngành để đầu tư có hệ thống (ví dụ: tích hợp sâu vào quy trình dữ liệu khách hàng để tăng Switching Cost, hoặc khóa nguồn cung chiến lược).
  - Loại bỏ các hoạt động tiêu tốn nguồn lực nhưng không góp phần củng cố Moat.

### Bước 4: Đánh giá tính bền vững trước đòn phản công của đối thủ
  - Thực hiện bài tập giả lập (War-gaming): nếu đối thủ lớn giảm giá 20% hoặc sao chép sản phẩm, khách hàng có bỏ đi không và công ty có trụ được không.
  - Xây dựng rào cản bổ sung về trải nghiệm dịch vụ hoặc hệ sinh thái sản phẩm đi kèm.

### Bước 5: Gắn chỉ số đo lường độ sâu Moat vào kế hoạch chiến lược
  - Thiết lập các KPI đo sức mạnh Moat như: Tỷ lệ giữ chân khách hàng ròng (NRR), Mức chênh lệch giá bán so với đối thủ, Chi phí chuyển đổi ước tính của khách hàng.
  - Rà soát lại bản đồ Porter 5 Forces định kỳ mỗi năm một lần.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Nguyên tắc 7 Powers: Một lợi thế cạnh tranh chỉ thực sự có giá trị nếu vừa mang lại Lợi ích kinh tế (Benefit) vừa tạo được Rào cản sao chép (Barrier) cho đối thủ.
- Bài kiểm tra Switching Cost: Nếu khách hàng chuyển sang dùng sản phẩm đối thủ mất ít hơn 1 tuần và không tốn chi phí dữ liệu/đào tạo, doanh nghiệp chưa có Switching Cost.
- Định vị kẹt giữa (Stuck in the Middle): Tuyệt đối tránh tình trạng giá không đủ rẻ để cạnh tranh chi phí, nhưng sản phẩm cũng không đủ khác biệt để bán giá cao.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Nhầm lẫn giữa 'sản phẩm tốt' hoặc 'đội ngũ chăm chỉ' với Con hào kinh tế bền vững (Moat).
- [!] Đánh giá quá thấp mối đe dọa từ sản phẩm thay thế gián tiếp (ví dụ giải pháp mới hoàn toàn thay đổi thói quen người dùng).
- [!] Tham gia cuộc chiến giảm giá khi không có lợi thế quy mô chi phí, dẫn đến tự hủy hoại biên lợi nhuận toàn ngành.

### Checklist đầu ra bắt buộc
- [ ] Báo cáo chấm điểm 5 áp lực cạnh tranh Porter kèm phân tích chi tiết.
- [ ] Bản đồ đánh giá hiện trạng Con hào kinh tế (Moat Audit) theo 5 trụ cột.
- [ ] Kế hoạch hành động 12-24 tháng nhằm xây dựng và đào sâu 1-2 Moat chủ lực.
- [ ] Bộ chỉ số theo dõi sức khỏe lợi thế cạnh tranh (NRR, Price Premium, Market Share).

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ceo-competitive-moat-porter5.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ceo-competitive-moat-porter5` (Windows) hoặc `~/.gemini/config/plugins/ceo-competitive-moat-porter5` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ceo-competitive-moat-porter5/` vào `.agents/skills/ceo-competitive-moat-porter5` hoặc `.claude/skills/ceo-competitive-moat-porter5`.

### Cấu trúc tệp trong Repository
```text
ceo-competitive-moat-porter5/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ceo-competitive-moat-porter5/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
