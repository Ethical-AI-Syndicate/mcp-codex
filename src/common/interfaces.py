"""Core interfaces for MCP Codex framework.

This module defines abstract base classes that allow decoupling
of business logic from core framework components.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional, List
from datetime import datetime


class AnalyticsProvider(ABC):
    """Abstract interface for analytics providers."""
    
    @abstractmethod
    def track_cost(self, item_id: str, cost: float, metadata: Optional[Dict[str, Any]] = None) -> None:
        """Track a cost event."""
        pass
    
    @abstractmethod
    def track_value(self, item_id: str, value: float, metadata: Optional[Dict[str, Any]] = None) -> None:
        """Track a value event."""
        pass
    
    @abstractmethod
    def get_total_cost(self, since_hours: int = 24) -> float:
        """Get total cost in time window."""
        pass
    
    @abstractmethod
    def calculate_roi(self, since_hours: int = 24) -> float:
        """Calculate ROI percentage."""
        pass


class PaymentProvider(ABC):
    """Abstract interface for payment providers."""
    
    @abstractmethod
    def process_payment(self, amount: float, currency: str, metadata: Dict[str, Any]) -> Dict[str, Any]:
        """Process a payment transaction."""
        pass
    
    @abstractmethod
    def validate_payment_method(self, payment_method: Dict[str, Any]) -> bool:
        """Validate a payment method."""
        pass
    
    @abstractmethod
    def get_supported_currencies(self) -> List[str]:
        """Get list of supported currencies."""
        pass


class MetricsProvider(ABC):
    """Abstract interface for metrics collection."""
    
    @abstractmethod
    def increment_counter(self, name: str, value: float = 1.0, tags: Optional[Dict[str, str]] = None) -> None:
        """Increment a counter metric."""
        pass
    
    @abstractmethod
    def record_gauge(self, name: str, value: float, tags: Optional[Dict[str, str]] = None) -> None:
        """Record a gauge metric."""
        pass
    
    @abstractmethod
    def record_histogram(self, name: str, value: float, tags: Optional[Dict[str, str]] = None) -> None:
        """Record a histogram metric."""
        pass


class PredictionProvider(ABC):
    """Abstract interface for prediction engines."""
    
    @abstractmethod
    def predict_performance(self, task_data: Dict[str, Any]) -> Dict[str, Any]:
        """Predict task performance."""
        pass
    
    @abstractmethod
    def estimate_completion_time(self, task_complexity: float) -> float:
        """Estimate task completion time in hours."""
        pass


# Default null implementations for optional features
class NullAnalyticsProvider(AnalyticsProvider):
    """No-op analytics provider for when analytics is disabled."""
    
    def track_cost(self, item_id: str, cost: float, metadata: Optional[Dict[str, Any]] = None) -> None:
        pass
    
    def track_value(self, item_id: str, value: float, metadata: Optional[Dict[str, Any]] = None) -> None:
        pass
    
    def get_total_cost(self, since_hours: int = 24) -> float:
        return 0.0
    
    def calculate_roi(self, since_hours: int = 24) -> float:
        return 0.0


class NullPaymentProvider(PaymentProvider):
    """No-op payment provider for when payments are disabled."""
    
    def process_payment(self, amount: float, currency: str, metadata: Dict[str, Any]) -> Dict[str, Any]:
        return {"status": "disabled", "message": "Payment processing disabled"}
    
    def validate_payment_method(self, payment_method: Dict[str, Any]) -> bool:
        return False
    
    def get_supported_currencies(self) -> List[str]:
        return []


class NullMetricsProvider(MetricsProvider):
    """No-op metrics provider for when metrics are disabled."""
    
    def increment_counter(self, name: str, value: float = 1.0, tags: Optional[Dict[str, str]] = None) -> None:
        pass
    
    def record_gauge(self, name: str, value: float, tags: Optional[Dict[str, str]] = None) -> None:
        pass
    
    def record_histogram(self, name: str, value: float, tags: Optional[Dict[str, str]] = None) -> None:
        pass


class NullPredictionProvider(PredictionProvider):
    """No-op prediction provider for when predictions are disabled."""
    
    def predict_performance(self, task_data: Dict[str, Any]) -> Dict[str, Any]:
        return {"estimated_duration": 1.0, "confidence": 0.0}
    
    def estimate_completion_time(self, task_complexity: float) -> float:
        return 1.0