# ADR-018: Rebrand to Shapley
- **Status:** Accepted
- **Owner:** Justin Mafie

## Context

The project shipped v0.4.0 under the working name `cost-aware-model-router`, a descriptive placeholder rather than a brand. A structured naming exercise screened ~20 candidates (Goodput, Ledgerline, Paravel, Attesta, Routecraft, Gittins, Pareta, Shapley, and 12 eliminated on live namespace conflicts: Warrant/WorkOS, Bursar, Waybill/YC S26, Reckon, Assay, Precept, Numeraire, Touchstone, Plimsoll, Lodestone, Ternary, Demux). The founder selected **Shapley** — named for the Shapley value, the game-theoretic math of fair cost attribution, which is the product's core function (attributing inference spend to orgs, agents, policies, and providers).

## Decision

1. Package, CLI, and module rename: `cost_aware_model_router` → `shapley`, `cost-router` → `shapley`, `Cost-Aware Model Router` → `Shapley` across `src/`, `tests/`, `pyproject.toml`, `Dockerfile`, `docker-compose.yml`, README, CONTRIBUTING, and docs.
2. PyPI/artifact name: `shapley`. Console script: `shapley` (e.g. `shapley serve`, `shapley demo`).
3. **Observability contract is NOT renamed.** Prometheus metrics (`cost_router_requests_total`, `cost_router_spend_usd_total`, `cost_router_circuit_state`, `cost_router_goodput_usd`, …) and OTel span attributes (`cost_router.*`) are a stable external API. Any deployed scrape config, dashboard, or alert referencing `cost_router.*` keeps working. A future `shapley_*` alias series may be added but `cost_router_*` must not be removed without a major-version bump.
4. **"Goodput" survives as a metric term, never a brand.** `cost_per_successful_outcome_usd` / `cost_router_goodput_usd` stay; prose uses lowercase *goodput* for the unit and `Shapley` for the product.
5. GitHub URLs still point at `creova-gif/cost-aware-model-router` until the remote repo is renamed (GitHub redirects make old links valid either way). Remote repo rename and handle/domain registration are external actions pending owner action.
6. Historical records (CHANGELOG entries, ADRs 001–017, `docs/designs/cost-aware-model-router-m1.md`) retain the old name verbatim — they describe releases and decisions made under it.
7. Docker Compose named volume renamed `cost_router_data` → `shapley_data`. Orphaned old volume data can be recovered via `docker volume inspect cost_router_data` if needed.

## Alternatives Considered

- **Goodput** (raw-score leader, 31/35): demoted because the founder preferred the attribution thesis; retained as the product's core metric vocabulary.
- **Renaming the `cost_router.*` metric namespace to `shapley_*`:** rejected — it silently breaks every existing Prometheus scrape config and alert rule. Metric names are an API contract, not brand surface.
- **Keep working name:** rejected — no brand identity, poor recall/searchability, no naming exercise would ever produce it.

## Consequences & Failure Modes

- **Import breakage for downstream consumers** (`from cost_aware_model_router import …`): mitigated by a coordinated rename in one commit; documented in the migration doc (`docs/BRAND.md`).
- **Two namespace spellings coexist** (`shapley` package vs `cost_router.*` metrics): intentional and documented; risk is a future contributor "helpfully" renaming metric names — flagged here and in `docs/BRAND.md`.
- **Squatting risk** on `shapley` PyPI name / GitHub org / domains: noted; securing them is pending owner action before public launch.
- **No legal clearance:** screening was directional only; trademark search required before marketing use.
