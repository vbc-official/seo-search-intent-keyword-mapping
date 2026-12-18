import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
  "id": "301",
  "slug": "seo-search-intent-keyword-mapping",
  "title": "Search Intent Classification and One-Page-One-Intent Keyword Mapping",
  "description": "Classifies raw keyword lists by dominant SERP search intent, groups overlapping queries into canonical clusters, and assigns one target page per intent to prevent keyword cannibalization.",
  "category": "SEO, Content & Copywriting",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Raw Keyword Dataset",
      "detail": "CSV or table of candidate keywords with monthly search volume, keyword difficulty, CPC, and current ranking URLs if any."
    },
    {
      "field": "Business & Product Context",
      "detail": "Core product offering, target buyer personas, pricing model, and revenue-generating conversion pages."
    },
    {
      "field": "Target Market & Language",
      "detail": "Primary country/locale for SERP inspection (for example, US English, UK English) and device bias (desktop vs. mobile)."
    },
    {
      "field": "Existing URL Inventory",
      "detail": "List of live site URLs with primary topics and organic traffic to detect existing overlap or cannibalization."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Normalize and Clean the Keyword Export",
      "actions": [
        "Deduplicate exact and near-exact plurals, punctuation variants, and zero-signal noise queries.",
        "Tag branded queries, competitor brand queries, and out-of-scope terms for separate handling."
      ]
    },
    {
      "stepTitle": "Classify Intent via SERP Pattern Analysis",
      "actions": [
        "Inspect top-ranking page types (guides, listicles, tools, category pages, SaaS landing pages) for head and mid-tail terms.",
        "Assign each keyword a primary intent: Informational (Know), Commercial Investigation (Compare), Transactional (Buy/Use), or Navigational."
      ]
    },
    {
      "stepTitle": "Cluster by SERP URL Overlap",
      "actions": [
        "Group keywords that share 3 or more ranking URLs in the top 10 into a single parent topic cluster.",
        "Select the highest-clarity, highest-value query as the cluster's primary keyword and record remaining terms as secondary modifiers."
      ]
    },
    {
      "stepTitle": "Map Clusters to Canonical Pages",
      "actions": [
        "Assign each cluster to an existing URL (refresh/expand) or a new planned URL with an explicit page template.",
        "Flag any existing URLs competing for the same cluster and specify a consolidation, canonical, or 301 redirect action."
      ]
    },
    {
      "stepTitle": "Score and Sequence Execution Priority",
      "actions": [
        "Score each mapped page on business relevance (1-3), SERP winnability (1-3), and traffic/conversion upside.",
        "Output a prioritized keyword-to-URL mapping matrix sorted by ROI tier and funnel stage."
      ]
    }
  ],
  "rules": [
    "Cluster Rule: Two keywords belong on the same page if they share >= 30% of top-10 SERP URLs and require the same content format.",
    "Priority Score = (Business Relevance * 2) + Winnability + Search Demand Tier.",
    "Never map both a parent category term and its exact synonym onto separate URLs; consolidate into one authoritative page."
  ],
  "pitfalls": [
    "Grouping keywords purely by lexical similarity when the SERP shows completely different user intents (for example, 'CRM definition' vs. 'CRM software').",
    "Chasing high-volume informational head terms that have zero realistic path to product conversion.",
    "Ignoring existing ranking pages and publishing duplicate articles that trigger internal cannibalization."
  ],
  "checklist": [
    "Cleaned keyword-to-URL mapping spreadsheet with primary keyword, secondary keywords, intent tag, and target template.",
    "Cannibalization resolution log listing overlapping URLs and recommended consolidate/redirect actions.",
    "Prioritized content queue segmented by funnel stage (BOFU transactional/comparison first, then MOFU/TOFU).",
    "Verified SERP format match for every Tier-1 target cluster."
  ]
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
