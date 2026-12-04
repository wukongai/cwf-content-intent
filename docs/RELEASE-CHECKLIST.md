# 发布检查清单（v1.0.0）

- [x] `skills/cwf-content-intent/` 与 CWF 唯一维护源 `.agents/skills/cwf-content-intent/` 逐文件完全一致（`diff -rq` 零差异）
- [x] `VERSION`、`SKILL.md`、`skill.contract.yaml`、`CHANGELOG.md` 版本号均为 `1.0.0`
- [x] `python3 -B scripts/release_check.py` 通过（结构完整、内部链接有效、无本机绝对路径或敏感凭证）
- [x] `python3 -B -m unittest discover -s skills/cwf-content-intent/tests -p "test_*.py"` 全部通过
- [x] 临时隔离目录拷贝安装 smoke test 通过（复制后校验脚本与单测可脱离 CWF 独立运行）
- [ ] 本地 Git 初始化与首个提交（需作者明确授权后执行）
- [ ] GitHub 公开仓库创建与推送（需作者明确授权后执行）
- [ ] 真实文章测试效果回填与公众号发布文章配图/链接补充
