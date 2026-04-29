"""Common identifier types used across all contract layers."""

from typing import NewType

RunId = NewType("RunId", str)
TenantId = NewType("TenantId", str)
WorkspaceId = NewType("WorkspaceId", str)
ConnectorId = NewType("ConnectorId", str)
StageId = NewType("StageId", str)
SourceSnapshotId = NewType("SourceSnapshotId", str)
NormalizedSnapshotId = NewType("NormalizedSnapshotId", str)
KPICanonicalId = NewType("KPICanonicalId", str)
LaneId = NewType("LaneId", str)
PatternId = NewType("PatternId", str)
RCAHypothesisId = NewType("RCAHypothesisId", str)
ScenarioId = NewType("ScenarioId", str)
PolicyId = NewType("PolicyId", str)
ActionId = NewType("ActionId", str)
BundleId = NewType("BundleId", str)
AuditRefId = NewType("AuditRefId", str)
EvidenceRefId = NewType("EvidenceRefId", str)
