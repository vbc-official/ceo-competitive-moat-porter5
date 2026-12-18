#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="486"
SKILL_SLUG="ceo-competitive-moat-porter5"
REPO_URL="https://github.com/vbc-official/ceo-competitive-moat-porter5.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Dữ liệu đối thủ cạnh tranh chính" "Top 3-5 đối thủ trực tiếp, thị phần ước tính, chiến lược giá và điểm mạnh/yếu."
  printf '  - %s: %s\n' "Cơ cấu khách hàng & Nhà cung cấp" "Mức độ tập trung của người mua, nhà cung cấp độc quyền và chi phí chuyển đổi."
  printf '  - %s: %s\n' "Báo cáo biên lợi nhuận ngành" "Biên lợi nhuận gộp, biên ròng của doanh nghiệp so với trung bình ngành."
  printf '  - %s: %s\n' "Tài sản vô hình & Lợi thế hiện có" "Bằng sáng chế, dữ liệu độc quyền, mạng lưới phân phối, thương hiệu hoặc hợp đồng dài hạn."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Báo cáo chấm điểm 5 áp lực cạnh tranh Porter kèm phân tích chi tiết."
  printf '%s\n' "2. [ ] Bản đồ đánh giá hiện trạng Con hào kinh tế (Moat Audit) theo 5 trụ cột."
  printf '%s\n' "3. [ ] Kế hoạch hành động 12-24 tháng nhằm xây dựng và đào sâu 1-2 Moat chủ lực."
  printf '%s\n' "4. [ ] Bộ chỉ số theo dõi sức khỏe lợi thế cạnh tranh (NRR, Price Premium, Market Share)."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
