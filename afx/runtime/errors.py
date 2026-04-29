"""AFX runtime errors."""


class AfxError(Exception):
    """Base exception for AFX runtime errors."""
    pass


class FailClosedError(AfxError):
    """Raised when a stage fails closed."""
    pass


class ContractValidationError(AfxError):
    """Raised when a contract validation fails."""
    pass


class TenantIsolationError(AfxError):
    """Raised when tenant isolation is violated."""
    pass


class AuditError(AfxError):
    """Raised when audit requirements are not met."""
    pass


class PublicSafeViolationError(AfxError):
    """Raised when public-safe output rules are violated."""
    pass
