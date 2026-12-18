# Search Intent Classification and One-Page-One-Intent Keyword Mapping (Phân loại ý định tìm kiếm và ánh xạ từ khóa 1 trang - 1 ý định)

> **Category / Danh mục:** SEO, Content & Copywriting | **Repository:** `vbc-official/seo-search-intent-keyword-mapping` | **License:** MIT

- **EN:** Classifies raw keyword lists by dominant SERP search intent, groups overlapping queries into canonical clusters, and assigns one target page per intent to prevent keyword cannibalization.
- **VI:** **Phân loại ý định tìm kiếm và ánh xạ từ khóa 1 trang - 1 ý định** - Phân loại danh sách từ khóa thô theo ý định tìm kiếm (SERP) chủ đạo, gom nhóm truy vấn trùng lặp và gán mỗi trang đích cho một ý định duy nhất để tránh ăn thịt từ khóa.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Search Intent Classification and One-Page-One-Intent Keyword Mapping** (**Phân loại ý định tìm kiếm và ánh xạ từ khóa 1 trang - 1 ý định**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Organizing a raw keyword export from Ahrefs, Semrush, or Google Search Console into an actionable site architecture.
- Resolving keyword cannibalization where two or more existing URLs compete for the same query set.
- Determining whether a target keyword requires a blog guide, comparison page, category page, or product landing page.
- Auditing an existing content roadmap to ensure every planned article maps to a distinct commercial or informational intent.

**Sample Prompts (EN / VI):**
- *"Use `seo-search-intent-keyword-mapping` to execute Search Intent Classification and One-Page-One-Intent Keyword Mapping for my current project."*
- *"Áp dụng skill `seo-search-intent-keyword-mapping` (Phân loại ý định tìm kiếm và ánh xạ từ khóa 1 trang - 1 ý định) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Search Intent Classification and One-Page-One-Intent Keyword Mapping."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Let live SERP composition override gut instinct: if 8 of the top 10 results are product pages, do not write a long-form tutorial.
- Enforce the one-page-one-intent rule so closely related synonyms share a single canonical URL rather than splitting authority.
- Separate informational, commercial investigation, transactional, and navigational intents into distinct funnel stages and templates.
- Prioritize business value and conversion proximity over raw monthly search volume when scoring keyword clusters.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Raw Keyword Dataset** | CSV or table of candidate keywords with monthly search volume, keyword difficulty, CPC, and current ranking URLs if any. |
| **Business & Product Context** | Core product offering, target buyer personas, pricing model, and revenue-generating conversion pages. |
| **Target Market & Language** | Primary country/locale for SERP inspection (for example, US English, UK English) and device bias (desktop vs. mobile). |
| **Existing URL Inventory** | List of live site URLs with primary topics and organic traffic to detect existing overlap or cannibalization. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Raw Keyword Dataset": "<CSV or table of candidate keywords with monthly >",
  "Business & Product Context": "<Core product offering, target buyer personas, pr>",
  "Target Market & Language": "<Primary country/locale for SERP inspection (for >",
  "Existing URL Inventory": "<List of live site URLs with primary topics and o>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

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

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Cluster Rule: Two keywords belong on the same page if they share >= 30% of top-10 SERP URLs and require the same content format.
- Priority Score = (Business Relevance * 2) + Winnability + Search Demand Tier.
- Never map both a parent category term and its exact synonym onto separate URLs; consolidate into one authoritative page.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Grouping keywords purely by lexical similarity when the SERP shows completely different user intents (for example, 'CRM definition' vs. 'CRM software').
- [!] Chasing high-volume informational head terms that have zero realistic path to product conversion.
- [!] Ignoring existing ranking pages and publishing duplicate articles that trigger internal cannibalization.

### Verification Checklist
- [ ] Cleaned keyword-to-URL mapping spreadsheet with primary keyword, secondary keywords, intent tag, and target template.
- [ ] Cannibalization resolution log listing overlapping URLs and recommended consolidate/redirect actions.
- [ ] Prioritized content queue segmented by funnel stage (BOFU transactional/comparison first, then MOFU/TOFU).
- [ ] Verified SERP format match for every Tier-1 target cluster.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/seo-search-intent-keyword-mapping.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\seo-search-intent-keyword-mapping` (Windows) or `~/.gemini/config/plugins/seo-search-intent-keyword-mapping` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/seo-search-intent-keyword-mapping/` into `.agents/skills/seo-search-intent-keyword-mapping` or `.claude/skills/seo-search-intent-keyword-mapping`.

### Repository Layout / Cấu trúc tệp
```text
seo-search-intent-keyword-mapping/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/seo-search-intent-keyword-mapping/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
