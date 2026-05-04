# Paid Media Growth Agent

这是一个广告投放专业技能包，位置：

`/Users/gusu/Desktop/代码集合/广告投放/paid-media-growth-agent`

## 覆盖平台

- 抖音/巨量引擎
- 小红书/聚光
- TikTok Ads
- Google Ads
- Meta/Facebook/Instagram Ads
- Pinterest Ads

## 能做什么

- 教小白理解广告投放。
- 生成投放策略、账户结构、素材测试矩阵、预算节奏。
- 分析投放数据并输出优化建议。
- 设计转岗广告投放的 30/60/90 天学习路径。
- 在具备账号/API权限时，协助生成自动化执行方案。

## 重要限制

真实投放会花钱。这个技能默认只做计划、分析、草稿和建议。任何创建、启停、改预算、改出价、改定向、上传素材、发布广告等动作，都必须先由用户明确确认。

## 本地脚本

```bash
cd /Users/gusu/Desktop/代码集合/广告投放/paid-media-growth-agent
python3 scripts/campaign_agent.py plan --brief templates/campaign_brief.json
python3 scripts/campaign_agent.py analyze --metrics templates/metrics_sample.csv --target-cpa 18
python3 scripts/campaign_agent.py naming --platform meta --region US --objective sales
```

## 技能文件

- `SKILL.md`: 主技能入口。
- `references/platform-playbooks.md`: 平台打法和 API/UI 注意点。
- `references/learning-roadmap.md`: 小白学习与转岗路线。
- `references/automation-guardrails.md`: 自动化投放安全护栏。
- `templates/campaign_brief.json`: 投放 Brief 模板。
- `templates/metrics_sample.csv`: 投放数据样例。
