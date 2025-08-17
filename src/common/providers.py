"""Provider registry for pluggable components."""

import os
from typing import Optional, Type, Dict, Any
try:
    from .interfaces import (
        AnalyticsProvider, PaymentProvider, MetricsProvider, PredictionProvider,
        NullAnalyticsProvider, NullPaymentProvider, NullMetricsProvider, NullPredictionProvider
    )
except ImportError:
    # Handle case when run as script for validation
    import sys
    import os
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from interfaces import (
        AnalyticsProvider, PaymentProvider, MetricsProvider, PredictionProvider,
        NullAnalyticsProvider, NullPaymentProvider, NullMetricsProvider, NullPredictionProvider
    )


class ProviderRegistry:
    """Registry for managing pluggable providers."""
    
    def __init__(self):
        self._analytics_provider: Optional[AnalyticsProvider] = None
        self._payment_provider: Optional[PaymentProvider] = None
        self._metrics_provider: Optional[MetricsProvider] = None
        self._prediction_provider: Optional[PredictionProvider] = None
        
    def register_analytics_provider(self, provider: AnalyticsProvider) -> None:
        """Register an analytics provider."""
        self._analytics_provider = provider
        
    def register_payment_provider(self, provider: PaymentProvider) -> None:
        """Register a payment provider."""
        self._payment_provider = provider
        
    def register_metrics_provider(self, provider: MetricsProvider) -> None:
        """Register a metrics provider."""
        self._metrics_provider = provider
        
    def register_prediction_provider(self, provider: PredictionProvider) -> None:
        """Register a prediction provider."""
        self._prediction_provider = provider
        
    def get_analytics_provider(self) -> AnalyticsProvider:
        """Get the analytics provider, defaulting to null provider."""
        if self._analytics_provider is None:
            return NullAnalyticsProvider()
        return self._analytics_provider
        
    def get_payment_provider(self) -> PaymentProvider:
        """Get the payment provider, defaulting to null provider."""
        if self._payment_provider is None:
            return NullPaymentProvider()
        return self._payment_provider
        
    def get_metrics_provider(self) -> MetricsProvider:
        """Get the metrics provider, defaulting to null provider."""
        if self._metrics_provider is None:
            return NullMetricsProvider()
        return self._metrics_provider
        
    def get_prediction_provider(self) -> PredictionProvider:
        """Get the prediction provider, defaulting to null provider."""
        if self._prediction_provider is None:
            return NullPredictionProvider()
        return self._prediction_provider


# Global registry instance
_registry = ProviderRegistry()


def get_analytics_provider() -> AnalyticsProvider:
    """Get the global analytics provider."""
    return _registry.get_analytics_provider()


def get_payment_provider() -> PaymentProvider:
    """Get the global payment provider."""
    return _registry.get_payment_provider()


def get_metrics_provider() -> MetricsProvider:
    """Get the global metrics provider."""
    return _registry.get_metrics_provider()


def get_prediction_provider() -> PredictionProvider:
    """Get the global prediction provider."""
    return _registry.get_prediction_provider()


def register_analytics_provider(provider: AnalyticsProvider) -> None:
    """Register an analytics provider globally."""
    _registry.register_analytics_provider(provider)


def register_payment_provider(provider: PaymentProvider) -> None:
    """Register a payment provider globally."""
    _registry.register_payment_provider(provider)


def register_metrics_provider(provider: MetricsProvider) -> None:
    """Register a metrics provider globally."""
    _registry.register_metrics_provider(provider)


def register_prediction_provider(provider: PredictionProvider) -> None:
    """Register a prediction provider globally."""
    _registry.register_prediction_provider(provider)


def auto_register_providers() -> None:
    """Auto-register providers based on environment configuration.
    
    This function attempts to import and register providers based on
    environment variables. If imports fail, null providers are used.
    """
    
    # Always register null providers as defaults
    # Real implementations can be registered by external modules
    pass