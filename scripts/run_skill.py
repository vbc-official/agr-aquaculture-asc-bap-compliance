#!/usr/bin/env python3
"""Python runner and input validator for agr-aquaculture-asc-bap-compliance."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "388",
  "slug": "agr-aquaculture-asc-bap-compliance",
  "title": "Tuân thủ tiêu chuẩn nuôi trồng thủy sản bền vững ASC / BAP",
  "description": "Hướng dẫn chuẩn bị hồ sơ môi trường, kiểm soát nguồn giống, thức ăn, kháng sinh, an toàn xã hội và truy xuất nguồn gốc để đạt chứng nhận nuôi trồng thủy sản có trách nhiệm quốc tế ASC (Aquaculture Stewardship Council) và BAP (Best Aquaculture Practices).",
  "category": "Nông nghiệp, OCOP, HTX & ESG Xanh",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Thông tin vùng nuôi & pháp lý",
      "detail": "Giấy chứng nhận quyền sử dụng đất/mặt nước, Giấy xác nhận đăng ký nuôi trồng thủy sản (đối tượng chủ lực), đánh giá tác động môi trường (ĐTM/Giấy phép MT)."
    },
    {
      "field": "Hồ sơ con giống & thức ăn",
      "detail": "Chứng từ kiểm dịch giống, thông tin nguồn gốc thức ăn (chứng nhận bền vững đối với bột cá/dầu cá, FCR)."
    },
    {
      "field": "Nhật ký ao nuôi & quan trắc nước",
      "detail": "Số liệu theo dõi pH, DO, độ mặn, NH3/NO2, lượng thức ăn hàng ngày và nhật ký sử dụng chế phẩm sinh học."
    },
    {
      "field": "Hồ sơ lao động & cộng đồng",
      "detail": "Hợp đồng lao động, bảng lương, độ tuổi lao động, bảo hiểm, hồ sơ tham vấn cộng đồng xung quanh vùng nuôi."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra điều kiện pháp lý đất đai và đa dạng sinh học (Rừng ngập mặn)",
      "actions": [
        "Xác minh vùng nuôi không nằm trong khu vực rừng ngập mặn nguyên sinh hoặc khu bảo tồn bị phá hủy sau mốc thời gian quy định của ASC (thường mốc năm 1999 hoặc 2008 tùy tiêu chuẩn).",
        "Hoàn thiện đầy đủ Giấy phép nuôi trồng thủy sản, hồ sơ môi trường và sơ đồ mặt bằng ao nuôi, ao lắng, ao xử lý nước thải."
      ]
    },
    {
      "stepTitle": "Kiểm soát nguồn giống, thức ăn (FFDR/FCR) và tuyệt đối cấm kháng sinh",
      "actions": [
        "Chỉ nhập giống từ cơ sở đạt chuẩn, có giấy kiểm dịch và truy xuất được nguồn bố mẹ; sử dụng thức ăn từ nhà máy có chứng nhận bền vững để đáp ứng chỉ số phụ thuộc bột cá (FFDR).",
        "Loại bỏ 100% các loại kháng sinh nằm trong danh mục cấm và hạn chế tối đa kháng sinh dùng cho người (theo phân loại WHO) trong toàn bộ chu kỳ nuôi."
      ]
    },
    {
      "stepTitle": "Quản lý chất lượng nước thải, bùn đáy ao và sinh thái vùng nuôi",
      "actions": [
        "Thiết kế ao chứa bùn và ao xử lý nước thải sinh học trước khi xả ra nguồn tiếp nhận; thực hiện quan trắc định kỳ các chỉ tiêu TSS, BOD5, tổng Nitơ, tổng Phốt pho.",
        "Lắp đặt lưới chắn chim/động vật hoang dã an toàn (không dùng bẫy gây chết động vật) và lưới chắn thất thoát vật nuôi ra môi trường tự nhiên."
      ]
    },
    {
      "stepTitle": "Thực thi trách nhiệm xã hội và đối thoại cộng đồng",
      "actions": [
        "Đảm bảo không sử dụng lao động trẻ em, lao động cưỡng bức; trả lương tối thiểu vùng, đóng BHXH và trang bị đầy đủ bảo hộ lao động, áo phao.",
        "Tổ chức họp tham vấn định kỳ với cộng đồng dân cư địa phương để giải quyết các phản ánh về nguồn nước, tiếng ồn hoặc đường đi lại."
      ]
    },
    {
      "stepTitle": "Đánh giá nội bộ và tiếp đoàn kiểm định ASC / BAP",
      "actions": [
        "Tổng hợp hồ sơ truy xuất nguồn gốc từng ao nuôi (Mass Balance), kiểm tra chéo hóa đơn thức ăn với sản lượng thu hoạch.",
        "Làm việc với Tổ chức chứng nhận quốc tế (CB), công bố báo cáo đánh giá công khai (đối với ASC) và khắc phục các điểm không phù hợp."
      ]
    }
  ],
  "rules": [
    "Hệ số chuyển đổi thức ăn (FCR - Feed Conversion Ratio) = Tổng lượng thức ăn sử dụng (kg) / Tổng sinh khối thủy sản thu hoạch tăng thêm (kg). ASC quy định ngưỡng trần FCR và FFDR chặt chẽ theo từng loài.",
    "Quy tắc không kháng sinh của ASC: Bất kỳ ao nuôi nào sử dụng kháng sinh bị cấm hoặc dùng kháng sinh điều trị vượt ngưỡng quy định sẽ không đủ điều kiện bán sản phẩm mang nhãn ASC.",
    "Tỷ lệ diện tích ao xử lý nước thải/ao chứa bùn: Thường phải đảm bảo tỷ lệ phù hợp (ví dụ >= 15% tổng diện tích vùng nuôi đối với nuôi thâm canh) để đạt chuẩn xả thải."
  ],
  "pitfalls": [
    "Xả trực tiếp bùn đáy ao sau thu hoạch ra sông rạch tự nhiên mà không qua ao lắng/xử lý bùn, vi phạm nghiêm trọng tiêu chí môi trường của ASC/BAP.",
    "Sử dụng thuốc thú y thủy sản không rõ thành phần hoặc chứa hoạt chất kháng sinh cấm (như Chloramphenicol, Nitrofurans, Enrofloxacin) gây nhiễm mẫu.",
    "Thiếu hồ sơ chứng minh nguồn gốc con giống và thiếu bằng chứng tham vấn cộng đồng dân cư xung quanh vùng nuôi."
  ],
  "checklist": [
    "Bảng tự đánh giá tuân thủ 7 nguyên tắc ASC hoặc tiêu chuẩn BAP Farm Standard",
    "Sơ đồ quy hoạch ao nuôi - ao lắng - ao xử lý bùn/nước thải đạt chuẩn xả thải",
    "Bộ mẫu Nhật ký ao nuôi, theo dõi FCR, quan trắc nước và kiểm soát kháng sinh",
    "Checklist hồ sơ nhân sự, an toàn lao động và biên bản tham vấn cộng đồng"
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
