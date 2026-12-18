#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="388"
SKILL_SLUG="agr-aquaculture-asc-bap-compliance"
REPO_URL="https://github.com/vbc-official/agr-aquaculture-asc-bap-compliance.git"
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
  printf '  - %s: %s\n' "Thông tin vùng nuôi & pháp lý" "Giấy chứng nhận quyền sử dụng đất/mặt nước, Giấy xác nhận đăng ký nuôi trồng thủy sản (đối tượng chủ lực), đánh giá tác động môi trường (ĐTM/Giấy phép MT)."
  printf '  - %s: %s\n' "Hồ sơ con giống & thức ăn" "Chứng từ kiểm dịch giống, thông tin nguồn gốc thức ăn (chứng nhận bền vững đối với bột cá/dầu cá, FCR)."
  printf '  - %s: %s\n' "Nhật ký ao nuôi & quan trắc nước" "Số liệu theo dõi pH, DO, độ mặn, NH3/NO2, lượng thức ăn hàng ngày và nhật ký sử dụng chế phẩm sinh học."
  printf '  - %s: %s\n' "Hồ sơ lao động & cộng đồng" "Hợp đồng lao động, bảng lương, độ tuổi lao động, bảo hiểm, hồ sơ tham vấn cộng đồng xung quanh vùng nuôi."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng tự đánh giá tuân thủ 7 nguyên tắc ASC hoặc tiêu chuẩn BAP Farm Standard"
  printf '%s\n' "2. [ ] Sơ đồ quy hoạch ao nuôi - ao lắng - ao xử lý bùn/nước thải đạt chuẩn xả thải"
  printf '%s\n' "3. [ ] Bộ mẫu Nhật ký ao nuôi, theo dõi FCR, quan trắc nước và kiểm soát kháng sinh"
  printf '%s\n' "4. [ ] Checklist hồ sơ nhân sự, an toàn lao động và biên bản tham vấn cộng đồng"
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
