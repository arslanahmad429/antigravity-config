---
name: semrush-suite
description: Master Semrush SEO Suite: Complete consolidated suite of all 8 Semrush SEO skills covering keyword research, technical SEO audits, backlink profiles, competitor link & content gaps, SERP analysis, schema markup JSON-LD, internal linking architecture, and content briefs, plus complete reference for all 14 Semrush MCP tools.
---

# Semrush Master SEO Suite

Master Semrush SEO Suite: Complete consolidated suite of all 8 Semrush SEO skills covering keyword research, technical SEO audits, backlink profiles, competitor link & content gaps, SERP analysis, schema markup JSON-LD, internal linking architecture, and content briefs, plus complete reference for all 14 Semrush MCP tools.

The **Semrush Master SEO Suite** consolidates all 8 official Semrush SEO engineering skills with verbatim instructions, and provides a direct operating manual for all 14 Semrush MCP tools powered by the official Semrush MCP server (https://mcp.semrush.com/antigravity/v2/mcp).

---

## Part 1: Semrush MCP Tools Operational Reference (14 Tools)

The Semrush MCP server exposes 14 tools to run live SEO, competitive, keyword, backlink, and technical site audit queries:

| MCP Tool | Purpose & When to Call | Key Parameters |
| :--- | :--- | :--- |
| domain_overview | High-level health check: Authority Score, organic search traffic, paid search traffic, backlinks count, referring domains. | domain, database (e.g. 'us', 'uk') |
| organic_research | Organic positions, ranking changes, top organic search keywords, estimated traffic, and SERP features. | domain, database, display_limit, display_offset |
| keyword_research | Keyword volume, Keyword Difficulty (KD%), CPC, search intent (informational, navigational, commercial, transactional), SERP features, and keyword variations. | phrase, database, display_limit |
| acklinks_research| Referring domains, total backlinks, follow vs nofollow ratio, top anchors, toxic link patterns, and new/lost links. | 	arget, 	arget_type ('domain', 'root_domain', 'url') |
| competitors_research| Identify organic and paid competitors based on shared ranking keywords and competitive positioning maps. | domain, database, display_limit |
| site_audit | Crawl technical errors, warnings, broken internal/external links, crawl depth, HTTPS/SSL, Core Web Vitals, and duplicate content. | domain, project_id |
| position_tracking | Daily tracking of target keywords across desktop vs mobile, geographical locations, and competitor comparisons. | project_id, domain, date |
| 	raffic_overview | Web analytics: visits, unique visitors, average visit duration, bounce rate, and desktop vs mobile distribution. | domain, database, display_date |
| udience_research| Demographic insights: age distribution, gender breakdown, socio-economic status, and shared audience interests. | domain, database |
| paid_search_research| Paid search keywords, Ad copy history, Google Ads position, estimated PPC spend, and landing page URLs. | domain, database |
| shopping_research | Google Shopping (PLA) positions, product titles, pricing, and merchant competitor comparisons. | domain, database |
| projects | List, create, or inspect configured Semrush projects and monitoring campaigns. | ction, project_id |
| execute_report | Run custom Semrush analytics reports across multiple API endpoints in a single invocation. | 
eport_name, parameters |
| get_report_schema | Inspect data schemas, column definitions, and filter options for custom report execution. | 
eport_name |

---

# Part 2: Verbatim Instructions for All 8 Semrush Skills


# ==============================================================================
# Semrush Master SEO Suite Skill: backlink-audit
# Description: Audit a domain's backlink profile — anchor distribution, referring domains, toxic patterns, competitor link gaps, and broken-link recovery — and produce an evidence-labeled action plan. Use when the user asks for a backlink audit, whether their links are toxic or spammy, where competitors get links they do not have, or how to recover lost links.
# ==============================================================================

# Backlink audit

Audit a domain's backlink profile and produce an evidence-labeled action plan. Answer four questions:

1. What does the current backlink profile actually contain?
2. Which links or patterns deserve human review?
3. Which competitor referring domains are plausible opportunities?
4. Which linked target pages may need restoration, updating, or redirection?

Do not call a backlink toxic, harmful, or safe from one metric. Do not recommend disavowal from an automated pattern alone.

## Rule provenance

- **Semrush-supported guidance:** evaluate relevance, authority, placement, anchor context, referring-domain diversity, link attributes, historical patterns, and competitor overlap together. Manual review is required for risk decisions.
- **MCP contract requirement:** the public MCP exposes Backlink Analytics reports. It does not expose Backlink Audit Toxicity Score, toxic markers, removal lists, or disavow workflows in the tested contract.
- **Industry heuristic:** risk labels, opportunity tiers, and outreach priority are analyst judgments unless the user adopts explicit criteria.
- **User-configurable default:** competitor count, row limits, date windows, and weighting must fit the site's market and purpose. No Authority Score or link-count cutoff is universally valid.

## Inputs

Ask once for:

- the root domain or exact URL to audit;
- competitors, if the user wants a gap analysis; otherwise offer to identify search competitors separately;
- known link-building, sponsorship, affiliate, migration, or negative-SEO history;
- whether Google Search Console shows a manual action for unnatural links;
- the user's priority pages and markets.

Use a product-approved connector or supplied Search Console evidence. If the user has not verified Manual Actions, label that status **unconfirmed**. Do not ask for a Semrush API key; the official MCP uses Semrush authentication.

## Official Semrush MCP workflow

Discover the report family, retrieve the schema, and then execute only supported reports.

### Profile reports from `backlinks_research`

- `backlinks_overview`: aggregate Authority Score, backlinks, referring domains, referring IPs, indexed URLs, and follow/nofollow/sponsored/UGC counts when requested.
- `backlinks_refdomains`: referring domains, domain Authority Score when explicitly requested, backlink count, first/last seen, IP, and country.
- `backlinks_anchors`: anchor, referring-domain count, backlink count, and first/last seen.
- `backlinks`: source and target URLs, anchor, dates, and supported link flags. Use it for row-level inspection, not as proof of editorial placement without reviewing the source page.
- `backlinks_historical`: monthly backlink and referring-domain trends.
- `backlinks_pages`: target pages with response code, backlink count, referring-domain count, and last seen. Use the exact returned field meanings; this report does not itself prove current referral traffic or conversions.

### Comparison reports from `competitors_research`

- `backlinks_comparison`: one aggregate row per supplied target.
- `backlinks_matrix`: referring domains and backlink counts across supplied targets. To find gaps, filter the analyzed domain's bucket to zero and retain rows where at least one competitor's count is greater than zero.

`targets` and `target_types` are parallel arrays and must have equal lengths in the same order. Never describe `backlinks_matrix` as a separate Backlink Gap product report or add product-UI fields the schema did not return.

## Access and evidence guardrails

- Tell the user that Semrush calls may consume API units. Start with a useful sample and paginate when thorough coverage is requested.
- Request `authority_score` or `domain_authority_score` explicitly when needed. Use the label **Authority Score** only when that exact field was returned.
- Keep Semrush metrics, user-supplied evidence, manual page inspection, and model judgments separate.
- Authority Score is a comparative Semrush metric, not Google's score and not proof that a link is good or bad.
- Follow/nofollow composition, country, IP, first-seen date, and anchor text are context—not standalone risk verdicts.
- The tested public MCP does not return Toxicity Score. If the user supplies a Backlink Audit export, label its toxicity fields as product data that still requires human review.
- If a report is empty or fails validation, state what is unavailable. Do not silently substitute a different metric or fabricate a risk assessment.

## Fallback ladder

1. Official Semrush MCP Backlink Analytics reports.
2. User-supplied Semrush Backlinks or Backlink Audit exports.
3. Google Search Console Links export for the user's own sampled data.
4. Other user-supplied backlink data.

Competitor gaps are unavailable unless competitor backlink data exists. Search Console's Links report is a sample and must not be described as a complete backlink index.

## Workflow

### 1. Establish the profile snapshot

Run `backlinks_overview` and record:

- target and target type;
- Authority Score when requested and returned;
- backlinks and referring domains;
- referring IPs and indexed URLs when returned;
- follow, nofollow, sponsored, and UGC counts when returned;
- data source and retrieval date.

Use `backlinks_comparison` when competitors are supplied. Compare scale and composition without claiming that the domain with more referring domains will rank higher.

### 2. Review referring domains and links

Run `backlinks_refdomains`, then inspect selected rows with `backlinks` where context matters. Evaluate:

- topical and audience relevance;
- editorial standards and real user value;
- source-page context and placement;
- link attributes;
- patterns across domains, IPs, dates, anchors, and target pages;
- whether compensated links are appropriately qualified.

Do not infer a PBN from low Authority Score, shared IP, or timing alone. Do not call repeated links from one domain worthless; identify possible sitewide placement and review the source pages.

### 3. Review anchors

Run `backlinks_anchors`. Classify anchors transparently when useful—such as branded, compound, exact match, partial match, related, naked URL, generic, image/empty, or page title—but label this categorization as model or analyst inference unless supplied by a report.

Investigate unusual concentration in context. There is no universal healthy percentage for any anchor class, and exact-match text is not proof of manipulation. Consider target page, referring domains, placement, acquisition history, and whether the pattern was intentionally created.

### 4. Review risk without inventing toxicity data

Use Backlink Analytics to surface review candidates, not to issue a toxicity verdict. Look for combinations such as:

- paid follow links or large-scale exchanges;
- automated, low-editorial-control placements;
- networks that appear controlled for link manipulation;
- unrelated or misleading anchors at scale;
- unexplained historical spikes;
- contractual, widget, affiliate, or sponsored links without suitable qualification.

For every candidate, state the retrieved evidence and what still requires manual review. A language or country mismatch can be normal for an international business.

### 5. Apply the disavow safety gate

Google says the disavow tool is an advanced feature that can harm performance if used incorrectly. Recommend considering it only when both conditions are supported:

1. there is a considerable number of spammy, artificial, or low-quality links; and
2. those links caused a manual action or are likely to cause one.

First consider removal or proper qualification for links the site owner created or controls. Do not generate or upload a disavow file unless the user explicitly requests that separate high-risk action after reviewing the evidence. Do not promise a recovery timeline.

### 6. Find competitor referring-domain gaps

Run `backlinks_matrix` with the user's domain first, followed by valid competitors, and matching `target_types`. Filter for zero links to the user's target and one or more links to competitors.

For each returned referring domain:

- preserve the per-target counts and Authority Score only if returned;
- inspect actual competitor source pages before calling it an opportunity;
- assess relevance, editorial fit, link context, and whether the user's asset genuinely belongs;
- distinguish editorial outreach, partnership/sponsored possibilities, broken-link replacement, and “not a fit.”

Do not apply blanket Authority Score, recency, or competitor-count cutoffs. A matrix row proves backlink overlap, not the precise linking page, contactability, or likelihood of winning a link.

### 7. Review linked target pages

Run `backlinks_pages` to identify target pages and returned response codes. A non-200 response or obsolete target deserves investigation, but verify the live URL and replacement relationship before prescribing a redirect.

Choose among:

- restore or update the original resource;
- redirect permanently to a genuinely equivalent page;
- contact linking sites to update the destination;
- leave the URL unchanged when the response or replacement cannot be validated.

Do not say a redirect recovers a fixed percentage of value, and do not prioritize solely by an Authority Score or referring-domain threshold.

## Output

Start with evidence coverage:

| Evidence class | Source/report | Scope | Available fields | Limitations |
| -------------- | ------------- | ----- | ---------------- | ----------- |

Then present:

### Profile comparison

| Target | Authority Score | Backlinks | Referring domains | Follow | Nofollow | Evidence date |
| ------ | --------------: | --------: | ----------------: | -----: | -------: | ------------- |

### Review candidates

| Priority | Referring domain/source | Target | Retrieved evidence | Manual finding | Recommended action | Confidence |
| -------- | ----------------------- | ------ | ------------------ | -------------- | ------------------ | ---------- |

### Competitor opportunities

| Referring domain | User links | Competitor links | Retrieved AS | Source-page fit | Opportunity type | Confidence |
| ---------------- | ---------: | ---------------: | -----------: | --------------- | ---------------- | ---------- |

### Linked target-page recovery

| Target URL | Response code | Backlinks | Referring domains | Verified replacement | Action | Confidence |
| ---------- | ------------: | --------: | ----------------: | -------------------- | ------ | ---------- |

End with:

1. **Act now:** confirmed issues with clear ownership and low ambiguity.
2. **Review manually:** candidates that need source-page or acquisition-history validation.
3. **Build next:** credible competitor or recovery opportunities.
4. **Do not act:** automated or isolated signals without corroborating evidence.
5. **Unavailable:** Toxicity Score, manual-action status, or other data not actually supplied.

## Sources

Semrush methodology:

- [Toxic Backlinks: What They Are & How to Find Them](https://www.semrush.com/blog/toxic-links-guidelines/)
- [How to Get Backlinks](https://www.semrush.com/blog/how-to-get-backlinks/)
- [What Are Backlinks?](https://www.semrush.com/blog/what-are-backlinks/)
- [How to Find Competitor Backlinks](https://www.semrush.com/blog/competitor-backlinks/)
- [What Is Anchor Text?](https://www.semrush.com/blog/anchor-text/)
- [Link Building in SEO](https://www.semrush.com/blog/link-building/)
- [How to Find Backlinks to Your Site](https://www.semrush.com/blog/find-backlinks/)

Primary safety reference:

- [Google Search Console: Disavow links to your site](https://support.google.com/webmasters/answer/2648487)

---

# ==============================================================================
# Semrush Master SEO Suite Skill: competitor-gap
# Description: Identify a domain's real search competitors from shared rankings, then map keyword, content, backlink, and traffic-channel gaps with a prioritised closing plan. Use when the user asks who competes with them in search, which keywords or content they are missing, or how they compare against a named competitor.
# ==============================================================================

# Competitor gap analysis

Compare a domain with relevant search competitors and turn the evidence into actions the user can take. Keep these competitor types distinct:

- **Search competitors:** domains competing for the same organic queries.
- **Direct business competitors:** companies offering similar products or services to the same customer segment.
- **Indirect business competitors:** companies serving a similar audience or need with a different or substitute offer.
- **Brand competitors:** established brands the user may want to benchmark against.

Do not assume the four groups are identical. Publishers, marketplaces, social networks, and user-generated-content sites can be legitimate search competitors when they repeatedly satisfy the same queries. Label their type and relevance instead of excluding them automatically.

## Rule provenance

Interpret material rules using these labels:

- **Semrush-supported guidance:** Methodology stated in a cited Semrush article. Preserve its scenario and caveats.
- **MCP contract requirement:** A limit, field, operation, or access condition confirmed through official documentation or live schema discovery.
- **Industry heuristic:** Analyst judgment that can help prioritize evidence but is not an official Semrush rule.
- **Configurable default:** A workflow or output choice that the user can change.

Keep rule provenance separate from evidence provenance. Label Semrush estimates, first-party data, supplied exports, manual observations, and model judgments distinctly in every output.

## Inputs

Collect only what the user has not already supplied:

- The user's domain.
- Any known business competitors.
- The market and regional database. **Configurable default:** Use the US only when the user gives no geographic context.
- The goal: keyword discovery, content planning, backlink opportunities, channel benchmarking, or a complete comparison.

Use the user's goal to run only the necessary modules. **Configurable default:** A complete comparison uses all five.

## Official Semrush MCP workflow

For every MCP branch, follow discovery tool → `get_report_schema` → `execute_report`. Copy current report names and parameters from discovery and schema results rather than relying on memory.

Use these verified routes:

| Module             | Discovery tool         | Report                                | Purpose                                                                                                 |
| ------------------ | ---------------------- | ------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| Search competitors | `competitors_research` | `domain_organic_organic`              | Organic competitors, relevance, shared keywords, and traffic estimates                                  |
| Keyword gap        | `competitors_research` | `domain_domains`                      | Shared, missing, untapped, and weak keyword evidence across up to five domains total                    |
| Content gap        | `organic_research`     | `resource_organic_unique`             | Top organic pages, keyword counts, traffic, and traffic share                                           |
| Page enrichment    | `organic_research`     | `resource_organic`                    | Keywords and rankings for a shortlisted domain, subfolder, or URL                                       |
| Backlink gap       | `competitors_research` | `backlinks_matrix`                    | Referring domains shared across multiple targets                                                        |
| Backlink detail    | `backlinks_research`   | `backlinks_refdomains`                | Authority Score, backlink counts, and first/last-seen evidence for one target                           |
| Backlink context   | `backlinks_research`   | `backlinks`                           | Source page, target page, anchor, response code, and link attributes for a shortlisted referring domain |
| Traffic comparison | `traffic_overview`     | `summary` and, when needed, `sources` | Cross-domain traffic and channel estimates                                                              |
| Paid search        | `paid_search_research` | `resource_adwords`                    | Paid keywords, positions, CPC, and traffic estimates                                                    |

Before the first `execute_report` call, tell the user that Semrush MCP queries consume API units. **Configurable default:** Start with the fields required for the decision and a limit of 30–50 rows. Expand or paginate only when the first result set is insufficient.

`traffic_overview` requires the corresponding Trends subscription. If access is unavailable, use a supplied Semrush Trends export or mark the traffic comparison unavailable. Do not substitute organic-search estimates for total traffic or channel data.

If authentication, access, units, a report, or a required field is unavailable, stop that branch and state what is missing. Never invent a replacement metric.

## Fallbacks

**Configurable default:** Use the strongest available source in this order and label it. Prefer more authoritative user-supplied first-party evidence when available.

1. Official Semrush MCP reports.
2. User-supplied Semrush exports.
3. The user's connected Google Search Console data or export for their own site, plus manual SERP inspection for competitors.
4. User-supplied competitor URLs or backlink exports.

Keep Semrush estimates, first-party data, manually observed facts, and model judgments distinguishable in the final output.

## Data-quality safeguards

Keep the returned rows as source evidence and build a separate analyzed shortlist. Never silently rewrite a query, URL, domain, metric, or report value.

- Screen keyword rows for explicit search operators such as `inurl:`, broken encoding, duplicates, obvious misspellings, and off-topic queries before recommending them. Exclude a row only when it is irrelevant to the user's goal; record the screening rule and excluded count. Do not transfer a removed row's metrics to a corrected spelling.
- Inspect a competitor page's URL, topic, page type, and relationship to the user's audience before treating it as a content opportunity. Keep autogenerated, off-topic, unsafe, or brand-inappropriate pages out of the action list while recording that they were excluded from analysis.
- If a valid field or operation discovered in the report schema is rejected during execution, do not keep retrying or claim that the server-side filter was applied. Request the smallest useful result set and perform the equivalent transparent client-side filtering when possible; otherwise mark that branch incomplete.
- Preserve raw report rows separately from model-assisted relevance, clustering, safety, and prioritization judgments.

## Module 1: Discover and select search competitors

**Semrush-supported guidance:** Identify organic competitors from shared rankings, then compare them with the user's direct, indirect, and brand competitors rather than relying on intuition alone.

Run `competitors_research` → `domain_organic_organic` for the user's domain. Review competitor relevance, shared keyword count, and organic traffic estimates.

Compare the results with the user's known competitors and flag:

- Business competitors with little organic overlap.
- Search competitors the user did not name.
- Domains with unusually strong overlap in the target market.

Let the user select competitors when they have a preference. Otherwise, choose the smallest relevant comparison set that answers the question. **Configurable default:** Start with three for a manageable analysis and expand to four when the additional domain represents a meaningfully different competitor or changes the conclusion.

Evaluate candidate relevance using shared queries, target audience, market, search intent, and page types. Do not require a self-reported competitor to appear in an arbitrary top-10 list. If a business competitor has limited search overlap, explain the distinction instead of removing it silently.

## Module 2: Find keyword gaps

Run `competitors_research` → `domain_domains`. **MCP contract requirement:** The report supports up to five domains total, so compare the user's domain with no more than four competitors in one request.

Construct the requested set using the current schema operations:

- **Missing across every selected competitor:** list the competitor domains first with intersection (`*`) signs and the user's domain last with a difference (`-`) sign.
- **Untapped across any selected competitor:** begin with one competitor using intersection (`*`), add other competitors with union (`+`), and subtract the user's domain with difference (`-`).
- **Shared:** use intersection (`*`) for every compared domain.
- **Weak:** retrieve shared keywords and compare the returned position columns; label a keyword weak only when the user ranks and selected competitors rank higher.

“Missing” always refers to all competitors included in that request. Do not hardcode “all three.” Preserve the domain order so each position column remains attributable.

Use only filters that serve the user's goal. Available report evidence includes position, volume, CPC, competitive density, trend, and generic Keyword Difficulty. The tested public MCP does not return Personal Keyword Difficulty for this report.

When server-side display filters fail despite appearing in the discovered `domain_domains` schema, retrieve only the smallest useful row set and screen it client-side under the data-quality safeguards above. State that the cleanup was applied after retrieval and preserve the original values.

**Semrush-supported guidance:** For a site that is not well known or has not built much authority, KD 0–49 may be offered as a starting preset. Preserve that scenario and state that the range is adjustable. Do not infer a different cutoff from Authority Score. Treat volume ranges as optional user filters, not definitions of value. Prioritize relevance, intent, business value, attainability, and first-party demand together.

Return as many relevant rows as the decision requires. Do not promise a predetermined number of opportunities. Cluster shortlisted keywords by shared intent and SERP overlap, and label clustering as model-assisted analysis rather than a field returned by this report.

## Module 3: Find content gaps

Run `organic_research` → `resource_organic_unique` for each selected competitor and the user's domain. **Configurable default:** Start with a small set sorted by traffic and compare:

- Topics where a competitor has a strong page and the user has no relevant page.
- Topics where both have a page but the user's page underperforms.
- Areas where a competitor demonstrates broader topical coverage.

Do not assume the top 20 pages or a fixed number of recommendations is always appropriate. Expand only when the initial pages do not represent the competitor's relevant content.

For shortlisted pages, use `resource_organic` with the exact URL when keyword-level enrichment is needed. Keep page format and topical-depth classifications as manual or model judgments.

Apply the data-quality safeguards before recommending a competitor page. A high-traffic or high-ranking autogenerated, off-topic, or brand-inappropriate URL is evidence about the raw report, not automatically a useful content gap.

Describe coverage depth with the observed page and topic evidence. Do not use a fixed “five competitor pages versus one user page” rule to declare a cluster gap.

## Module 4: Find backlink gaps

Run `competitors_research` → `backlinks_matrix` with the user and selected competitors as targets. Preserve the target order and map every returned backlink bucket to its domain before filtering.

For a true gap, require the user's backlink bucket to equal zero and at least one selected competitor bucket to be greater than zero. If the current execution contract supports only equality filters reliably, filter the user's bucket with `equals 0`, then either exclude `equals 0` from every competitor bucket for an all-competitor intersection or select rows with any competitor bucket above zero client-side. Do not infer a gap from match count alone, and do not depend on a `greater_than` operation unless both the current schema and a small execution test accept it.

Use `backlinks_research` → `backlinks_refdomains` when a shortlisted domain needs single-target aggregate detail such as Authority Score, backlink count, or first/last-seen dates. Before calling a row a direct prospect, use `backlinks_research` → `backlinks` for at least one linked competitor with the referring domain filter when the current schema supports it. Inspect the returned source URL, source title, target URL, anchor, response code, and link attributes. A matrix row without relevant editorial context is only a candidate, not an outreach recommendation.

**Industry heuristic informed by Semrush methodology:** Evaluate prospects using:

- Topical and audience relevance.
- The page and editorial context in which competitors were linked.
- Evidence that the source is legitimate and active.
- Whether the user has an asset that deserves the same link.
- Authority Score as one quality signal, not an automatic pass/fail threshold.

Do not require Authority Score 30+, a 12-month recency window, or links to a fixed number of competitors. Let the evidence and niche determine whether a prospect is worthwhile.

Separate the output into:

- **Direct prospects:** relevant pages or domains where the user's asset could credibly be added.
- **Relationship patterns:** recurring authors, publishers, journalists, or communities worth understanding.

## Module 5: Compare traffic and channel strategy

**Semrush-supported guidance:** Compare the channels competitors use to reach the same audience, but measure only channels relevant to the user's decision.

Run `traffic_overview` → `summary` for side-by-side traffic and channel estimates across up to five domains. Use `sources` only when a channel requires detailed source analysis.

Use `paid_search_research` → `resource_adwords` for Semrush paid-search estimates. Manual search observations may supplement the report but must be labeled anecdotal and location/time dependent.

For newsletters, social accounts, communities, podcasts, or video channels, inspect first-party pages where possible. Do not present search snippets, follower counts, or subscriber claims as Semrush MCP data.

Name material channel differences without assuming the user should copy every competitor channel.

## Shared prioritization layer

**Configurable prioritization framework:** Combine findings from the selected modules and rank them using:

- **Relevance:** fit with the user's audience, market, goal, and search intent.
- **Evidence strength:** direct first-party evidence, Semrush data, manual observation, or model inference.
- **Feasibility:** content, technical, relationship, and operational requirements.
- **Expected value:** Semrush traffic or traffic-value estimates, first-party conversion evidence, and strategic value.

Do not promise fixed time-to-impact ranges. Do not describe Semrush estimated traffic or traffic value as revenue. Estimate revenue only when the user supplies conversion rates and customer or transaction value, and show the calculation and assumptions.

## Output

**Configurable output default:** Return one prioritized action list followed by concise evidence tables for the modules used.

| Priority | Gap type        | Evidence                                                                                         | Competitor reference | Recommended action                                                            | Feasibility | Expected value                         | Confidence |
| -------- | --------------- | ------------------------------------------------------------------------------------------------ | -------------------- | ----------------------------------------------------------------------------- | ----------- | -------------------------------------- | ---------- |
| 1        | Content refresh | Competitor page ranks for the shared cluster while the user's existing page has weaker positions | Exact competitor URL | Refresh the existing page around the demonstrated intent and missing evidence | Medium      | Semrush-estimated opportunity, labeled | High       |

For every recommendation:

- Name the competitor domain, URL, referring domain, or channel asset that supports it.
- Report actual returned values with their source and date or database when available.
- Separate an underperforming existing asset from a genuinely missing asset.
- Mark unavailable fields rather than estimating them silently.
- Explain model-inferred clusters, page types, relevance, and priorities as judgments.
- Summarize material noise, safety, and relevance filters, including how many rows were excluded and why.

## Sources

Methodology:

- [How to do digital marketing competitor analysis](https://www.semrush.com/blog/how-to-do-competitor-analysis-in-digital-marketing/)
- [Keyword gap analysis](https://www.semrush.com/blog/keyword-gap-analysis/)
- [How to find competitor backlinks](https://www.semrush.com/blog/competitor-backlinks/)
- [Keyword research for SEO](https://www.semrush.com/blog/keyword-research/)

Technical contract:

- [Semrush MCP documentation](https://developer.semrush.com/api/introduction/semrush-mcp/)
- [Semrush Domain vs. Domain report](https://developer.semrush.com/api/seo/domain-reports/)

When presenting a specific threshold or recommendation as Semrush-supported, cite the article that states it and preserve the scenario or qualification attached to it.

---

# ==============================================================================
# Semrush Master SEO Suite Skill: content-brief
# Description: Turn one target keyword into a content brief a writer can ship — intent, audience and angle, SERP context, title and meta description, outline, FAQs, scope guidance, and an internal linking plan. Use when the user asks for a content brief, a blog outline, what to write about a keyword, or how long an article should be.
# ==============================================================================

# Content brief

This skill turns one target keyword into a content brief that a writer can use to ship a publish-ready article. It is opinionated about what belongs in a brief and what does not. A good brief sets the scope, frames the angle, and gets out of the way.

A brief should not write the article for you. Over-specified briefs read like compliance checklists and produce content that ranks like compliance checklists. The job is to give the writer enough context to make real decisions, not enough specification to remove the decisions.

## Before you start

Ask for these inputs once.

- **Target keyword.** One primary keyword per brief. If the user gives a list, choose with the user or prioritize by relevance, business value, intent fit, attainability, and SERP evidence. Do not default to the highest-volume term.
- **Domain.** Optional but improves results by exposing relevant existing pages, rankings, and internal-link destinations. Do not claim that the tested public MCP returns personalized keyword difficulty for a supplied domain.
- **Whether the Semrush MCP is connected.** This unlocks Semrush keyword and organic reports for live SERP data. If it is not connected, you can still write the brief, but the SERP analysis should be labeled manual or directional. The Semrush MCP connects through Semrush's own auth flow, so there is no API key to paste.
- **Target audience.** A brief without an audience definition produces content that talks to no one. Ask once if the user has a written ICP, content guidelines, or audience notes. If not, ask for two sentences on who the reader is.
- **Goal.** Rank for traffic, support an existing campaign, build a topical hub, refresh an underperforming page. The goal changes the brief.

## How to use the Semrush MCP

Use Semrush MCP only.

The callable MCP tool names are the research entry points plus schema execution. Report/product names such as Keyword Overview and Keyword Magic Tool are selected through the schema flow, not called directly as tools.

- Use `keyword_research` → `phrase_this` for available generic keyword metrics such as volume, generic KD, intent, and CPC. The tested schema has no domain input, PKD field, or SERP-feature field.
- Use `keyword_research` → `phrase_related` and `phrase_questions` for related and question-format keywords. These reports provide keyword rows, not Keyword Magic Tool groups, automatic clusters, or an outline.
- Use `keyword_research` → `phrase_organic` with `positions_type: organic` for ranking URLs. Use `positions_type: all` only when feature-position rows are intentionally required, and keep those rows separate from organic rankings. Preserve every raw row, but deduplicate identical URLs for page-review and format-count purposes while recording every returned position. Do not attribute word count, page traffic, page-level referring domains, or Authority Score to this report.

Interpret report output conservatively:

- Preserve numeric intent and SERP-feature codes exactly as returned. Map a code to a human-readable label only when the current discovered schema or official documentation supplies that mapping. Otherwise, show the raw code as unresolved and keep any manual intent or feature classification separate as a model inference or observation.
- Screen related and question rows for duplicates, explicit search operators, broken encoding, obvious misspellings, and off-topic terms before using them in the brief. Preserve the original rows, state the screening rule and excluded count, and never assign a removed row's metrics to a corrected spelling.
- When two Semrush reports disagree, retain both values with their report name, database, target, and available date or snapshot context. Do not silently merge them or choose the more favorable value. Explain which value, if any, is used for the decision and why; otherwise mark the metric inconsistent.

The canonical workflow stays the same: discovery via Semrush MCP `keyword_research` or `organic_research` → `get_report_schema` for the specific report → `execute_report` with the parameters.

If a structured SERP Analysis artifact is supplied, consume its keyword context, intent, feature map, ranked URLs, evidence availability, format distribution, gaps, and confidence instead of rerunning the same research. Otherwise, build that evidence with the reports above and fetch additional domain or URL evidence only when needed. Label manual inspection, format classification, gap detection, clustering, and outline decisions as analyst/model judgments rather than returned Semrush fields.

## MCP access and cost guardrails

- Before the first `execute_report` call, tell the user that Semrush MCP queries consume API units. Request only the fields needed, use the smallest result limit that answers the question, and expand only after reviewing the first batch. Never request all rows by default.
- If authentication is incomplete, a required tool, report, schema, or field is unavailable, or execution fails because of access or units, stop that MCP branch. State what is unavailable and which parts of the brief are affected, then use the strongest fallback below. Never invent or silently substitute missing Semrush metrics.

## Fallback ladder

Use the strongest available data source and state which one you used.

1. Semrush MCP keyword, SERP, and URL/domain reports.
2. Semrush UI exports supplied by the user.
3. Manual SERP inspection in the target country.
4. User-provided competitor URLs and first-party audience notes. Label missing metrics as unknown rather than guessing.

## Evidence contract

Keep source provenance and confidence separate. Use these labels for material inputs and recommendations:

- **Semrush data:** A value returned by a named MCP report. Include the report name.
- **Semrush-supported guidance:** An editorial recommendation supported by a linked Semrush source. Do not present it as a search-engine requirement.
- **User-provided:** First-party goals, audience knowledge, conversion evidence, constraints, or approved sources.
- **Manual observation:** A directly inspected SERP or page characteristic that was not returned by the MCP.
- **Model inference:** A recommendation derived from the available evidence, such as format, angle, grouping, or outline structure.
- **Configurable default:** A starting scope chosen for usability rather than a universal SEO rule.

In the user-facing brief, show provenance where it changes how a claim should be trusted. Keep the labels compact in an evidence or rationale note instead of tagging every sentence. Rate confidence separately as high, medium, or low and state the missing evidence when it lowers confidence.

## The brief structure

A working brief has these eight sections. Anything else is optional.

1. Target keyword and intent
2. Audience and angle
3. SERP context (top 10 analysis)
4. Title and meta description
5. Outline (H1, H2s, H3s)
6. Scope guidance
7. Linking plan (internal and external)
8. Style and voice notes

Run them in order. Each section feeds the next.

---

## 1. Target keyword and intent

Capture the primary keyword and the available `phrase_this` metrics, such as volume, generic KD, CPC, and the raw intent value. Mark unavailable fields as unknown and keep each value tied to its Semrush report. Do not attribute SERP features to `phrase_this`. The brief opens with the keyword so the writer understands the proposed search target before reading anything else.

Classify intent as informational, navigational, commercial, or transactional only when the returned code has a verified mapping or when live SERP evidence supports a separate model judgment. Label which path was used. The format the writer should produce changes by intent.

- Informational intent often supports a guide or article, but confirm the format against the live SERP.
- Commercial intent often supports comparisons, alternatives, reviews, or pricing context.
- Transactional intent often points to a product, category, service, or pricing page. Recommend the appropriate page type rather than automatically stopping the workflow.
- Navigational intent often points to a product or brand page. Mixed or fractured intent is possible, so use the observed SERP distribution before deciding.

Add only secondary keywords that the same page can satisfy without mixing incompatible intents. Choose them from Semrush rows plus transparent intent and SERP-overlap analysis; do not promise that the page will rank for every included term.

## 2. Audience and angle

Two short paragraphs. No more.

The audience paragraph names who the reader is, what they already know about the topic, and what they need from the article. "Senior SEO at a B2B SaaS, has read three guides on this already, wants the part nobody else covers" is useful. "Marketers" is not.

The angle paragraph names the page's hook. What does this article say that the top 10 do not? If you cannot answer that in one sentence, the brief is not ready. Generic coverage of the topic loses to the existing top 10, which already cover the topic.

Possible angles:

- A first-party data point (a survey, an experiment, a tool result the writer can cite).
- A contrarian read (the conventional advice is wrong here, and we can prove it).
- A more specific scope (the top 10 are generic, ours is for a specific industry or use case).
- A more useful format (the top 10 are walls of text, ours is a tool, calculator, template, or checklist).

## 3. SERP context

Pull the top 10 organic results for the primary keyword via the Semrush MCP or by inspecting the SERP directly.

For a representative set of ranking results, capture:

- URL
- Page type (guide, listicle, comparison, calculator, product page)
- Word count only when it can be measured directly; label it as descriptive competitor evidence, not a target or ranking factor
- Notable angle or differentiator
- Whether the page is part of a topical hub on its site

Also capture which SERP features appear when they can be verified through mapped `phrase_organic` codes or direct SERP inspection: featured snippet, PAA boxes, video carousel, shopping results, and AI Overview. Never guess a feature name from an unmapped numeric code. Use verified features to identify eligible formats and likely searcher needs. Do not assume a fixed answer length or claim that an AI Overview always reduces clicks; describe only what the observed evidence supports.

Common patterns to flag for the writer.

- If one format dominates, note the strength of that pattern and whether an alternative format could satisfy the same intent better.
- If ranking pages show a consistent depth or scope, use that as descriptive context while defining the coverage the reader needs. Do not convert competitor word counts into a ranking requirement.
- If one site holds several results, record the concentration as an observation. Do not treat it alone as proof that the site owns the topic.

## 4. Title and meta description

Two title candidates, one meta description.

Titles:

- **Semrush-supported guidance:** Aim for 550 pixels or fewer, typically 50 to 60 characters, to reduce truncation or rewriting risk. Search engines and AI systems do not enforce a maximum, so use a preview rather than treating the range as a hard failure.
- Make each title descriptive, concise, and aligned with the page's actual topic and intent.
- Include the primary keyword once and naturally when it accurately communicates the topic. Do not stuff related variants.
- Add a value signal such as the audience, scope, evidence, or format only when the page delivers it.
- Propose different defensible angles so the user can choose. Keep the title and H1 similar enough to communicate the same page topic without requiring an exact match.

Meta description:

- **Semrush-supported guidance:** Aim for no more than 135 characters to reduce truncation risk across devices. Treat this as an editorial target, not a ranking factor or hard validation failure.
- Summarize the page accurately and give the searcher a useful reason to visit.
- Include the primary keyword or a close variant naturally when it improves relevance and clarity.
- Address the observed search intent and consider answering the core question when a concise answer is useful.
- Preview the result because device width, character width, query bolding, and search-engine rewriting affect the displayed snippet.

Do not withhold a useful answer merely to manufacture a click. The title and description must represent what the page actually delivers without misleading or clickbait framing.

## 5. Outline

The outline is the spine of the brief. Get this right and the writer can do the rest.

Build the outline from three sources.

- SERP analysis. Identify recurring subjects and meaningful gaps, then decide which belong in this page based on audience and intent. Do not copy competitor headings automatically.
- People Also Ask. Use relevant questions as research inputs; include them only when they help satisfy the page's purpose, not as automatic H2 or FAQ entries.
- Semrush keyword rows. Group related terms through transparent intent and SERP-overlap analysis, then use the resulting topics as outline evidence. Do not imply that the MCP returns semantic clusters or that a fixed number of terms maps to one heading.

Recommend one clear H1 that describes the page, addresses its primary intent, and is consistent with the title's topic. **Semrush-supported guidance:** Start with one H1 for the main title, then use H2s for main sections and H3s for subsections. Treat one H1 as an editorial and structural recommendation, not a ranking guarantee or automatic failure condition.

Make headings clear, direct, and descriptive. Aim for fewer than 60 characters when practical, but do not sacrifice clarity to meet the target. Concise labels such as "Pricing" are valid when they unambiguously describe the section. Focus each heading on one topic or idea.

Include the primary keyword in the H1 and relevant secondary keywords or questions in H2s and H3s when they fit naturally. Put the reader first; do not force exact-match wording. Use the H1 and first H2 to address the primary intent, then use later headings for relevant supporting intents.

Use H3s as genuine subsections directly under an H2, not merely to create visual rhythm. Keep the hierarchy logical and consistent.

**Configurable default:** Give each outline entry 1 to 3 lines of notes covering what the section should address, any specific source to cite, and any data point to include. Avoid drafting the section itself. The writer needs structure, not prose.

## 6. Scope guidance

Define the questions, evidence, examples, and decisions the page must cover to satisfy the audience and intent. Competitor length may be reported as descriptive SERP context when it was measured directly, but never turn it into a minimum, maximum, ranking guarantee, or padding formula.

If the writer requests a planning range, make it a clearly labeled editorial estimate based on the approved outline and expected depth. Explain that useful completeness matters more than matching a competitor's word count.

## 7. Linking plan

Internal links.

- Identify relevant destinations before the writer starts. Pull from the user's existing site via Semrush organic reports, a supplied export, or a manual sitemap.
- Plan both directions: links from the new page to contextually related existing pages, and links from relevant existing or authoritative pages to the new page.
- **Semrush-supported guidance:** Aim for at least two or three incoming internal links to each new piece of content. Treat this as an editorial aim, not an automatic failure condition. Recommend outgoing internal links based on contextual relevance rather than a fixed count.
- Use pillar-to-cluster and cluster-to-pillar links when they reflect the site's actual architecture. Do not automatically require a homepage or pillar link.
- Use concise, descriptive anchor text—ideally five words or fewer. Exact-match internal anchors are acceptable when relevant, but avoid keyword stuffing and generic anchors such as "click here" or "this page."

External links.

- Identify relevant, credible, and professional external sources needed to substantiate claims or provide useful context.
- **Configurable source-quality default:** Prefer government sources, original research, primary product documentation, and credible industry publications when available. Do not treat every aggregator as automatically unacceptable; evaluate the actual source and evidence.
- Do not impose a fixed external-link count. Use concise, descriptive anchor text and recommend a link only when it adds value for the reader.
- Avoid clickbait, low-quality information, low-quality directories or bookmark sites, and any link scheme intended to manipulate rankings.
- Normal editorial links to trusted sources do not need a special relationship attribute. Use `rel="nofollow"` when the site should not be endorsed or associated with. Mark sponsored or affiliate links with `rel="sponsored"` or `rel="nofollow"`; do not ban them categorically.

## 8. Style and voice notes

Three to five bullet points. Cover:

- Reading level (technical, mainstream, beginner).
- First-person, second-person, or none. Pick one and tell the writer.
- Examples policy. Real numbers and real names, or hypothetical placeholders.
- Banned phrases or AI tells the user has flagged before.
- House style links (a tone-of-voice doc, a style guide URL).

---

## How to report the brief

Output the brief as a single markdown document. Use H2 section headings matching the eight sections above. Include a "Notes for the writer" section at the bottom for anything that did not fit the structured sections.

Two rules for the brief itself.

- State actual values with their source. "Semrush `phrase_this`: volume 2,400, KD 38%, intent code 1 (mapping unresolved)" is useful when no verified mapping exists. "Decent target" is not.
- Suggest concrete sources for every data point you cite. A brief that says "according to a recent study" without naming the study is asking the writer to hallucinate.
- Label manual observations and model-generated recommendations, and add a short confidence note when incomplete evidence materially affects the proposed format, angle, or outline.

Keep the brief proportional to the topic's complexity and the writer's needs. Remove instructions that do not change the writer's decisions.

## Sources

This skill is grounded in the following Semrush editorial sources:

- [How to create content briefs](https://www.semrush.com/blog/content-brief/)
- [How to create a content outline](https://www.semrush.com/blog/content-outline/)
- [How to write a blog post](https://www.semrush.com/blog/how-to-write-a-blog-post/)
- [Keyword research for SEO](https://www.semrush.com/blog/keyword-research/)
- [What is search intent](https://www.semrush.com/blog/search-intent/)
- [What is a title tag?](https://www.semrush.com/blog/title-tag/)
- [What is a meta description?](https://www.semrush.com/blog/meta-description/)
- [What are heading tags?](https://www.semrush.com/blog/heading-tags/)
- [Internal links: ultimate guide and strategies](https://www.semrush.com/blog/internal-links/)
- [What is an external link?](https://www.semrush.com/blog/external-links/)
- [What is anchor text?](https://www.semrush.com/blog/anchor-text/)

Keep these articles as methodology references. Include article links in the user-facing brief only when the user asks for methodology citations or when a specific claim needs verification.

---

# ==============================================================================
# Semrush Master SEO Suite Skill: internal-link-audit
# Description: Audit internal linking to find orphan pages, broken internal links, crawl-depth problems, and weak anchor distribution, then plan the hub-and-spoke structure that fixes them. Use when the user asks about internal links, orphan pages, site architecture, crawl depth, or how to pass authority to priority pages.
# ==============================================================================

# Internal link audit

Audit a site's internal linking and produce an evidence-labeled remediation plan. Answer three questions:

1. Which important pages are difficult or impossible to reach through internal links?
2. Which internal links are broken, redirected, non-descriptive, or otherwise inefficient?
3. Which contextual links and hub relationships would make the architecture clearer?

Do not treat internal linking as a quota exercise. Recommend links only when the source, destination, and user journey are contextually related.

## Rule provenance

Keep these evidence classes distinct in the analysis and final output.

- **Semrush-supported guidance:** internal links help search engines discover pages, communicate hierarchy and context, and distribute authority. Semrush recommends descriptive anchors, relevant hub-and-spoke relationships, and supporting new content with contextual incoming links.
- **MCP contract requirement:** project-backed findings come only from reports and fields returned by the official Semrush MCP. A product-UI feature name is not an MCP report name.
- **Industry heuristic:** prioritization based on business importance, likely user impact, or remediation effort is analyst judgment unless backed by supplied first-party data.
- **User-configurable default:** limits, samples, and priority weights must adapt to the site's size, goals, and available data. Never turn them into universal SEO rules.

## Inputs

Ask once for:

- the root domain;
- the pages or page types most important to the business;
- any known migrations, redesigns, or architecture constraints;
- whether the user wants a full project-backed audit or a supplied-export/manual sample.

Do not ask the user to paste a Semrush API key. The official MCP uses Semrush authentication.

## Official Semrush MCP workflow

Use discovery and schema retrieval before every report whose parameters are not already known.

1. Call `projects`.
2. Discover `list_projects`, retrieve its schema, execute it, and match the requested domain exactly. Confirm that `siteaudit` is activated.
3. Call `site_audit`.
4. Discover and execute `snapshots` with the project ID. Select the latest completed snapshot and retain its `snapshot_id` and finish date.
5. Execute `info` for crawl status, pages crawled, issue counts, redirect counts, and crawl-depth distribution.
6. Execute `meta_issues` to get the valid issue IDs and definitions. This is a catalog, not proof that every issue exists on the site.
7. Read the current issue counts from `info.defects`. For each relevant issue that has a nonzero count, execute `issue_details` with the project ID, issue ID, snapshot ID, and a controlled limit. Paginate only as needed.
8. Use `page_list` and then `page_info` only when an exact crawled URL needs page-level inspection.

The tested public MCP exposes issue-based Site Audit reports, not a literal **Internal Linking thematic report**. Relevant issue IDs discovered during the live contract test included broken internal links, orphaned sitemap/Google Analytics pages, page crawl depth, pages with only one internal link, redirect chains, permanent and temporary redirects, nofollow internal links, links with no anchor text, and non-descriptive anchors. Always rediscover the live catalog instead of hardcoding those IDs as a permanent contract.

Projects access is read-only. Never promise to create a project, change crawl settings, connect Analytics, or run a new audit. If no matching project or completed snapshot exists, state that limitation and use the fallback ladder.

## Access and evidence guardrails

- Tell the user before execution that Semrush queries may consume API units. Start with the smallest result set that can establish the issue, then expand when the user wants exhaustive rows.
- An empty `issue_details` response means the selected snapshot has no returned occurrences for that issue. Do not turn it into a tool failure or invent examples.
- A missing project, inactive Site Audit tool, missing snapshot, unavailable field, or execution error ends only that data branch. Explain what cannot be established.
- Do not infer sitewide coverage from a sample, sitemap alone, or manually supplied URL list.
- Do not claim that Site Audit returns organic traffic, conversions, keyword volume, anchor distribution, or a complete inbound-link graph unless the executed report actually contains those fields.

## Fallback ladder

Use the strongest available source and name it in the output.

1. Existing Semrush project with a completed Site Audit snapshot.
2. User-supplied Semrush Site Audit exports.
3. Crawler export plus sitemap and, if supplied, Analytics or Search Console landing-page data.
4. Sitemap and a manual sample centered on the user's important pages.
5. User-provided URL list.

Label levels 3–5 as sampled unless the supplied data demonstrably covers the full site.

## Workflow

### 1. Establish coverage and architecture

Record:

- domain and selected snapshot date;
- audit status and pages crawled;
- available depth distribution;
- important pages supplied by the user;
- data sources and coverage limitations.

Infer the architecture only from observed navigation, URLs, sitemaps, or supplied documentation. A flat distribution does not by itself prove that search engines cannot understand the site.

### 2. Find orphaned or underlinked pages

An orphan page has no crawlable incoming internal link in the dataset used to identify it. Site Audit may expose separate orphan issues based on sitemap or connected Analytics data; report the source because those populations differ.

For each returned URL, determine whether the page should be:

- linked from contextually related pages or an appropriate hub;
- consolidated or redirected to a current equivalent;
- intentionally excluded from search; or
- removed, subject to content, traffic, conversion, and backlink review.

Semrush's editorial guidance suggests aiming for two or three contextual incoming links when publishing new content. Treat that as an editorial aim, not an automatic failure threshold for every existing URL and not a promise of ranking improvement.

Do not call a page a high-traffic orphan unless first-party or executed Semrush data actually establishes its traffic.

### 3. Review broken links and redirects

For every occurrence returned by `issue_details`, retain the source URL, destination URL when present, HTTP status or issue information when present, issue ID, and snapshot date.

Recommend one of:

- update the source link to the correct live destination;
- redirect the obsolete destination when a true replacement exists and broader inbound references justify it;
- remove the link when no useful destination exists;
- update internal links to the final URL when they traverse avoidable redirect chains.

Use a 301 or 308 for a permanent move and a 302 or 307 for a temporary move. Do not claim that temporary redirects inherently fail to pass link equity.

### 4. Review crawl depth

Use `info.depths` for the distribution and the current depth issue from `info.defects` plus `issue_details` for affected URLs. Semrush Site Audit may flag pages that require more than three clicks, but this is a product check, not a universal ranking law.

Prioritize depth changes when the user identifies the page as important or when supplied first-party evidence shows meaningful demand or business value. Do not impose keyword-volume cutoffs or require every important page to be linked from the homepage.

### 5. Review anchor and nofollow issues

Use the discovered issues for missing anchors, non-descriptive anchors, and internal nofollow links when they have current occurrences.

- Prefer concise anchor text that describes the destination in natural language.
- Avoid generic text such as “click here” when a descriptive phrase would help users understand the destination.
- Do not flag exact-match internal anchors merely because they are exact match. Review repetition, context, and readability.
- Do not claim a destination's complete anchor distribution unless the data source provides it.
- Review internal `nofollow` case by case. Do not say the attribute categorically prevents all value from flowing or automatically order its removal.

### 6. Recommend contextual hubs and links

Identify hub-and-spoke opportunities from observed topical relationships, navigation, and supplied content data. A hub should organize a meaningful topic for users; it is not automatically the URL with the most internal links.

For every proposed link, name:

- the source URL;
- the destination URL;
- why the relationship is useful;
- a descriptive anchor suggestion;
- the evidence source;
- confidence.

Do not require a fixed number of sideways links, a homepage link for every hub, or a new pillar page for every cluster.

## Output

Start with an evidence summary:

| Evidence class     | Source                           | Coverage                       | Snapshot or date | Limitations                   |
| ------------------ | -------------------------------- | ------------------------------ | ---------------- | ----------------------------- |
| Semrush Site Audit | Project and snapshot             | Full crawl or configured crawl | Date             | Crawl limits and integrations |
| User data          | Analytics/export/sitemap         | State actual scope             | Date             | Missing fields or date range  |
| Manual observation | Reviewed URLs                    | Sample                         | Date             | Not sitewide                  |
| Model inference    | Architecture/link recommendation | Derived                        | Date             | Requires human validation     |

Then provide a prioritized remediation table:

| Priority | Issue | Source URL | Destination or affected URL | Evidence | Recommended action | Confidence |
| -------- | ----- | ---------- | --------------------------- | -------- | ------------------ | ---------- |

Prioritize using observed business importance, severity, scale, and effort. If the user has not supplied business or performance data, say so and avoid pretending that priority equals expected traffic or revenue impact.

End with:

1. **Fix now:** confirmed defects affecting important pages or navigation.
2. **Improve next:** well-supported contextual-link or architecture opportunities.
3. **Validate first:** sampled, inferred, or integration-dependent findings.
4. **Unavailable evidence:** reports or fields the audit could not access.

## Sources

Semrush methodology:

- [Internal Links: Ultimate Guide + Strategies](https://www.semrush.com/blog/internal-links/)
- [9 Common Internal Linking Mistakes](https://www.semrush.com/blog/internal-linking-mistakes/)
- [Orphan Pages: How to Find and Fix Them](https://www.semrush.com/blog/orphan-pages/)
- [Website Architecture: Best Practices for SEO](https://www.semrush.com/blog/website-structure/)

Primary technical reference:

- [Google Search Central: Redirects and Google Search](https://developers.google.com/search/docs/crawling-indexing/301-redirects)

---

# ==============================================================================
# Semrush Master SEO Suite Skill: keyword-research
# Description: Run a keyword research workflow on a topic or domain — existing rankings, keyword ideas from a seed, intent classification, filtering by volume, difficulty, CPC and business value, then clustering by topic. Use when the user asks for keyword research, keyword ideas, search volume or keyword difficulty, or which keywords to target.
# ==============================================================================

# Keyword research

This skill runs a real keyword research workflow on a topic or domain, in the order a working SEO would tackle it. Each step has a clear input, a clear output, and a Semrush MCP call where one fits.

The workflow is intentionally weighted toward keywords that drive conversions, not keywords that look big in a screenshot. A 50-volume term that closes deals beats a 50,000-volume term nobody buys from.

## Before you start

Ask for these inputs once. Do not skip this step. The research you run for a 10-page SaaS site is not the research you run for a 50,000-product ecommerce store.

- **Topic or seed keywords.** What is the user actually trying to rank for? "SEO tools" is a topic. "Best SEO tools for solopreneurs" is closer to a real query.
- **Domain.** Optional. Use it for existing-ranking research, competitor comparison, and business-context checks when the selected report accepts a domain. The tested public Semrush MCP keyword reports return generic Keyword Difficulty (KD), not personalised keyword difficulty (PKD).
- **Whether the Semrush MCP is connected.** This unlocks Semrush keyword reports for live volume, difficulty, intent, CPC, and SERP feature data. If it is not connected, you can still classify intent, but the metrics should be marked unknown rather than guessed. The Semrush MCP connects through Semrush's own auth flow, so there is no API key to paste.
- **Whether the user has Google Search Console data available.** GSC reveals queries and pages already receiving impressions and clicks. Use it to identify opportunities relative to the site's own performance rather than imposing one universal position, impression, or click threshold. If GSC is unavailable, ask for an export or continue with Semrush index data and disclose the limitation.
- **Goal.** Brand awareness, lead generation, direct sales, or AI search visibility. The goal determines which keywords matter and how to prioritise.

## How to use the Semrush MCP

Prefer the MCP over manual brainstorming when it is connected. Use Semrush MCP only. The canonical workflow:

1. Call the relevant discovery tool to list the reports currently exposed by the MCP.
2. Call `get_report_schema` for the exact report identifier returned by discovery.
3. Call `execute_report` with the parameters from the schema.

The MCP discovery tools relevant to this workflow are `keyword_research`, `organic_research`, and `competitors_research`. Use `get_report_schema` and `execute_report` after discovery. Do not substitute Semrush product-UI names for public MCP report identifiers.

- Use `keyword_research` → `phrase_this` for one keyword's volume, CPC, competition, intent, trend, and generic KD. Its tested schema has no domain input and no PKD field.
- Use `keyword_research` → `phrase_related` and `phrase_questions` for expansion. These reports return keyword rows and metrics, not Keyword Magic Tool groups, subgroups, or automatic clusters.
- Use `keyword_research` → `phrase_organic` with `positions_type: organic` for the ranked organic URLs. Use `positions_type: all` only when feature-position rows are intentionally required; keep those rows separate from organic rankings and do not count repeated feature/organic URLs as separate competitors. Do not assign human-readable feature names unless the current discovered schema or official documentation supplies the mapping.
- Use `competitors_research` → `domain_domains` for Keyword Gap comparisons. The tested report accepts domains directly and does not require a Semrush project.
- Use `organic_research` → `resource_organic` for the keywords and pages an existing domain or URL ranks for. Verify its schema before execution.

Legacy SEO API-style keyword reports may return intent as numeric codes rather than labels. Decode only the documented values: `0` = Commercial, `1` = Informational, `2` = Navigational, and `3` = Transactional. Treat comma-separated values such as `1,0` as mixed intent, preserve the raw value in the evidence layer, and never guess an unfamiliar or missing code.

## Report interpretation and data quality

Apply these rules to every candidate source, including seed metrics, related terms, questions, existing rankings, Keyword Gap rows, supplied exports, and GSC data:

- Preserve raw report rows separately from the analyzed shortlist. Normalize capitalization and whitespace and remove exact duplicates, but never rewrite a query, URL, code, or metric in the evidence layer.
- Screen for explicit search operators, broken encoding, malformed tokens, obvious misspellings, and terms unrelated to the user's topic, audience, market, or goal. Record the screening rule and excluded count when cleanup materially changes the set. Do not transfer a removed row's metrics to a corrected spelling.
- Preserve numeric SERP-feature codes exactly as returned. Translate a code only when the current discovered schema or official documentation provides its meaning; otherwise label it unresolved. Keep any manual feature classification separate as a manual observation or model judgment.
- Treat `phrase_organic` rows with `position_type: -1` as traditional organic positions in the tested contract. Preserve every raw row, but deduplicate identical URLs for page-review and competitor-count purposes while recording every returned position. When `positions_type: all` returns additional feature-position rows, do not mix those rows into the organic top 10 or count duplicate URLs more than once.
- When two reports disagree, retain both values with the report name, database, target, and available date or snapshot context. Do not silently merge them or choose the more favorable value. Explain which value, if any, supports the decision and why; otherwise mark the metric inconsistent.
- If execution rejects a field or operation that appeared valid in the discovered schema, do not keep retrying or claim that the server-side filter ran. Request the smallest useful unfiltered result set and apply the equivalent transparent client-side filter when possible; otherwise mark that branch incomplete.

## MCP access and cost guardrails

- Before the first `execute_report` call, tell the user that Semrush MCP queries consume API units. Request only the fields needed, use the smallest result limit that answers the question, and expand only after reviewing the first batch. Never request all rows by default.
- If authentication is incomplete, a required tool, report, schema, or field is unavailable, or execution fails because of access or units, stop that MCP branch. State what is unavailable and which findings are affected, then use the strongest fallback below. Never guess missing keyword metrics.

## Fallback ladder

Use the strongest available data source and state which one you used.

1. Semrush MCP keyword and organic reports.
2. Semrush UI exports supplied by the user.
3. Google Search Console queries and pages.
4. Manual SERP inspection and first-party customer language. Label metrics as unknown rather than guessing.

## Research framework

Run these six steps in order. The list is priority-sorted so a finding in step 1 matters more than a finding in step 5.

1. Audit existing rankings
2. Pull keyword ideas from a seed
3. Classify search intent
4. Filter by the metrics that matter
5. Cluster by topic and intent
6. Prioritise by business value

End with a prioritised keyword plan. Each cluster should have one primary keyword and only the supporting variants justified by shared intent and SERP overlap; there is no universal cluster size.

---

## 1. Audit existing rankings

The strongest signal here is what the site is already showing up for. Pages on page 2 of Google can often reach page 1 with light work, which is the cheapest traffic available.

If GSC is available, pull the Performance report and agree on a recent date range that matches the site's traffic level and decision cycle. Find queries or pages with meaningful impressions but relatively weak clicks or CTR, plus rankings near a result range the site can realistically improve. Make the filters configurable and state them in the output.

Semrush uses positions 11+, volume of at least 100, and KD 0–49 as one adjustable existing-ranking example. Offer that only as a named starting preset for a less-established site, never as the definition of a GSC opportunity.

For each candidate keyword, note the current position, the impressions, and the page that currently ranks. These are warm leads.

If Semrush MCP is available, use `phrase_this` or the current batch-keyword report discovered through `keyword_research` to retrieve generic KD and the other requested metrics. Do not claim that the public MCP has personalised difficulty or accepts a supplied domain for keyword-level personalisation.

Without GSC, use Semrush Organic Research on the user's domain to see similar ranking data from Semrush's index. Note this is index data, not direct Google data, and may lag GSC.

---

## 2. Pull keyword ideas from a seed

Start from a real seed term. A bad seed produces bad ideas. Pick the term a customer would actually type, not the marketing-friendly version. "Email validation" is a real seed. "Email deliverability optimisation platform" is not.

Use `keyword_research` to discover `phrase_related` and `phrase_questions`, then run each required report through `get_report_schema` and `execute_report`. They can return:

- Related terms
- Questions (who, what, where, when, why, how variants). These are the long-tail goldmine.
- Available metrics such as volume, generic KD, intent, CPC, trend, and relevance, depending on the live schema.

Start with the MCP's recommended exploratory limit of 30–50 rows per report. Expand only when the first batch does not cover the relevant intents, modifiers, questions, or competitor gaps. The appropriate collection size depends on the site's scope, goals, and available API units.

Apply the shared quality-control rules above before clustering. Do not discard a keyword merely because its volume is low or zero. Treat every exclusion as a model-assisted judgment rather than Semrush data.

A few filters cut the noise.

- **Questions only.** Question-format keywords drive AI Overview citations and PAA appearances. They tend to have lower volume but higher click value.
- **User-controlled difficulty.** For a newer or less-authoritative site, KD 0–49 can be offered as a Semrush-supported starting preset. Adjust it to the site's authority, topical relevance, and goals.
- **User-controlled volume.** Volume of at least 100 can be included in the same optional preset, but low-volume or zero-volume terms may still matter when first-party evidence shows demand. Do not impose a universal upper limit.

---

## 3. Classify search intent

Search intent is the most important keyword metric you can read. It determines what content to write, what format to use, and whether the keyword can ever convert.

Four categories. Tag every candidate with one (or two, when overlap is real).

- **Informational.** User wants to learn. Phrases like "how to", "what is", "why does", "guide to". Content type is article, guide, or video. Conversion is indirect (awareness or top of funnel).
- **Navigational.** User wants a specific brand or product. Phrases like brand names, "login", "pricing page". Content type is the actual product page. Conversion is direct if the user is already a customer.
- **Commercial.** User is comparing options. Phrases like "best", "vs", "review", "alternatives to". Content type is comparison, listicle, or roundup. Conversion is high if the content positions the user's product well.
- **Transactional.** User is ready to buy or sign up. Phrases like "buy", "download", "discount code", "free trial". Content type is product or pricing page. Conversion is direct and immediate.

Three ways to read intent.

- **From the query language.** "How to fix indexation errors" is informational. "Best indexation tools" is commercial. "Buy SEO software" is transactional.
- **From the SERP features.** A featured snippet at the top usually means informational. A shopping carousel means transactional. Product comparison sites in the top 5 means commercial.
- **From word order.** "Ingredients for dog food" (someone making it at home) is different from "dog food ingredients" (someone reading labels in a store).

If the Semrush MCP returned an intent label, trust it as a starting point but verify by looking at the actual top 3 SERP results. Tools mis-classify intent on ambiguous queries.

Watch for these common misreads.

- Treating a keyword as single-intent when the SERP shows mixed intent (some informational results, some commercial). When this happens, both intents are valid. The page that wins is usually the one that addresses both.
- Writing a "how to" guide for a commercial keyword. The user wants a comparison, not a tutorial.
- Ignoring intent layers. "How to start a vegetable garden" needs soil prep, seasonality, and pest control to fully serve the searcher.

---

## 4. Filter by the metrics that matter

Six metrics. Read them together, not one at a time.

### Search volume

The number of times a keyword is searched per month, on average. Reported by Semrush for the database you query.

Interpret volume relative to the market, conversion value, site size, and first-party demand. Do not treat a low-volume term as skippable or a high-volume term as unattainable based on volume alone.

One trap to watch. Global vs country-specific volume. The Semrush MCP defaults to the database you specified. A US site looking at "tax filing software" returns very different numbers than a UK site.

### Keyword Difficulty (KD)

Semrush's generic estimate of how hard a keyword is to rank for, scored from 0 to 100 in the tested public MCP.

Treat KD as comparative evidence, not a promise of whether a specific site will rank. Consider it alongside topical relevance, current rankings, SERP competitors, content quality, links, and business value. Do not relabel generic KD as PKD or create universal attainability bands.

### Cost per click (CPC)

Average paid bid for the keyword. A commercial-value signal, not a ranking signal.

CPC can indicate paid-search competition and commercial interest, but a high or low value is industry-dependent. Do not use fixed dollar cutoffs as proof of business value. Validate value with the user's products, margins, conversions, and customer language.

### Search trend

12-month volume trajectory. Rising trends suggest emerging opportunities. Declining trends suggest a topic past its peak.

Use direction, stability, and seasonality as context. A rising trend may indicate an emerging opportunity, while a decline may change the priority, but no fixed percentage determines the decision.

Watch for seasonality. "Black Friday deals" looks like it is declining if you check in February.

### Search intent

Already classified in step 3. Carry the classification through to filtering.

### SERP features

What appears on the SERP for the keyword: featured snippet, PAA boxes, shopping carousel, AI Overview, local pack.

SERP features matter for two reasons.

- Some features absorb the click. If the AI Overview answers the query in full, organic CTR is low even at position 1. Deprioritise unless the keyword is bottom-of-funnel.
- Some features create opportunities. Featured snippets and PAA results can reward clear headings, concise direct answers, and formatting suited to the question. Do not impose a fixed answer length.

---

## 5. Cluster by topic and intent

A keyword in isolation is rarely a target. Group only the related keywords that one page can satisfy without mixing incompatible intents. Cluster size should follow the evidence rather than a fixed count.

Cluster by following two rules.

- Group keywords that share both topic and intent. "What is a backlink" and "how do backlinks work" are the same cluster. "What is a backlink" and "best backlink tools" are not. Different intent.
- Pick a primary keyword per cluster based on intent fit, business value, demand, and attainability—not volume alone. The remaining keywords are supporting variants the page should naturally cover.

The tested public MCP does not return automatic clusters from `phrase_related` or `phrase_questions`. Cluster transparently as a model-assisted or manual step using shared intent and, when warranted, overlap among the ranking URLs returned by `phrase_organic`. Label the cluster assignment as inference rather than Semrush-returned data.

Two common mistakes.

- Mixing intents within one cluster. The page cannot serve "how to write meta descriptions" (informational) and "meta description generator" (transactional) well.
- Cannibalisation. Two pages on the same site targeting the same cluster compete with each other. Pick one page and consolidate.

---

## 6. Prioritise by business value

Order clusters by where they sit in the funnel and how much revenue they move.

When the user's immediate goal is revenue, use this Semrush-supported revenue-first preset:

1. **Bottom of funnel (transactional, commercial-comparison).** "Best [your category] tools", "[your product] alternatives", "[your product] vs [competitor]". Lowest volume but closest to revenue.
2. **Middle of funnel (commercial-investigation).** "How to choose [your category]", "[problem your product solves]". Educates and qualifies.
3. **Top of funnel (informational).** "What is [your category]", "guide to [your topic]". Builds authority over time but converts slowly.

Do not impose this order when the user's primary goal is brand awareness, category education, retention, or another outcome. Adapt the ordering to the stated goal while covering the funnel stages relevant to the strategy.

Within each tier, the secondary sort is by:

- Conversion potential (does this user have intent to buy from us?)
- Click potential (is the SERP dominated by features that absorb clicks?)
- Real-world demand (does this term show up in sales calls, support tickets, or Reddit threads?)
- Attainability (generic KD interpreted alongside the site's authority, relevance, and SERP competition)
- Trend (rising > stable > declining)

---

## How to report findings

Output a single table of clusters sorted by the user's stated goal. Keep Semrush metrics, first-party evidence, and model or manual judgments visibly distinguishable.

| Priority | Goal/funnel     | Cluster        | Primary keyword   | Volume          | KD              | Intent                       | Supporting keywords   | Evidence and rationale                                    | Next action                                |
| -------- | --------------- | -------------- | ----------------- | --------------- | --------------- | ---------------------------- | --------------------- | --------------------------------------------------------- | ------------------------------------------ |
| 1        | [goal or stage] | [cluster name] | [primary keyword] | [Semrush value] | [Semrush value] | [Semrush or verified intent] | [supporting variants] | [GSC/first-party signal + clearly labeled model judgment] | [create, refresh, consolidate, or monitor] |

Three rules for the report itself.

- State actual values and their source. "Semrush volume [value], generic KD [value]" is useful. "Decent volume, doable difficulty" is not.
- When an intent code is returned, show the decoded label while retaining the raw Semrush code in the evidence. Label mixed codes as mixed intent and leave unknown values undecoded.
- Suggest a concrete next step for each cluster (write the page, refresh an existing one, build links). The user should know what to do, not just what to know.
- Mark assumptions and inferences. If intent, clustering, business value, or attainability is a model or manual judgment, say so.

## Sources

This skill is grounded in the following Semrush editorial sources:

- [Keyword research for SEO](https://www.semrush.com/blog/keyword-research/)
- [The ultimate keyword research checklist](https://www.semrush.com/blog/keyword-research-checklist/)
- [6 important keyword metrics](https://www.semrush.com/blog/keyword-metrics/)
- [What is search intent](https://www.semrush.com/blog/search-intent/)
- [Keyword clustering](https://www.semrush.com/blog/keyword-clustering/)
- [Long-tail keywords guide](https://www.semrush.com/blog/how-to-choose-long-tail-keywords/)

When citing a specific check or threshold inline, link to the relevant article so the user can verify.

---

# ==============================================================================
# Semrush Master SEO Suite Skill: schema-markup
# Description: Audit the structured data a page actually declares, decide which entities belong on it, and draft validated JSON-LD from verified facts only, separating Schema.org validity from Google rich-result eligibility. Use when the user asks about schema markup, structured data, JSON-LD, or whether a page is eligible for rich results.
# ==============================================================================

# Schema markup

Audit what a page actually declares, decide which entities belong there, and produce validated JSON-LD only from verified facts. Never promise rankings, rich results, CTR gains, or AI citations.

## Rule provenance

Interpret material rules using these labels:

- **Semrush-supported guidance:** Methodology stated in a cited Semrush article. Preserve its scenario and caveats.
- **Current platform requirement:** A current Google Search Central or Schema.org requirement. This overrides stale editorial examples.
- **Industry implementation heuristic:** A defensible implementation practice, not a search-engine requirement or guaranteed outcome.
- **Configurable default:** A workflow or output choice that can change with the user's system and needs.

Keep the evidence source separate from the rule classification. Semrush MCP data, rendered-page evidence, validator output, user-provided facts, and model judgment must remain distinguishable in every result.

## Non-negotiable guardrails

- **Semrush-supported guidance:** Treat schema as machine-readable context and possible rich-result eligibility, not a direct ranking factor. State that valid markup does not guarantee a rich result.
- **Semrush-supported guidance:** Treat AI-visibility impact as uncertain. Do not claim that schema directly improves visibility in ChatGPT, Claude, Gemini, or other AI systems.
- **Current platform requirement:** Require markup to match visible page content and current facts. Use current Google Search Central requirements and Schema.org vocabulary when an editorial example is stale.
- **Current platform requirement:** Never invent ratings, review counts, prices, availability, dates, authors, addresses, logos, or other entity facts.
- **Workflow safety rule:** Never edit or deploy production code unless the user separately authorizes implementation.

## Before you start

Collect these inputs once:

- **Target:** exact URL, supplied markup, or domain with an existing Semrush project.
- **Mode:** audit, recommend, draft, validate, or monitor.
- **Page purpose:** homepage, article, product, review, video, local business, or another clearly identified type.
- **Evidence access:** rendered browser, raw HTML, Google validation output, Semrush MCP, Site Audit export, or user-provided facts.
- **Implementation context:** CMS or framework only when the user wants placement guidance.

If the page type or factual entity data is unclear, audit first. Do not generate deployment-ready code from guesses.

## Use the official Semrush MCP

Follow discovery → schema → execution. Do not substitute product-UI names for public MCP report identifiers.

### Project-backed Site Audit flow

1. Call `projects` to discover `list_projects`.
2. Call `get_report_schema` for `list_projects`, then `execute_report` to find an existing project for the domain.
3. Call `site_audit` to confirm the reports currently exposed.
4. Get the current `snapshots` schema, pass the project identifier using its required parameter (currently `id`, not `project_id`), then select the latest completed audit and record its date.
5. Use `meta_issues` to discover the issue catalog and its IDs and descriptions. Treat this as issue-definition metadata, not evidence that any listed issue occurred in the selected snapshot.
6. Select only issues whose returned descriptions concern markup or structured data.
7. Get the current `issue_details` schema, then use its required project, snapshot, and issue parameters with a small result limit to retrieve affected URLs. Do not send an optional `sort` value unless the discovered schema and execution both accept it; if execution rejects the optional sort, omit it rather than changing the evidence request.
8. For one exact crawled URL, use `page_list` to obtain candidate page IDs. Normalize the requested and returned URLs, select the exact match, and do not assume the first result is exact because the report can return prefix or approximate matches. Then use `page_info` for page-level evidence.

The verified public MCP does not expose a report named `markup` or the product UI's Markup thematic report. Never promise that report, a markup score, or hardcoded issue IDs.

### MCP constraints

- Projects access is read-only. Do not promise project creation, setting changes, or a fresh crawl.
- Report calls consume API units. Request only the fields and rows needed, then expand if necessary.
- Label findings with the Site Audit snapshot date and crawl coverage.
- Treat `issue_details` rows as occurrence evidence. An empty result means no matching rows were returned for that project, snapshot, and issue request; it does not prove that the rendered page is valid or free of all schema problems.
- A missing project, campaign, snapshot, issue type, field, subscription, or API-unit balance is an access limitation, not proof that the site has no schema problems.

## Evidence ladder

**Configurable default:** Use the strongest available evidence in this order and label it. Change the order when the user supplies more authoritative first-party or platform evidence.

1. Existing Semrush project and completed Site Audit snapshot.
2. User-supplied Site Audit or structured-data export.
3. Browser-rendered DOM inspection.
4. Google Rich Results Test or supplied validator output.
5. Raw HTML inspection.
6. User-supplied schema code and verified page facts.

Raw HTML can miss JSON-LD injected after page load. Do not report “no schema found” from a static fetch alone when JavaScript injection is possible.

## Supported v1 schema types

**Configurable product scope:** The types below define the first release; they are not a claim that other Schema.org types are unimportant.

Recheck current Google Search Central documentation before generating code because eligibility and property requirements change.

### Shared selection rules

- **Semrush-supported guidance:** Describe the primary visible entity, not the keyword the page targets, and prefer the most specific valid type that accurately fits the entity.
- **Current platform requirement:** Include properties only when their values are visible or user-confirmed. Do not add ratings, offers, authors, addresses, or media solely to satisfy a validator.
- **Industry implementation heuristic:** Reuse stable `@id` values to connect the same entities consistently across the site.

### Organization

Use on the canonical homepage or organization-defining page. Verify `name`, canonical `url`, crawlable `logo`, stable `@id`, and genuine `sameAs` profiles. Keep the identity consistent with publisher, seller, or provider references. Do not promise a Knowledge Panel.

Source: [Organization Schema](https://www.semrush.com/blog/schema-markup-for-company-corporations/)

### Article and BlogPosting

Use for visible editorial content. Verify `headline`, canonical URL or `@id`, representative `image`, truthful `datePublished` and `dateModified`, identified `author`, and a `publisher` linked to the site's Organization entity. Do not change dates merely to appear fresh or invent author credentials.

Source: [Schema Markup](https://www.semrush.com/blog/schema-markup/)

### Product and merchant listing

Use for a specific purchasable product. Verify `name`, image, description, product identifiers, and visible `offers` data such as price, currency, availability, URL, and seller. Add ratings or reviews only when genuine reviews are visible. Distinguish product-snippet eligibility from merchant-listing requirements using current Google documentation.

Sources: [Schema Markup](https://www.semrush.com/blog/schema-markup/) and [Rich Snippets](https://www.semrush.com/blog/rich-snippets/)

### Review and AggregateRating

Use only when the review or aggregate rating is visible and the reviewed item is unambiguous. Verify `itemReviewed`, author, review body when represented, rating value and scale, truthful rating or review counts, and visible dates. Check current Google policies for supported item types and self-serving review restrictions.

Source: [Review Schema](https://www.semrush.com/blog/review-schema/)

### VideoObject

Use when a video is a primary, watchable part of the page. Verify `name`, description, crawlable `thumbnailUrl`, truthful `uploadDate`, `contentUrl` or `embedUrl`, and duration when known. Add clip or live-stream properties only when supported by the page and video.

Source: [Video Schema](https://www.semrush.com/blog/video-schema/)

### LocalBusiness

Use for a physical business location. Prefer the most specific accurate subtype. Verify name, canonical URL, address, public telephone, opening hours, coordinates when known, relevant imagery, and one stable `@id` per distinct location. Do not merge locations with different addresses, hours, or phone numbers.

The reviewed English inventory has no dedicated current LocalBusiness article. Confirm this module against the canonical Semrush schema guide and current Google documentation before publication.

Source: [Schema Markup](https://www.semrush.com/blog/schema-markup/)

### Other detected types

Audit other types at a generic level: syntax, vocabulary, visible-content parity, identity, and duplication. Before generating code, review the current Schema.org definition and the corresponding Google feature documentation when one exists.

Do not prioritize FAQPage or HowTo generation in v1. Their Google search-feature treatment has changed, and the reviewed English Semrush inventory does not provide a strong current foundation for making them flagship modules.

## Workflow

**Industry workflow heuristic:** Use this sequence to keep detection, type selection, implementation review, drafting, and validation separate. Adapt it when the selected mode requires only part of the workflow.

### 1. Inventory existing markup

- Inspect rendered `script[type="application/ld+json"]` blocks.
- Inspect Microdata and RDFa when present.
- Parse JSON-LD objects, arrays, and `@graph` nodes; report parse failures without silently repairing the evidence.
- Record each entity's `@type`, `@id`, key properties, source URL, and extraction method.
- Identify duplicate IDs, conflicting properties, disconnected entities, and stale values.

Keep page evidence separate from Semrush crawl evidence. A Site Audit issue can identify affected URLs, but it does not replace inspecting the final rendered markup.

### 2. Determine schema fit

- Identify the page's primary entity and user-facing purpose.
- Select only schema types that describe visible content.
- Distinguish Schema.org validity from eligibility for a Google search feature.
- Explain why each proposed type applies or does not apply.
- Use the supported v1 guidance above before generating one of those types.

Diagnose other detected types when possible, but review current Google and Schema.org documentation before generating type-specific code outside the supported set.

### 3. Audit implementation quality

Check:

- JSON syntax and valid Schema.org terms.
- Current required and recommended properties for the relevant Google feature.
- Agreement with visible names, prices, currencies, availability, ratings, review counts, dates, authors, logos, addresses, and media.
- Canonical URLs, absolute asset URLs, and stable `@id` values.
- Correct entity nesting and relationships.
- Duplicate, contradictory, misleading, hidden, or stale properties.
- Whether the markup is crawlable and present in the rendered DOM.

**Industry implementation heuristic:** Prioritize issues by technical validity, policy risk, page importance, and likely search-presentation impact. Do not invent universal scoring bands.

### 4. Draft or correct JSON-LD

- **Current platform recommendation:** Prefer JSON-LD for new code when the site's setup allows it. Google also supports valid Microdata and RDFa.
- Generate only from visible or user-confirmed facts.
- Preserve valid identifiers when correcting existing markup.
- Use one coherent `@graph` when multiple entities need explicit relationships.
- Use stable absolute `@id` values, usually canonical URL fragments such as `#organization` or `#article`.
- Include only relevant properties. More markup is not automatically better.
- If required facts are missing, return a missing-information list instead of deployment-ready code.
- If a template is still useful, mark every placeholder clearly and label the block non-deployable.

### 5. Validate

**Industry workflow heuristic:** Validate in this order:

1. Parse the JSON-LD.
2. Confirm all terms against Schema.org.
3. Compare every factual property with visible page content.
4. Run Google's Rich Results Test for Google-supported features.
5. Reinspect the rendered page after implementation.

Do not treat a Schema.org-valid result as proof of Google rich-result eligibility. Do not treat validator warnings as errors without checking their meaning.

### 6. Hand off

Provide placement guidance appropriate to the user's CMS or framework, but do not deploy. Name the validation step and retest action when the user is coordinating implementation.

## Output contract

**Configurable default:** Return only the sections the selected mode needs:

1. **Executive verdict:** pass, needs work, or insufficient evidence.
2. **Evidence used:** Semrush snapshot, rendered page, raw HTML, validator, supplied code, and user facts.
3. **Markup inventory:** entity, type, key properties, extraction method, and source URL.
4. **Issue table:** priority, issue, affected property or URL, evidence, consequence, and fix.
5. **Recommended schema map:** page type → schema type → rationale.
6. **Corrected JSON-LD:** only when sufficient verified facts exist.
7. **Validation checklist:** syntax, vocabulary, content parity, Google eligibility, and rendered confirmation.
8. **Implementation notes:** placement, unresolved limitations, and retest action.

Keep these evidence classes visibly separate:

- **Semrush MCP:** project and Site Audit snapshot data.
- **Page evidence:** rendered or raw page content.
- **Validator evidence:** Google or Schema.org validation output.
- **User-provided facts:** business or entity information supplied directly.
- **Model judgment:** type selection, prioritization, and recommended relationships.

## Sources

Semrush methodology:

- [Schema Markup](https://www.semrush.com/blog/schema-markup/)
- [Video Schema](https://www.semrush.com/blog/video-schema/)
- [Rich Snippets](https://www.semrush.com/blog/rich-snippets/)
- [Review Schema](https://www.semrush.com/blog/review-schema/)
- [Organization Schema](https://www.semrush.com/blog/schema-markup-for-company-corporations/)

Technical sources of truth:

- [Google: Introduction to structured data](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data)
- [Google: General structured data guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)
- [Google Rich Results Test](https://search.google.com/test/rich-results)
- [Schema.org vocabulary](https://schema.org/docs/schemas.html)

---

# ==============================================================================
# Semrush Master SEO Suite Skill: serp-analysis
# Description: Analyse the current Google top 10 for one keyword — keyword metrics, search intent, SERP features, the winning content format, and the gap the user can realistically win. Use when the user asks what ranks for a keyword, what the SERP looks like, which format to write, or why competitors outrank them.
# ==============================================================================

# SERP analysis

Analyse the current Google results for one keyword and produce an evidence-labeled content decision. Answer three questions:

1. What content format wins for this keyword (guide, listicle, tool, product page)?
2. What SERP features will absorb clicks no matter where you rank?
3. What can you do that the top 10 do not?

Treat format concentration as evidence about search intent, not a guarantee that one format will rank.

## Rule provenance

Interpret material rules using these labels:

- **Semrush-supported guidance:** Methodology stated in a cited Semrush article. Preserve its scenario and caveats.
- **MCP contract requirement:** A behavior or limitation verified in the current official Semrush MCP discovery and report schemas.
- **Industry heuristic:** A defensible analyst practice, not a Semrush metric or search-engine requirement.
- **Configurable default:** A workflow or output choice the user can change.

Keep Semrush data, manual page observations, user-provided evidence, and model judgment visibly separate. Never turn a Semrush product-interface example into a public MCP capability.

## Before you start

Ask for these inputs once.

- **Target keyword.** One per analysis. Multi-keyword analysis is a different skill (see `keyword-research`).
- **Country / database.** Default to US if the user does not specify. SERPs are wildly different in different geos.
- **The user's domain.** Optional. Use it only for current-ranking or domain-context research through a report whose schema accepts a target. The tested keyword reports do not accept a domain and do not return Personal Keyword Difficulty (PKD).
- **Whether the Semrush MCP is connected.** This unlocks Semrush keyword, organic, SERP, and URL/domain reports for live SERP data. If it is not connected, the analysis falls back to manual SERP inspection. The Semrush MCP connects through Semrush's own auth flow, so there is no API key to paste.

## How to use the Semrush MCP

Use Semrush MCP only.

The MCP uses a three-step pattern for every report:

1. Call the discovery tool (`keyword_research`, `organic_research`, or `domain_overview`) to see available reports.
2. Call `get_report_schema` on the specific report you need to get its required parameters.
3. Call `execute_report` with those parameters to fetch the data.

The reports that do most of the work for this skill:

- `phrase_this` (via `keyword_research`) — request only the needed fields from volume, CPC, competitive density, results, trend, raw intent, and generic Keyword Difficulty.
- `phrase_organic` (via `keyword_research`) — position, position type, domain, URL, and returned SERP-feature codes. It does not return title tags, word count, Authority Score, page traffic, or referring domains.
- `domain_rank` (via `domain_overview`) — optional aggregate domain or URL rank, keyword, traffic, cost, and SERP-feature totals. It does not return Authority Score.

Call `get_report_schema` every time the contract may have changed. Use only fields present in that schema and returned by execution.

If no Semrush MCP is available, run manual SERP inspection in the target country. Do not present manually gathered SERP data as exhaustive.

## MCP access and cost guardrails

- Before the first `execute_report` call, tell the user that Semrush MCP queries consume API units. Limit `phrase_organic` to the results required for the analysis, request only the fields needed, and expand only after reviewing the first batch. Never request all rows by default.
- If authentication is incomplete, a required tool, report, schema, or field is unavailable, or execution fails because of access or units, stop that MCP branch. State what is unavailable and which findings are affected, then use the strongest fallback below. Never guess missing SERP or competitor metrics.

## Fallback ladder

Use the strongest available data source and state which one you used.

1. Semrush MCP keyword, SERP, organic, and URL/domain reports.
2. Semrush UI exports supplied by the user.
3. Manual browser inspection in the target country and language.
4. User-provided top-10 URLs. Label missing metrics as unknown rather than guessing.

## Analysis framework

Run these six steps in order.

1. Pull keyword metrics
2. Identify search intent
3. Catalog SERP features
4. Analyse the top 10 results
5. Determine the winning format
6. Find the gap

End with a reusable SERP evidence object and a short content recommendation. The `content-brief` skill should consume this evidence instead of rerunning the same reports.

---

## 1. Pull keyword metrics

Use `keyword_research` to discover `phrase_this`, then call `get_report_schema` and `execute_report`. Request the fields needed for the decision:

- **Search volume** for the database that matches the user's geo.
- **Generic Keyword Difficulty** as a comparative Semrush estimate, not a prediction for the user's domain.
- **CPC and competitive density** as paid-search market signals, not proof of business value.
- **Trend and raw intent** when returned.

Preserve actual values and the report name. If an intent code or trend value cannot be decoded from verified documentation, keep the raw value and label the interpretation unresolved. Do not manufacture PKD or personalized ranking potential.

---

## 2. Identify search intent

Use the heuristic chain from the `keyword-research` skill if not already classified.

- **From the query language.** "How to" and "what is" point to informational. "Best" and "vs" point to commercial. "Buy" and "free trial" point to transactional.
- **From the SERP itself.** Review the returned result set and current rendered SERP before relying on a single intent label.
- **From SERP features.** Treat features as supporting evidence. Shopping results can support transactional intent; featured snippets and PAA can support informational intent; mixed features can indicate fractured intent.

Watch for **fractured intent**. Some SERPs mix formats. "Best laptops for video editing" might show a product carousel (transactional), three comparison articles (commercial), and a YouTube buying guide (commercial-informational). When intent is fractured, name it in the analysis. You will need to address more than one format on the page that wins.

---

## 3. Catalog SERP features

List every feature returned by `phrase_organic` or confirmed through a current manual SERP. Preserve raw feature codes when their mapping is not verified.

- **Featured snippet.** Record its format and current source when observable. Treat click impact as query-dependent.
- **AI Overview.** AI-generated summary above the organic results. It can change click behavior, so note whether it appears and whether it cites the user or competitors.
- **People Also Ask (PAA).** Use relevant questions as topic evidence, not an automatic outline or H2 list.
- **Knowledge panel.** Right-side entity box. Mostly relevant for brand keywords.
- **Image pack.** Image carousel. Indicates visual intent (recipes, diagrams, products).
- **Video carousel.** Treat it as evidence of video or mixed-format demand.
- **Popular products carousel.** Treat it as evidence of shopping or transactional demand.
- **Local pack.** Treat it as evidence of local intent.
- **Discussions and forums.** Treat it as evidence that community or first-person perspectives are present; do not infer why Google selected them.
- **Rich results.** Record visible enhancements and the eligible result type. Do not promise a CTR improvement.

For each feature present, capture two things:

- Which of the user's competitors hold the feature today (if any).
- What evidence supports targeting it and what platform requirements apply.

Recommend a feature only when the page type and visible content can satisfy it. Do not label one feature universally easy or difficult to win.

---

## 4. Analyse the top 10 results

Run `phrase_organic` with `positions_type: organic` and the smallest limit that covers the requested organic result set. Use `positions_type: all` only as a separate SERP-feature discovery pass; feature-position rows are not additional organic rankings. Capture only returned fields as Semrush data:

- **Position and position type.** Preserve the raw values.
- **Domain and URL.** Keep the ranking URL, not only the root domain.
- **Triggered and domain SERP-feature codes.** Decode only from verified documentation.

Preserve the raw rows, but deduplicate identical ranking URLs when counting page formats, competitors, or the top-result set. If the same URL appears at multiple organic positions, record the positions and treat it as one page for page-level analysis. Never let duplicate feature rows inflate the number of competitors or observations.

Add the following only through a separate evidence source:

- **Manual page evidence:** title tag, visible page format, date, named experts, original data, tools, templates, examples, and directly measurable word count when useful.
- **Additional Semrush reports:** aggregate traffic, keyword, backlink, or Authority Score evidence only when the appropriate discovered report actually returns that field for the requested target.
- **Model judgment:** format classification, content angle, missing information, and opportunity assessment.

Do not attribute page traffic, referring domains, word count, Authority Score, or title tags to `phrase_organic`. Do not infer topical authority or ranking attainability from a fixed count of domains, URLs, links, or visits.

---

## 5. Determine the winning format

Classify each observed result, then report the actual distribution. Describe concentration as high, mixed, or uncertain and show the counts used for that judgment. Do not impose fixed universal cutoffs.

Flag outliers and explain what they add to the intent picture. Do not infer a publisher's topical authority solely from one ranking result.

Match format to intent:

- Informational: guide or article.
- Commercial-comparison: listicle, comparison table, or roundup.
- Transactional: product or pricing page.
- Conversational or troubleshooting: a direct answer, community perspective, support resource, or another format supported by the observed SERP.

---

## 6. Find the gap

The gap is a model-assisted hypothesis about how the user could better satisfy the observed intent. A gap does not guarantee ranking movement.

Four common gap categories.

- **Original data.** A survey, an internal study, a benchmark. The top 10 cite each other's data. New data instantly stands out.
- **Specific scope.** The top 10 are generic. Yours is for one industry, one use case, one persona.
- **Better-fit format.** The observed results leave a user need that a tool, calculator, template, checklist, video, or another suitable experience could address.
- **Recency and accuracy.** The top 10 cite stale facts. Yours cites current facts. The top 10 are wrong about something a specialist would catch. Yours is correct.

If none of these gaps is achievable, name that in the output. Some SERPs are saturated. The honest call is sometimes "don't write this; write something adjacent where the gap is real."

---

## How to report findings

Output a single evidence package with these sections.

### Keyword snapshot

State available volume, generic KD, intent, CPC, competitive density, and trend. Include the database, report, and unavailable fields.

### SERP features

List returned and manually observed features separately. For each, state the evidence, current holder when visible, applicable requirements, and confidence.

### Top 10 table

| Pos/type            | URL           | Returned features     | Observed format  | Page evidence         | Additional Semrush evidence               | Gap hypothesis              | Evidence status           |
| ------------------- | ------------- | --------------------- | ---------------- | --------------------- | ----------------------------------------- | --------------------------- | ------------------------- |
| [raw position/type] | [ranking URL] | [raw + decoded codes] | [model judgment] | [manual observations] | [report and actual value, or unavailable] | [clearly labeled inference] | [complete/partial/manual] |

### Recommended strategy

Recommend the best-supported format, angle, and relevant SERP features. State confidence and name the evidence that would change the recommendation.

### Reusable SERP evidence object

Return a compact structured block containing:

- keyword, database, collection date, and data sources;
- available keyword metrics and raw intent;
- ranked URLs with raw positions and feature codes;
- manually observed formats and page evidence;
- format distribution and fractured-intent assessment;
- gap hypotheses, limitations, and confidence.

Pass this object to `content-brief` when the user continues into brief creation.

Three rules for the report itself.

- State actual values with the evidence source. Never populate a metric column with a model estimate.
- Name one specific competitor URL for each pattern you flag. "Competitor.com/foo holds the featured snippet with a 3-row table" is actionable.
- If evidence suggests a poor fit or unusually strong competition, explain the evidence and recommend an adjacent target. Do not declare a SERP objectively unwinnable.

## Sources

This skill is grounded in the following Semrush editorial sources:

- [SERP analysis guide](https://www.semrush.com/blog/serp-analysis/)
- [SERP features reference](https://www.semrush.com/blog/serp-features-guide/)
- [What is search intent](https://www.semrush.com/blog/search-intent/)
- [People Also Ask guide](https://www.semrush.com/blog/people-also-ask/)
- [Featured snippets guide](https://www.semrush.com/blog/featured-snippets/)

When citing a specific recommendation inline, link to the article so the user can verify.

---

# ==============================================================================
# Semrush Master SEO Suite Skill: technical-seo-audit
# Description: Audit crawlability, indexability, HTTPS and redirects, Core Web Vitals, mobile parity, metadata, canonicals, structured data, and internal architecture using Semrush Site Audit data, separating confirmed defects from analyst judgment. Use when the user asks for a technical SEO audit or a site health check, why pages are not indexed, or why a site is losing search visibility for technical reasons.
# ==============================================================================

# Technical SEO audit

Run a modular technical SEO audit that separates confirmed defects from product checks, external measurements, and analyst judgment. A missing meta description and an accidental `noindex` on a critical page are not equivalent.

## Rule provenance

- **Semrush-supported guidance:** crawlability, indexability, site architecture, HTTPS, redirects, mobile parity, performance, canonicalization, metadata, structured data, and rendered content are core technical SEO concerns.
- **MCP contract requirement:** project-backed findings come from the reports and fields exposed by the official Semrush MCP. The tested contract is issue-based; it does not expose named product-UI thematic reports.
- **Current platform standard:** sitemap limits, Core Web Vitals thresholds, mobile-first requirements, crawler controls, and structured-data eligibility come from the relevant primary platform documentation.
- **Industry heuristic:** business priority, expected impact, and remediation order are judgments unless supported by first-party data.
- **User-configurable default:** URL samples, pagination limits, and module depth depend on scope and available evidence. Do not use a fixed site-size or traffic cutoff.

## Inputs

Ask once for:

- root domain, exact URL, or URL set;
- full-site, template, or page-level scope;
- important page types and any known migration, rendering, or indexing incident;
- access to an existing Semrush Site Audit project;
- supplied Search Console, Analytics, CMS, crawler, performance, or server-log evidence.

Do not ask for a Semrush API key. The official MCP uses Semrush authentication.

## Official Semrush MCP workflow

1. Call `projects`, discover `list_projects`, retrieve its schema, and execute it.
2. Match the requested domain and confirm `siteaudit` is active.
3. Call `site_audit`, then discover and execute `snapshots` for the project.
4. Select the latest completed snapshot and retain its ID and finish date.
5. Execute `info` for crawl status, pages crawled, limits, issue totals, defects, redirects, blocked/broken counts, markup totals, and depth distribution.
6. Execute `meta_issues` to obtain the current issue catalog. Definitions are not current occurrences.
7. Join `info.defects` to `meta_issues`. Execute `issue_details` only for relevant issues with current counts, using the project ID, snapshot ID, issue ID, and a controlled limit.
8. For exact-URL investigation, use `page_list` to obtain the crawled page ID, then `page_info` to retrieve that page's issue rows.

Projects access is read-only. Never promise to create a project, change crawl settings, connect integrations, or launch a crawl. Issue IDs can change; rediscover them rather than hardcoding a permanent list.

## Evidence and access guardrails

- Tell the user that Semrush queries may consume API units. Use small diagnostic batches first and paginate when thorough coverage is requested.
- State the crawl's configured coverage. “Full audit” means the completed crawl within its settings and limits, not proof that every live or indexed URL was covered.
- An empty issue response is valid evidence of no returned occurrences for that issue and snapshot.
- Do not translate Semrush Error/Warning/Notice labels into Google penalties or ranking guarantees.
- Keep Semrush crawl data, Search Console evidence, performance measurements, direct HTTP/browser observations, and model inference separate.
- Search Console Performance has no “Last modified” dimension. Publication and modification dates must come from the CMS, sitemap, page metadata, or another supplied source.
- A `site:` query is a rough observation, not an authoritative index count.

## Fallback ladder

1. Existing Semrush project and completed Site Audit snapshot.
2. User-supplied Semrush Site Audit export.
3. Supplied crawler export plus Search Console, performance, CMS, or log data.
4. Direct HTTP and rendered-browser checks of a representative URL set.
5. User-supplied URLs and evidence.

Label levels 3–5 as sampled unless the supplied dataset establishes full coverage.

## Audit modules

Run crawlability and indexability first. Run the other modules required by the user's scope, then combine the findings.

### 1. Crawlability and indexability

Check:

- HTTP status and redirect behavior for important URLs;
- robots.txt syntax and rules that affect important pages or resources;
- XML sitemap availability, parsing, canonical URL format, and whether listed URLs are intended to be indexable;
- robots meta and `X-Robots-Tag` directives;
- canonical targets and conflicts;
- Search Console indexing evidence when supplied;
- blocked, uncrawled, 4xx, 5xx, sitemap, canonical, and duplicate-content issues returned by Site Audit.

A robots.txt block prevents crawling but does not guarantee deindexing. A missing robots.txt file is not automatically an SEO failure. A sitemap reference in robots.txt is useful but not required for a sitemap to work.

Google's XML sitemap limits are 50,000 URLs or 50 MB uncompressed per file. Treat these as platform limits, not Semrush heuristics.

### 2. HTTP, HTTPS, and redirects

Review:

- certificate validity and hostname match;
- consistent preferred HTTPS/host version;
- internal mixed-content links and resources;
- 4xx/5xx occurrences and the source URLs that expose them;
- redirect chains, loops, and avoidable internal redirect hops;
- permanent versus temporary redirect intent.

Use 301/308 for genuinely permanent moves and 302/307 for temporary moves. Do not claim temporary redirects inherently fail to pass link equity. A 404 can be correct for intentionally removed content; it becomes actionable when navigation, business importance, backlinks, or replacement intent justify a fix.

### 3. Core Web Vitals and performance

Use current Chrome UX Report/PageSpeed field data when available and distinguish it from Lighthouse lab data. Apply Google's current “good,” “needs improvement,” and “poor” thresholds at the 75th percentile:

| Metric |     Good |  Needs improvement |     Poor |
| ------ | -------: | -----------------: | -------: |
| LCP    |  ≤ 2.5 s |   > 2.5 s to 4.0 s |  > 4.0 s |
| INP    | ≤ 200 ms | > 200 ms to 500 ms | > 500 ms |
| CLS    |    ≤ 0.1 |      > 0.1 to 0.25 |   > 0.25 |

Do not guess the cause from the metric alone. Use diagnostics or implementation evidence before prescribing image, JavaScript, font, caching, or layout fixes. If field data is unavailable, label lab results as synthetic and page-specific.

### 4. Mobile parity and rendering

Because Google uses mobile-first indexing, compare mobile and desktop for:

- primary content;
- titles and meta descriptions;
- robots directives and canonical tags;
- internal links;
- images and alt text;
- structured data;
- renderable resources and interaction-dependent content.

Compare raw HTML with the rendered DOM when JavaScript supplies critical content or links. Do not infer parity from a desktop screenshot alone. Treat viewport, blocked-resource, JavaScript/CSS, and mobile usability findings as evidence to investigate, not automatic ranking penalties.

### 5. Titles, descriptions, headings, and canonicals

Use current Site Audit issue rows plus page-level inspection.

- **Title tag:** Semrush recommends a concise, descriptive, intent-aligned title at roughly 550 pixels or fewer—typically 50–60 characters—while noting that search and AI systems do not enforce a maximum. Treat this as display guidance, not a ranking guarantee or automatic failure.
- **Meta description:** Semrush's current editorial recommendation is to aim for a maximum of about 135 characters to reduce truncation risk. Meta descriptions are not a direct ranking factor, may be rewritten, and should be judged on accuracy and usefulness rather than length alone.
- **H1/headings:** recommend one clear main heading and a logical H1/H2/H3 hierarchy. Treat a single H1 as an editorial convention, not a universal ranking requirement. Titles and H1s should align on page purpose without having to match exactly.
- **Canonical:** verify syntax, target status, indexability, host/protocol consistency, duplication intent, and conflicts with redirects, sitemaps, hreflang, or internal links. Canonicals are signals, not commands.
- **Images:** require useful alt text for informative images and empty alt text for decorative images. Do not flag every empty alt as an error.

Duplicate or length-related metadata issues warrant review; they do not by themselves prove cannibalization, a penalty, or lost traffic.

### 6. Structured data

Use Site Audit markup counts and current structured-data issue occurrences as screening evidence. Static HTML alone can miss JavaScript-injected markup.

Delegate entity selection, rendered-markup inspection, JSON-LD drafting, and validation to the `schema-markup` skill. Keep only confirmed issue summaries and priority in this audit. Valid markup does not guarantee a rich result, and invalid or mismatched markup is not automatically a ranking penalty.

### 7. Architecture and internal linking

Use the crawl-depth distribution and current issues for orphan pages, broken internal links, redirects, missing/non-descriptive anchors, nofollow internal links, and underlinked pages.

Delegate the detailed remediation plan to `internal-link-audit`. Semrush Site Audit may flag URLs deeper than three clicks, but that product check is not a universal ranking law. Prioritize architecture changes using page importance, user journeys, crawl evidence, and supplied first-party performance data—not fixed keyword-volume or traffic thresholds.

### 8. AI crawler access

Read the current robots.txt rules and primary crawler documentation.

- `OAI-SearchBot` controls automatic crawling for inclusion in ChatGPT search results.
- `GPTBot` controls whether content may be used to train OpenAI's generative AI foundation models.
- `ChatGPT-User` is user-initiated and is not the control for Search inclusion.
- `Google-Extended` controls specified Gemini training and grounding uses; it does not affect Google Search inclusion or rankings.

Evaluate each user agent against the publisher's goals. Do not label blocking training crawlers as a technical SEO defect. For other AI crawlers, verify current first-party documentation before making a claim.

## Prioritization

Prioritize with this evidence-based order:

1. confirmed access, indexability, security, redirect-loop, or server failures affecting important URLs;
2. confirmed template-scale issues with clear user or search consequences;
3. field performance problems and mobile/rendering parity failures;
4. metadata, structured-data, and internal-link improvements;
5. sampled or inferred findings that require validation.

Do not estimate traffic, revenue, recovery time, or ranking impact without the user's first-party baseline and an explicit model.

## Output

Start with coverage:

| Evidence class | Source | Scope | Snapshot/date | Limitations |
| -------------- | ------ | ----- | ------------- | ----------- |

Then provide one remediation table:

| Priority | Module | Affected URL or pattern | Retrieved evidence | Interpretation | Action | Confidence |
| -------- | ------ | ----------------------- | ------------------ | -------------- | ------ | ---------- |

For every row:

- report the exact returned value, issue ID, or observed behavior;
- distinguish confirmed defect, Semrush product check, platform-standard failure, and analyst judgment;
- name the fix owner when it can be inferred—engineering, SEO, content, design, or infrastructure;
- avoid a “pass” unless the data source and tested scope actually support it.

End with:

1. **Fix now:** high-confidence blockers and broken behavior.
2. **Fix next:** validated template or experience improvements.
3. **Delegate:** Schema Markup or Internal Link Audit follow-up.
4. **Validate:** sampled, inferred, or missing first-party evidence.
5. **Unavailable:** modules or fields not tested.

## Sources

Semrush methodology:

- [Technical SEO](https://www.semrush.com/blog/technical-seo/)
- [Technical SEO Audit](https://www.semrush.com/blog/technical-seo-audit/)
- [Technical SEO Checklist](https://www.semrush.com/blog/technical-seo-checklist/)
- [Core Web Vitals](https://www.semrush.com/blog/core-web-vitals/)
- [Title Tags](https://www.semrush.com/blog/title-tag/)
- [Meta Descriptions](https://www.semrush.com/blog/meta-description/)
- [Canonical URLs](https://www.semrush.com/blog/canonical-url-guide/)
- [Robots.txt](https://www.semrush.com/blog/beginners-guide-robots-txt/)

Primary platform references:

- [Google Search Central](https://developers.google.com/search/docs)
- [Web Vitals](https://web.dev/articles/vitals)
- [OpenAI crawlers](https://developers.openai.com/api/docs/bots)
- [Google crawler controls](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers)

---
