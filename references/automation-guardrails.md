# Automation Guardrails

This file defines how the agent may assist with automated advertising workflows without causing accidental spend or account damage.

## Automation Levels

### Level 0: Learning and planning

Allowed:

- Explain platform concepts.
- Generate media plans, naming conventions, reports, creative briefs.
- Analyze exported CSV/XLSX data.
- Generate API examples and draft payloads.

Approval needed: no.

### Level 1: Read-only account access

Allowed:

- Pull account list, campaign list, insights/reports, creative status, billing status where permitted.
- Diagnose active campaigns.
- Save local reports.

Approval needed: yes, before connecting to user accounts or using credentials.

### Level 2: Draft creation

Allowed:

- Create local payloads.
- Create drafts in platforms only if the platform supports non-delivering draft state.
- Upload assets to libraries only when approved.

Approval needed: yes, before upload or draft creation.

### Level 3: Live changes

Includes:

- Create campaign/ad group/ad.
- Enable delivery.
- Pause/resume.
- Change budget, bid, target, schedule, optimization event, creative, destination URL.
- Delete/archive entities.

Approval needed: explicit approval for each batch of changes.

## Pre-Flight Checklist for Live Actions

Before live action, show:

- Platform:
- Account ID/name:
- Business/brand:
- Objective:
- Campaign names:
- Ad group/ad set names:
- Ad names/creative IDs:
- Budget daily/total:
- Bid strategy:
- Schedule:
- Countries/regions/languages:
- Audiences/keywords/interests:
- Placements:
- Destination URL:
- Tracking events and UTM:
- Expected spend risk:
- Rollback plan:

Then ask:

`请确认是否执行以上投放动作。回复“确认执行 + 平台 + 账户 + 预算”后我再继续。`

## Budget Safety

Default caps unless user specifies otherwise:

- New test campaign: use the smaller of 10% of total stated test budget or one day of planned daily budget for initial launch.
- Scaling: do not recommend increasing daily budget by more than 20-30% at once unless data volume and stability justify it.
- Stop-loss: if spend reaches 1.5-2x target CPA without conversion, recommend pause/review.
- Learning: do not kill campaigns too early if data is below minimum sample size, unless tracking or compliance is broken.

## Credential Handling

Use environment variables:

- `GOOGLE_ADS_*`
- `META_ACCESS_TOKEN`
- `META_AD_ACCOUNT_ID`
- `TIKTOK_ACCESS_TOKEN`
- `TIKTOK_ADVERTISER_ID`
- `PINTEREST_ACCESS_TOKEN`
- `PINTEREST_AD_ACCOUNT_ID`
- `OCEANENGINE_ACCESS_TOKEN`
- `OCEANENGINE_ADVERTISER_ID`
- `XHS_ACCESS_TOKEN`
- `XHS_ADVERTISER_ID`

Never write credentials to committed files or templates.

## Action Log

For every approved live action, save a log entry:

```json
{
  "timestamp": "2026-05-04T00:00:00+08:00",
  "platform": "meta",
  "account": "act_123",
  "actor": "agent_with_user_approval",
  "approval_text": "确认执行 Meta 账户 act_123 预算 $50/day",
  "action": "create_campaign",
  "before": {},
  "after": {},
  "rollback_plan": "pause campaign if needed",
  "api_response_id": ""
}
```

## Compliance Review

Require special review for:

- Health, supplements, weight loss, medical devices, clinics.
- Finance, loans, insurance, crypto, investment.
- Housing, employment, credit.
- Alcohol, tobacco, gambling, adult, dating.
- Political, social issues, public advocacy.
- Before/after claims, exaggerated income claims, fake scarcity, fake endorsements.
- Personal attributes: do not imply the user has a protected trait or sensitive condition.

## Recommended Automation Roadmap

1. Report automation: pull and normalize metrics.
2. Alert automation: detect anomalies and send recommended actions.
3. Draft automation: prepare payloads and drafts.
4. Human-approved execution: launch/pause/update after approval.
5. Closed-loop optimization: only after long-term stable tracking, budget caps, and rollback are proven.
