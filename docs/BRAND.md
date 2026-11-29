# Shapley — Brand & Naming Migration Guide

Shapley is the inference economics control plane. Named for the **Shapley value** —
the game-theoretic method for fair cost attribution — because that is what the
product does: it attributes every dollar of inference spend to an org, agent,
policy, and provider, with receipts.

- **Tagline:** *Optimize inference. Prove the savings.*
- **Descriptor:** The inference economics control plane.
- **Personality:** Analytical, transparent, precise. Evidence over adjectives.

## Canonical forms

| Context | Form |
|---------|------|
| Wordmark | `shapley.` (lowercase, terminal period) |
| UI / nav / all-caps | `SHAPLEY` |
| Prose | `Shapley` (title case) |
| Python package / CLI / PyPI | `shapley` |
| Metric vocabulary | `goodput` — **lowercase unit**, italicized on first use; never a product name |

**Key rule:** `goodput` (cost per successful outcome) is what Shapley measures.
Shapley is the brand; goodput is the metric. Never write "Goodput" as a product
name and never write "shapley" for the metric.

## What was renamed (Goodput → Shapley rebrand)

| Surface | Old | New |
|---------|-----|-----|
| Python package | `cost_aware_model_router` | `shapley` |
| Distribution / PyPI | `cost-aware-model-router` | `shapley` |
| Console script | `cost-router` | `shapley` |
| Prose / UI title | `Cost-Aware Model Router` | `Shapley` |
| Docker Compose service & volume | `cost-router`, `cost_router_data` | `shapley`, `shapley_data` |

## What deliberately was NOT renamed

- **OTel / Prometheus namespace stays `cost_router.*`.** Metric names
  (`cost_router_requests_total`, `cost_router_spend_usd_total`,
  `cost_router_circuit_state`, `cost_router_goodput_usd`) and span attributes
  (`cost_router.org_id`, `cost_router.selected_tier`, …) are a **stable external
  API contract**. Do not rename them — existing scrape configs, dashboards, and
  alert rules depend on them. See ADR-018.
- Historical records: `CHANGELOG.md`, ADRs 001–017, and
  `docs/designs/cost-aware-model-router-m1.md` keep the old name verbatim.
- GitHub remote remains `creova-gif/cost-aware-model-router` until the repo is
  renamed on GitHub (redirects keep old links valid).

## Voice

Two imperative clauses define the tagline; never merge or paraphrase them.
Headline form: **quantified claim → mechanism → proof** ("Every dollar
attributed. Every outcome proven." / "Route to the frontier. Keep the
receipt."). Numbers always carry units and provenance tags.

Say: *goodput, verified savings, attributed, tier lane, decision node,
circuit-open, provenance.*
Never say: *cheaper tokens, AI magic, "optimize" (unquantified), savings
(unverifiable), seamless.*

## Visual system (summary)

Full spec lives in the Paper file `Shapley — Brand Identity & Design System`.

- **Mark:** three tier lanes converging on a ringed decision node; the verified
  route exits up-right in `verified` green.
- **Palette:** vellum `#FAFAF7`, ink `#101418`, verified `#0E7A4F`, amber
  `#C77F00`, circuit `#C4321F`, cobalt `#3B6FD4`; dark: obsidian/phosphor.
- **Type:** Space Grotesk (display), Inter (body), JetBrains Mono (data/mono) —
  all OFL, self-hostable.
- **Motion:** 120/240/480 ms, `cubic-bezier(.2,0,0,1)`. State is never conveyed
  by color alone.
- **Asset naming:** `shapley-[asset]-[variant]@[scale]` (e.g.
  `shapley-mark-ink@2x.png`).

## Caveats

Naming screening was directional, not legal clearance — run a trademark search
before public launch. PyPI name, GitHub org, domains, and social handles are
pending registration.
