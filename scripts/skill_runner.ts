import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
  "id": "486",
  "slug": "ceo-competitive-moat-porter5",
  "title": "Phân tích 5 áp lực cạnh tranh Porter và xây dựng lợi thế bền vững (Moat)",
  "description": "Đánh giá cấu trúc hấp dẫn của ngành theo mô hình 5 áp lực cạnh tranh của Michael Porter và thiết kế con hào kinh tế (Economic Moat) giúp doanh nghiệp bảo vệ biên lợi nhuận dài hạn trước sự sao chép của đối thủ.",
  "category": "Chiến lược CEO, Quản trị & Khởi nghiệp",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Dữ liệu đối thủ cạnh tranh chính",
      "detail": "Top 3-5 đối thủ trực tiếp, thị phần ước tính, chiến lược giá và điểm mạnh/yếu."
    },
    {
      "field": "Cơ cấu khách hàng & Nhà cung cấp",
      "detail": "Mức độ tập trung của người mua, nhà cung cấp độc quyền và chi phí chuyển đổi."
    },
    {
      "field": "Báo cáo biên lợi nhuận ngành",
      "detail": "Biên lợi nhuận gộp, biên ròng của doanh nghiệp so với trung bình ngành."
    },
    {
      "field": "Tài sản vô hình & Lợi thế hiện có",
      "detail": "Bằng sáng chế, dữ liệu độc quyền, mạng lưới phân phối, thương hiệu hoặc hợp đồng dài hạn."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Chấm điểm 5 áp lực cạnh tranh của ngành",
      "actions": [
        "Đánh giá từng áp lực trên thang điểm 1-5 (Thấp đến Rất cao): (1) Đối thủ hiện tại, (2) Nguy cơ gia nhập mới, (3) Quyền lực nhà cung cấp, (4) Quyền lực người mua, (5) Sản phẩm thay thế.",
        "Xác định 2 áp lực lớn nhất đang trực tiếp đe dọa biên lợi nhuận của doanh nghiệp."
      ]
    },
    {
      "stepTitle": "Kiểm toán các nguồn Con hào kinh tế (Economic Moat)",
      "actions": [
        "Đối chiếu doanh nghiệp với 5 nguồn Moat cốt lõi: Chi phí chuyển đổi (Switching Costs), Hiệu ứng mạng (Network Effects), Tài sản vô hình (Thương hiệu/Bằng sáng chế/Giấy phép), Lợi thế quy mô/chi phí (Scale Economies) và Quy trình/Văn hóa độc đáo.",
        "Phân biệt rõ đâu là lợi thế tạm thời (dễ bị sao chép trong 6-12 tháng như tính năng phần mềm, chạy ads) và đâu là Moat thực sự."
      ]
    },
    {
      "stepTitle": "Thiết kế chiến lược đào sâu Moat trong 12-36 tháng",
      "actions": [
        "Chọn 1-2 loại Moat phù hợp nhất với bản chất ngành để đầu tư có hệ thống (ví dụ: tích hợp sâu vào quy trình dữ liệu khách hàng để tăng Switching Cost, hoặc khóa nguồn cung chiến lược).",
        "Loại bỏ các hoạt động tiêu tốn nguồn lực nhưng không góp phần củng cố Moat."
      ]
    },
    {
      "stepTitle": "Đánh giá tính bền vững trước đòn phản công của đối thủ",
      "actions": [
        "Thực hiện bài tập giả lập (War-gaming): nếu đối thủ lớn giảm giá 20% hoặc sao chép sản phẩm, khách hàng có bỏ đi không và công ty có trụ được không.",
        "Xây dựng rào cản bổ sung về trải nghiệm dịch vụ hoặc hệ sinh thái sản phẩm đi kèm."
      ]
    },
    {
      "stepTitle": "Gắn chỉ số đo lường độ sâu Moat vào kế hoạch chiến lược",
      "actions": [
        "Thiết lập các KPI đo sức mạnh Moat như: Tỷ lệ giữ chân khách hàng ròng (NRR), Mức chênh lệch giá bán so với đối thủ, Chi phí chuyển đổi ước tính của khách hàng.",
        "Rà soát lại bản đồ Porter 5 Forces định kỳ mỗi năm một lần."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc 7 Powers: Một lợi thế cạnh tranh chỉ thực sự có giá trị nếu vừa mang lại Lợi ích kinh tế (Benefit) vừa tạo được Rào cản sao chép (Barrier) cho đối thủ.",
    "Bài kiểm tra Switching Cost: Nếu khách hàng chuyển sang dùng sản phẩm đối thủ mất ít hơn 1 tuần và không tốn chi phí dữ liệu/đào tạo, doanh nghiệp chưa có Switching Cost.",
    "Định vị kẹt giữa (Stuck in the Middle): Tuyệt đối tránh tình trạng giá không đủ rẻ để cạnh tranh chi phí, nhưng sản phẩm cũng không đủ khác biệt để bán giá cao."
  ],
  "pitfalls": [
    "Nhầm lẫn giữa 'sản phẩm tốt' hoặc 'đội ngũ chăm chỉ' với Con hào kinh tế bền vững (Moat).",
    "Đánh giá quá thấp mối đe dọa từ sản phẩm thay thế gián tiếp (ví dụ giải pháp mới hoàn toàn thay đổi thói quen người dùng).",
    "Tham gia cuộc chiến giảm giá khi không có lợi thế quy mô chi phí, dẫn đến tự hủy hoại biên lợi nhuận toàn ngành."
  ],
  "checklist": [
    "Báo cáo chấm điểm 5 áp lực cạnh tranh Porter kèm phân tích chi tiết.",
    "Bản đồ đánh giá hiện trạng Con hào kinh tế (Moat Audit) theo 5 trụ cột.",
    "Kế hoạch hành động 12-24 tháng nhằm xây dựng và đào sâu 1-2 Moat chủ lực.",
    "Bộ chỉ số theo dõi sức khỏe lợi thế cạnh tranh (NRR, Price Premium, Market Share)."
  ]
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
