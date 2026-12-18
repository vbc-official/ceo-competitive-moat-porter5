#!/usr/bin/env python3
"""Python runner and input validator for ceo-competitive-moat-porter5."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
