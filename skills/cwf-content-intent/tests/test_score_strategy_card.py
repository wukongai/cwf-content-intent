import json
import subprocess
import sys
import unittest
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = SKILL_ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

from score_strategy_card import evaluate_checklist


class TestArticleStrategyChecklist(unittest.TestCase):
    def test_go_when_all_six_pass(self) -> None:
        result = evaluate_checklist(
            {
                "account_value": "pass",
                "core_thesis_evidence": "✅",
                "audience_stance": "符合",
                "user_cognition": "过",
                "user_emotion": "pass",
                "user_action": "pass",
            }
        )
        self.assertEqual(result["schema_version"], "article-strategy-checklist-v1")
        self.assertEqual(result["gate"], "GO")
        self.assertEqual(result["counts"], {"pass": 6, "warn": 0, "fail": 0, "na": 0})
        self.assertEqual(
            [item["key"] for item in result["items"]],
            [
                "account_value",
                "core_thesis_evidence",
                "audience_stance",
                "user_cognition",
                "user_emotion",
                "user_action",
            ],
        )

    def test_go_when_user_action_is_na_with_reason(self) -> None:
        result = evaluate_checklist(
            {
                "account_value": "pass",
                "core_thesis_evidence": "pass",
                "audience_stance": "pass",
                "user_cognition": "pass",
                "user_emotion": "pass",
                "user_action": {"status": "na", "reason": "纯深度信任科普，无显式转化动作"},
            }
        )
        self.assertEqual(result["gate"], "GO")
        self.assertEqual(result["counts"]["na"], 1)

    def test_tune_when_any_warn_and_no_fail(self) -> None:
        result = evaluate_checklist(
            {
                "account_value": "pass",
                "core_thesis_evidence": {"status": "⚠️", "reason": "缺一张真实运行截图"},
                "audience_stance": "pass",
                "user_cognition": "pass",
                "user_emotion": "pass",
                "user_action": "pass",
            }
        )
        self.assertEqual(result["gate"], "TUNE")
        self.assertEqual(len(result["warning_items"]), 1)
        self.assertEqual(result["warning_items"][0]["key"], "core_thesis_evidence")

    def test_hold_when_any_fail(self) -> None:
        result = evaluate_checklist(
            {
                "account_value": "pass",
                "core_thesis_evidence": "pass",
                "audience_stance": {"status": "❌", "reason": "在居高临下说教"},
                "user_cognition": "pass",
                "user_emotion": "pass",
                "user_action": "pass",
            }
        )
        self.assertEqual(result["gate"], "HOLD")
        self.assertEqual(result["blocking_items"][0]["key"], "audience_stance")

    def test_reject_na_on_required_item(self) -> None:
        with self.assertRaises(ValueError):
            evaluate_checklist(
                {
                    "account_value": "pass",
                    "core_thesis_evidence": {"status": "na", "reason": "想跳过"},
                    "audience_stance": "pass",
                    "user_cognition": "pass",
                    "user_emotion": "pass",
                    "user_action": "pass",
                }
            )

    def test_reject_na_without_reason_on_user_action(self) -> None:
        with self.assertRaises(ValueError):
            evaluate_checklist(
                {
                    "account_value": "pass",
                    "core_thesis_evidence": "pass",
                    "audience_stance": "pass",
                    "user_cognition": "pass",
                    "user_emotion": "pass",
                    "user_action": {"status": "na", "reason": ""},
                }
            )

    def test_reject_invalid_status_or_legacy_keys(self) -> None:
        with self.assertRaises(ValueError):
            evaluate_checklist(
                {
                    "account_value": "5",
                    "core_thesis_evidence": "pass",
                    "audience_stance": "pass",
                    "user_cognition": "pass",
                    "user_emotion": "pass",
                    "user_action": "pass",
                }
            )
        with self.assertRaises(ValueError):
            evaluate_checklist(
                {
                    "core_mechanism": "pass",
                    "stance_frame": "pass",
                    "unvoiced_tension": "pass",
                    "utility_evidence": "pass",
                    "belief_action_handoff": "pass",
                    "social_relay": "pass",
                }
            )

    def test_cli_items_and_stdin(self) -> None:
        proc = subprocess.run(
            [
                sys.executable,
                "-B",
                str(SCRIPTS_DIR / "score_strategy_card.py"),
                "--item", "account_value=pass",
                "--item", "core_thesis_evidence=warn:缺实测图",
                "--item", "audience_stance=pass",
                "--item", "user_cognition=pass",
                "--item", "user_emotion=pass",
                "--item", "user_action=pass",
                "--json",
            ],
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(proc.stdout)
        self.assertEqual(data["gate"], "TUNE")
        self.assertEqual(len(data["card_fingerprint"]), 64)

        payload = {
            "meta": {"title": "SDD 文章"},
            "items": {
                "account_value": {"status": "pass", "summary": "证明专业性＋训练营咨询"},
                "core_thesis_evidence": {"status": "pass", "summary": "AI写代码越快越需要软件工程；火车票全链路+aef-sdd目录"},
                "audience_stance": {"status": "pass", "summary": "AI做出第一版越改越乱的实践者，站在实践者处境"},
                "user_cognition": {"status": "pass", "summary": "看懂 Spec/Plan/Tasks/Verify 闭环"},
                "user_emotion": {"status": "pass", "summary": "戳中越改越乱不敢交付，看完觉得踏实有章法"},
                "user_action": {"status": "pass", "summary": "私信 AI Coding 聊卡点"},
            },
        }
        proc2 = subprocess.run(
            [sys.executable, "-B", str(SCRIPTS_DIR / "score_strategy_card.py"), "--json"],
            input=json.dumps(payload, ensure_ascii=False),
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(proc2.returncode, 0, proc2.stderr)
        data2 = json.loads(proc2.stdout)
        self.assertEqual(data2["gate"], "GO")
        self.assertEqual(data2["counts"]["pass"], 6)

    def test_core_thesis_terminology_and_stance_rules_do_not_drift(self) -> None:
        skill_text = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
        guide_text = (SKILL_ROOT / "references" / "decision-guide.md").read_text(encoding="utf-8")
        handoff_text = (SKILL_ROOT / "references" / "handoff.md").read_text(encoding="utf-8")
        self.assertNotIn("核心判断", skill_text)
        self.assertNotIn("核心判断", guide_text)
        self.assertIn("具体核心观点（立论）", skill_text)
        self.assertIn("先抛结论，再讲来由", guide_text)
        self.assertIn("反义词测试", guide_text)
        self.assertIn("单主线只讲这一件事", skill_text)
        self.assertIn("唯一主动作", skill_text)
        self.assertIn("1+1", skill_text)
        self.assertIn("塞入 2 个及以上并列大观点", guide_text)
        self.assertIn("内部沟通交流", guide_text)
        self.assertIn("开篇直抛观点", guide_text)
        self.assertIn("同时堆叠 2 个及以上有门槛动作", guide_text)
        self.assertIn("1+1", handoff_text)
        self.assertIn("开头是否直接抛观点", handoff_text)


if __name__ == "__main__":
    unittest.main()
