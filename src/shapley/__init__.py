from __future__ import annotations

from shapley.adapters import (
    AnthropicAdapter,
    DeterministicFixtureAdapter,
    OpenAICompatibleAdapter,
    ProviderAdapter,
)
from shapley.dashboard import render_live_finops_dashboard_html
from shapley.gateway import (
    ChatCompletionRequest,
    ChatCompletionResponse,
    ChatMessage,
    OpenAIRouterGateway,
    ShadowComparisonRecord,
    ThermostatBlockedError,
)
from shapley.governance import (
    AuthDecision,
    TenantAuthRegistry,
    TenantKeyRecord,
    TenantRole,
    TokenBucketRateLimiter,
)
from shapley.judge import (
    DeterministicRubricJudge,
    HoldoutGeneralizationReport,
    JudgeVerdict,
    LLMJudge,
    OutOfSamplePolicyAuditor,
    RubricCriterion,
)
from shapley.learner import (
    ArmStats,
    ComplexityBucket,
    ContextualBanditConfig,
    ContextualBanditRouter,
)
from shapley.metrics import render_prometheus_metrics
from shapley.registry import MultiProviderAdapter
from shapley.resilience import (
    BoundedTTLCache,
    CircuitBreakerConfig,
    CircuitState,
    FallbackChainAdapter,
    ProviderCircuitBreaker,
)
from shapley.schemas import (
    ModelTier,
    PolicyKind,
    PolicyResult,
    PolicySpec,
    PricingCatalog,
    ProvenanceTag,
    SavingsReceipt,
    TaskCategory,
    WorkloadItem,
)
from shapley.server import create_router_http_server
from shapley.store import SQLiteEconomicsStore
from shapley.telemetry import InMemorySpanExporter, OTelSpanRecord
from shapley.thermostat import (
    AgentBudgetThermostat,
    BudgetPolicy,
    SpendLedgerEntry,
    SpendSummary,
    ThermostatAction,
    ThermostatDecision,
)

__version__ = "0.4.0"


def healthcheck() -> str:
    return "ok"


__all__ = [
    "AgentBudgetThermostat",
    "AnthropicAdapter",
    "ArmStats",
    "AuthDecision",
    "BoundedTTLCache",
    "BudgetPolicy",
    "ChatCompletionRequest",
    "ChatCompletionResponse",
    "ChatMessage",
    "CircuitBreakerConfig",
    "CircuitState",
    "ComplexityBucket",
    "ContextualBanditConfig",
    "ContextualBanditRouter",
    "DeterministicFixtureAdapter",
    "DeterministicRubricJudge",
    "FallbackChainAdapter",
    "HoldoutGeneralizationReport",
    "InMemorySpanExporter",
    "JudgeVerdict",
    "LLMJudge",
    "ModelTier",
    "MultiProviderAdapter",
    "OTelSpanRecord",
    "OpenAICompatibleAdapter",
    "OpenAIRouterGateway",
    "OutOfSamplePolicyAuditor",
    "PolicyKind",
    "PolicyResult",
    "PolicySpec",
    "PricingCatalog",
    "ProvenanceTag",
    "ProviderAdapter",
    "ProviderCircuitBreaker",
    "RubricCriterion",
    "SQLiteEconomicsStore",
    "SavingsReceipt",
    "ShadowComparisonRecord",
    "SpendLedgerEntry",
    "SpendSummary",
    "TaskCategory",
    "TenantAuthRegistry",
    "TenantKeyRecord",
    "TenantRole",
    "ThermostatAction",
    "ThermostatBlockedError",
    "ThermostatDecision",
    "TokenBucketRateLimiter",
    "WorkloadItem",
    "__version__",
    "create_router_http_server",
    "healthcheck",
    "render_live_finops_dashboard_html",
    "render_prometheus_metrics",
]
