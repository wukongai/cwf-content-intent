"""文章策略检查单（6 项大白话 Checklist · 写前写后共用）确定性校验与 GO / TUNE / HOLD 门禁脚本（v0.5.0 定稿版）。

6 项顺序严格对齐：
1. account_value        账号价值（必过）
2. core_thesis_evidence 核心观点 & 真实证据（必过）
3. audience_stance      写给谁 & 站哪边（必过）
4. user_cognition       用户认知（必过）
5. user_emotion         用户情绪（必过）
6. user_action          用户行为（允许 na，须给理由）
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from typing import Any

ITEMS: tuple[tuple[str, str, bool], ...] = (
    ("account_value", "账号价值", True),
    ("core_thesis_evidence", "核心观点 & 真实证据", True),
    ("audience_stance", "写给谁 & 站哪边", True),
    ("user_cognition", "用户认知", True),
    ("user_emotion", "用户情绪", True),
    ("user_action", "用户行为", False),
)

ITEM_MAP = {key: (label, required) for key, label, required in ITEMS}

STATUS_ALIASES: dict[str, str] = {
    "pass": "pass",
    "ok": "pass",
    "yes": "pass",
    "✅": "pass",
    "过": "pass",
    "符合": "pass",
    "通过": "pass",
    "warn": "warn",
    "tune": "warn",
    "⚠️": "warn",
    "⚠": "warn",
    "补": "warn",
    "待补": "warn",
    "fail": "fail",
    "no": "fail",
    "hold": "fail",
    "❌": "fail",
    "拦": "fail",
    "不符": "fail",
    "不通过": "fail",
    "na": "na",
    "n/a": "na",
    "➖": "na",
    "不适用": "na",
}

STATUS_ICON = {"pass": "✅", "warn": "⚠️", "fail": "❌", "na": "➖"}


def _normalize_item(key: str, raw: Any) -> dict[str, Any]:
    if key not in ITEM_MAP:
        raise ValueError(f"未知检查项键名: {key}")
    label, required = ITEM_MAP[key]

    summary = ""
    reason = ""
    if isinstance(raw, dict):
        if "status" not in raw:
            raise ValueError(f"检查项 {key}({label}) 缺少 status 字段")
        raw_status = raw["status"]
        summary = str(raw.get("summary", "") or "").strip()
        reason = str(raw.get("reason", "") or "").strip()
    else:
        raw_status = raw

    if not isinstance(raw_status, str) or not raw_status.strip():
        raise ValueError(f"检查项 {key}({label}) 状态必须为非空字符串（pass/warn/fail/na 或 ✅/⚠️/❌/➖）")

    normalized_status = STATUS_ALIASES.get(raw_status.strip().lower()) or STATUS_ALIASES.get(raw_status.strip())
    if not normalized_status:
        raise ValueError(
            f"检查项 {key}({label}) 状态无效: {raw_status!r}（允许 pass/warn/fail/na 或 ✅/⚠️/❌/➖）"
        )

    if normalized_status == "na":
        if required:
            raise ValueError(f"必过检查项 {key}({label}) 不允许标为不适用（na）")
        if isinstance(raw, dict) and not reason:
            raise ValueError(f"检查项 {key}({label}) 标为不适用（na）时必须提供 reason")

    return {
        "key": key,
        "label": label,
        "required": required,
        "status": normalized_status,
        "icon": STATUS_ICON[normalized_status],
        "summary": summary,
        "reason": reason,
    }


def evaluate_checklist(
    items_payload: dict[str, Any],
    meta_payload: Any | None = None,
) -> dict[str, Any]:
    """校验 6 项大白话 Checklist 状态并输出 GO / TUNE / HOLD 门禁结论与冻结指纹。"""
    if not isinstance(items_payload, dict):
        raise ValueError("items 输入必须是对象字典")

    unknown = sorted(set(items_payload.keys()) - set(ITEM_MAP.keys()))
    if unknown:
        raise ValueError(f"存在未登记的检查项键名: {', '.join(unknown)}")

    missing = [key for key, _, _ in ITEMS if key not in items_payload]
    if missing:
        raise ValueError(f"缺少必填检查项键名: {', '.join(missing)}")

    normalized = [_normalize_item(key, items_payload[key]) for key, _, _ in ITEMS]

    failed = [item for item in normalized if item["status"] == "fail"]
    warned = [item for item in normalized if item["status"] == "warn"]
    passed = [item for item in normalized if item["status"] == "pass"]
    na_items = [item for item in normalized if item["status"] == "na"]

    if failed:
        gate = "HOLD"
        gate_summary = "先别写：存在 ❌ 不符项，先把打 ❌ 的条目调顺或补齐硬素材再动笔"
    elif warned:
        gate = "TUNE"
        gate_summary = "补一下再写：无 ❌ 项，但存在 ⚠️ 待补项（完善或由作者点头放行即可开写）"
    else:
        gate = "GO"
        gate_summary = "直接开写：所有适用检查项全 ✅ 过，可进入独立模板与单轨文风确认"

    fingerprint_source = {
        "schema_version": "article-strategy-checklist-v1",
        "items": [
            {
                "key": item["key"],
                "status": item["status"],
                "summary": item["summary"],
                "reason": item["reason"],
            }
            for item in normalized
        ],
        "meta": meta_payload,
    }
    canonical = json.dumps(fingerprint_source, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    fingerprint = hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    return {
        "schema_version": "article-strategy-checklist-v1",
        "scope": "article_strategy_checklist_only",
        "counts": {
            "pass": len(passed),
            "warn": len(warned),
            "fail": len(failed),
            "na": len(na_items),
        },
        "gate": gate,
        "gate_summary": gate_summary,
        "blocking_items": [{"key": i["key"], "label": i["label"], "reason": i["reason"]} for i in failed],
        "warning_items": [{"key": i["key"], "label": i["label"], "reason": i["reason"]} for i in warned],
        "items": normalized,
        "card_fingerprint": fingerprint,
    }


def _parse_cli_items(pairs: list[str]) -> dict[str, Any]:
    parsed: dict[str, Any] = {}
    for pair in pairs:
        if "=" not in pair:
            raise ValueError(f"--item 参数格式必须为 key=status[:reason]，收到: {pair!r}")
        key, value = pair.split("=", 1)
        key = key.strip()
        value = value.strip()
        if ":" in value:
            status_part, reason_part = value.split(":", 1)
            parsed[key] = {"status": status_part.strip(), "reason": reason_part.strip()}
        else:
            parsed[key] = {"status": value, "reason": ""}
    return parsed


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--item",
        action="append",
        default=[],
        help="检查项键值对，如 account_value=pass 或 user_action=na:纯观点科普无转化要求",
    )
    parser.add_argument("--input", help="JSON 输入文件路径（省略且未传 --item 时从 stdin 读取）")
    parser.add_argument("--json", action="store_true", help="以 JSON 格式输出")
    args = parser.parse_args(argv)

    try:
        meta_payload: Any | None = None
        if args.item:
            items_payload = _parse_cli_items(args.item)
        else:
            if args.input:
                with open(args.input, "r", encoding="utf-8") as fh:
                    raw_data = json.load(fh)
            else:
                raw_text = sys.stdin.read().strip()
                if not raw_text:
                    raise ValueError("请通过 --item、--input 或 stdin 提供 6 项检查单状态")
                raw_data = json.loads(raw_text)
            if isinstance(raw_data, dict) and "items" in raw_data:
                items_payload = raw_data["items"]
                meta_payload = raw_data.get("meta")
            else:
                items_payload = raw_data

        result = evaluate_checklist(items_payload, meta_payload=meta_payload)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        err = {"status": "error", "error": str(exc)}
        print(json.dumps(err, ensure_ascii=False, indent=2) if args.json else f"错误: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        c = result["counts"]
        print(
            f"文章策略检查单：✅ {c['pass']} / ⚠️ {c['warn']} / ❌ {c['fail']} / ➖ {c['na']}\n"
            f"门禁结论：{result['gate']} — {result['gate_summary']}\n"
            f"检查单指纹：{result['card_fingerprint'][:12]}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
