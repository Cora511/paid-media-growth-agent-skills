# Platform Playbooks

Last checked: 2026-05-04. Platform UI, API versions, policies, and objective names change often. Before live execution, verify the current official docs and the actual ad account UI.

## Official Starting Points

| Platform | Primary use | Official/reference entry |
|---|---|---|
| Douyin / 巨量引擎 | Douyin ads, ecommerce, local life, live room, lead generation | https://open.oceanengine.com and https://www.oceanengine.com |
| Xiaohongshu / 小红书聚光 | Search + feed seeding, product decision, lifestyle discovery | https://ad.xiaohongshu.com |
| TikTok Ads | Short-video discovery, Spark Ads, ecommerce, app, lead, website conversion | https://ads.tiktok.com/help/article/marketing-api and https://ads.us.tiktok.com/help/article/ad-set-up |
| Google Ads | Search intent, Shopping/PMax, YouTube, app, remarketing | https://developers.google.com/google-ads/api/docs and https://developers.google.com/google-ads/api/docs/reporting/overview |
| Meta / Facebook / Instagram | Broad conversion, social discovery, retargeting, lead ads | https://developers.facebook.com/docs/marketing-api/ and https://www.facebook.com/business/ads/ad-objectives |
| Pinterest Ads | Inspiration, shopping discovery, search-like intent, lifestyle categories | https://developers.pinterest.com/docs/api-features/ads-overview/ |

## Universal Campaign Architecture

Most platforms map to:

- Campaign: objective, buying type, budget strategy, high-level status.
- Ad group/ad set: audience, placements, schedule, bid/optimization event.
- Ad/creative: media, copy, CTA, destination.

Do not over-segment early. A clean structure beats a complex structure when data volume is limited.

## Douyin / 巨量引擎

Best for:

- 商品成交、直播间引流、本地生活、线索收集、品牌曝光、内容加热。

Core thinking:

- 素材决定冷启动速度。前 3 秒钩子、真人表达、场景证明、价格/优惠、信任背书都要测试。
- 电商类先围绕“商品卖点 + 使用场景 + 人群痛点 + 成交理由”拆素材。
- 本地生活类强调距离、优惠、环境、口碑、团购利益点。
- 直播间投放要把直播间承接能力纳入投放判断：主播话术、停留、互动、成交密度。

Automation notes:

- 巨量引擎开放平台 Marketing API/SDK typically requires developer registration and API permissions.
- Verify current endpoint version and permission group before coding.
- The public SDK readme indicates token acquisition, request wrapping, reporting, account/material/audience capabilities, but access is permission-bound.

Beginner checklist:

- 会看消耗、曝光、点击、CTR、CPC、转化、CPA、ROI/ROAS。
- 会拆素材角度。
- 会判断是素材问题、人群问题、承接问题还是追踪问题。

## Xiaohongshu / 小红书聚光

Best for:

- 种草、搜索承接、产品决策、女性/生活方式/美妆护肤/家居/母婴/旅游/教育等强内容场景。

Core thinking:

- 小红书不是只买点击，而是买“被看见、被收藏、被搜索、被信任”的过程。
- 内容要像真实笔记：场景、体验、对比、避坑、清单、测评、教程。
- Search + feed should work together: feed creates demand; search captures demand.
- Use keyword and note performance to refine product positioning.

Automation notes:

- 聚光投放入口 is the primary official UI.
- Marketing API/SDK access appears to exist through commercial/open-platform integrations, but availability and documentation access may be account/partner-gated.
- When API access is unavailable, use browser-guided draft workflows and export/import templates where the platform supports them.

Beginner checklist:

- 学会笔记结构：标题钩子、封面、正文、利益点、证据、评论区承接。
- 学会看互动质量：收藏、评论、搜索词、私信/表单、站外成交。

## TikTok Ads

Best for:

- Overseas short-video scale, creator-style video, Spark Ads, ecommerce, app installs, lead generation.

Core thinking:

- Creative volume matters. Build many hooks and iterate quickly.
- Spark Ads can preserve creator identity and social proof when eligible.
- Separate creative testing from scaling campaigns.
- Optimize for the deepest event that has enough volume; otherwise start shallower and migrate.

Official notes:

- TikTok Ads Manager structures ads into campaigns, ad groups, and ads.
- TikTok API for Business includes Marketing API for querying data and creating/managing ads at scale, subject to account/developer access.
- The official help article for ad creation noted in April 2026 that TikTok Ads Manager supports image and video ads and has ad limits per ad group depending on buying type and exceptions. Re-check before launch.

## Google Ads

Best for:

- High-intent search, Shopping/Product feeds, Performance Max, YouTube, app campaigns, remarketing.

Core thinking:

- Search captures demand; YouTube/Demand Gen/PMax can create and harvest demand.
- Query quality matters more than broad traffic volume.
- Feed quality and landing page relevance strongly affect ecommerce results.
- Use negative keywords and search term reviews for Search.

API/reporting notes:

- Google Ads API reporting uses GAQL through `GoogleAdsService.Search` or `SearchStream`.
- Common metrics: impressions, clicks, cost_micros, conversions, conversions_value, ctr, average_cpc, cost_per_conversion.
- Always pin and verify API version in code because Google Ads API versions retire.

Example GAQL:

```sql
SELECT
  campaign.id,
  campaign.name,
  campaign.status,
  metrics.impressions,
  metrics.clicks,
  metrics.cost_micros,
  metrics.conversions,
  metrics.conversions_value
FROM campaign
WHERE segments.date DURING LAST_7_DAYS
```

## Meta / Facebook / Instagram

Best for:

- Broad-audience conversion, lead ads, retargeting, Instagram placements, creative testing.

Core thinking:

- Modern Meta buying often favors broader audiences plus strong creative and conversion signal quality.
- Campaign objective and conversion event must match business goal.
- Avoid too many ad sets if budget is small.
- Creative testing should include angle, format, first frame, offer, and landing page match.

API notes:

- Marketing API is Graph API based and can manage campaigns, ad sets, ads, creatives, audiences, and insights.
- Instagram placements are managed through Meta Ads Manager/Marketing API where eligible.
- Versioning changes frequently. Verify the current Graph API version and objective names before creating campaigns.

## Pinterest Ads

Best for:

- Visual discovery, inspiration, lifestyle shopping, home, fashion, beauty, wedding, food, DIY, travel.

Core thinking:

- Pinterest users often plan ahead. Creative should be useful, searchable, and save-worthy.
- Use strong product imagery, keyword-aligned titles/descriptions, and clear landing pages.
- Combine prospecting with retargeting of site visitors or engaged users where available.

API notes:

- Pinterest API v5 supports ad management, targeting, and reporting, but requires business access, an ad account, accepted advertising terms, billing, and eligible country/account conditions.
- Some setup steps cannot be completed via API and require redirecting the user to Pinterest.

## Cross-Platform Budget Defaults

For a new small test when no history exists:

- Reserve 60-70% for primary conversion platform(s).
- Reserve 20-30% for creative/audience testing.
- Reserve 10% for retargeting or search capture if enough traffic exists.

For ecommerce with visual products:

- TikTok/Douyin/Meta for creative discovery.
- Google Shopping/Search for intent capture.
- Xiaohongshu/Pinterest for decision and inspiration, depending on region.

For local services:

- Douyin local life or Meta lead/local campaigns.
- Google Search for urgent intent.
- Xiaohongshu for trust-building if the category is research-heavy.

## Naming Convention

Use names that can be parsed:

`PLATFORM_REGION_OBJECTIVE_FUNNEL_AUDIENCE_CREATIVEANGLE_DATE_OWNER`

Example:

`META_US_SALES_COLD_BROAD_PROBLEM-SOLUTION_20260504_PZM`

## Minimum Report Fields

- Date
- Platform
- Account
- Campaign
- Ad group/ad set
- Ad/creative
- Objective
- Spend
- Impressions
- Clicks
- CTR
- CPC
- CPM
- Conversions
- CPA
- Revenue/conversion value
- ROAS
- Status
- Notes/action
