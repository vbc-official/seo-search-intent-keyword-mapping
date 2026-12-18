---
name: seo-search-intent-keyword-mapping
description: >-
  Use when: Organizing a raw keyword export from Ahrefs, Semrush, or Google Search Console into an actionable site architecture. Classifies raw keyword lists by dominant SERP search intent, groups overlapping queries into canonical clusters, and assigns one target page per intent to prevent keyword cannibalization. Produces: Cleaned keyword-to-URL mapping spreadsheet with primary keyword, secondary keywords, intent tag, and target template. | Kích hoạt khi cần: Phân loại ý định tìm kiếm và ánh xạ từ khóa 1 trang - 1 ý định - Phân loại danh sách từ khóa thô theo ý định tìm kiếm (SERP) chủ đạo, gom nhóm truy vấn trùng lặp và gán mỗi trang đích cho một ý định duy nhất để tránh ăn thịt từ khóa..
---

# Search Intent Classification and One-Page-One-Intent Keyword Mapping (Phân loại ý định tìm kiếm và ánh xạ từ khóa 1 trang - 1 ý định)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** SEO, Content & Copywriting | **Repository:** `vbc-official/seo-search-intent-keyword-mapping`
> **VI Summary:** Phân loại danh sách từ khóa thô theo ý định tìm kiếm (SERP) chủ đạo, gom nhóm truy vấn trùng lặp và gán mỗi trang đích cho một ý định duy nhất để tránh ăn thịt từ khóa.

## 1. When to Use / Khi nào kích hoạt
- Organizing a raw keyword export from Ahrefs, Semrush, or Google Search Console into an actionable site architecture.
- Resolving keyword cannibalization where two or more existing URLs compete for the same query set.
- Determining whether a target keyword requires a blog guide, comparison page, category page, or product landing page.
- Auditing an existing content roadmap to ensure every planned article maps to a distinct commercial or informational intent.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Let live SERP composition override gut instinct: if 8 of the top 10 results are product pages, do not write a long-form tutorial.
- Enforce the one-page-one-intent rule so closely related synonyms share a single canonical URL rather than splitting authority.
- Separate informational, commercial investigation, transactional, and navigational intents into distinct funnel stages and templates.
- Prioritize business value and conversion proximity over raw monthly search volume when scoring keyword clusters.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Raw Keyword Dataset** | CSV or table of candidate keywords with monthly search volume, keyword difficulty, CPC, and current ranking URLs if any. |
| **Business & Product Context** | Core product offering, target buyer personas, pricing model, and revenue-generating conversion pages. |
| **Target Market & Language** | Primary country/locale for SERP inspection (for example, US English, UK English) and device bias (desktop vs. mobile). |
| **Existing URL Inventory** | List of live site URLs with primary topics and organic traffic to detect existing overlap or cannibalization. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
### Step 1: Normalize and Clean the Keyword Export
  - Deduplicate exact and near-exact plurals, punctuation variants, and zero-signal noise queries.
  - Tag branded queries, competitor brand queries, and out-of-scope terms for separate handling.

### Step 2: Classify Intent via SERP Pattern Analysis
  - Inspect top-ranking page types (guides, listicles, tools, category pages, SaaS landing pages) for head and mid-tail terms.
  - Assign each keyword a primary intent: Informational (Know), Commercial Investigation (Compare), Transactional (Buy/Use), or Navigational.

### Step 3: Cluster by SERP URL Overlap
  - Group keywords that share 3 or more ranking URLs in the top 10 into a single parent topic cluster.
  - Select the highest-clarity, highest-value query as the cluster's primary keyword and record remaining terms as secondary modifiers.

### Step 4: Map Clusters to Canonical Pages
  - Assign each cluster to an existing URL (refresh/expand) or a new planned URL with an explicit page template.
  - Flag any existing URLs competing for the same cluster and specify a consolidation, canonical, or 301 redirect action.

### Step 5: Score and Sequence Execution Priority
  - Score each mapped page on business relevance (1-3), SERP winnability (1-3), and traffic/conversion upside.
  - Output a prioritized keyword-to-URL mapping matrix sorted by ROI tier and funnel stage.

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Cluster Rule: Two keywords belong on the same page if they share >= 30% of top-10 SERP URLs and require the same content format.
- Priority Score = (Business Relevance * 2) + Winnability + Search Demand Tier.
- Never map both a parent category term and its exact synonym onto separate URLs; consolidate into one authoritative page.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Grouping keywords purely by lexical similarity when the SERP shows completely different user intents (for example, 'CRM definition' vs. 'CRM software').
- [!] Chasing high-volume informational head terms that have zero realistic path to product conversion.
- [!] Ignoring existing ranking pages and publishing duplicate articles that trigger internal cannibalization.

### Verification Checklist
- [ ] Cleaned keyword-to-URL mapping spreadsheet with primary keyword, secondary keywords, intent tag, and target template.
- [ ] Cannibalization resolution log listing overlapping URLs and recommended consolidate/redirect actions.
- [ ] Prioritized content queue segmented by funnel stage (BOFU transactional/comparison first, then MOFU/TOFU).
- [ ] Verified SERP format match for every Tier-1 target cluster.
