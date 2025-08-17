"""MCP Codex Plugin System Example.

This example shows how to extend MCP Codex with custom providers
using the plugin interface system.
"""

from typing import Dict, Any, Optional, List
from src.common.interfaces import AnalyticsProvider, MetricsProvider
from src.common.providers import register_analytics_provider, register_metrics_provider


class CustomAnalyticsProvider(AnalyticsProvider):
    """Example custom analytics provider implementation."""
    
    def __init__(self):
        self.costs = []
        self.values = []
        print("🔌 Custom Analytics Provider initialized")
    
    def track_cost(self, item_id: str, cost: float, metadata: Optional[Dict[str, Any]] = None) -> None:
        """Track a cost event."""
        event = {
            "item_id": item_id,
            "cost": cost,
            "metadata": metadata or {},
            "timestamp": "2024-01-01T00:00:00Z"  # Simplified for example
        }
        self.costs.append(event)
        print(f"💰 Tracked cost: {item_id} = ${cost:.4f}")
    
    def track_value(self, item_id: str, value: float, metadata: Optional[Dict[str, Any]] = None) -> None:
        """Track a value event."""
        event = {
            "item_id": item_id,
            "value": value,
            "metadata": metadata or {},
            "timestamp": "2024-01-01T00:00:00Z"  # Simplified for example
        }
        self.values.append(event)
        print(f"💎 Tracked value: {item_id} = ${value:.4f}")
    
    def get_total_cost(self, since_hours: int = 24) -> float:
        """Get total cost in time window."""
        return sum(event["cost"] for event in self.costs)
    
    def calculate_roi(self, since_hours: int = 24) -> float:
        """Calculate ROI percentage."""
        total_cost = self.get_total_cost(since_hours)
        total_value = sum(event["value"] for event in self.values)
        
        if total_cost == 0:
            return 0.0
        
        return ((total_value - total_cost) / total_cost) * 100


class CustomMetricsProvider(MetricsProvider):
    """Example custom metrics provider implementation."""
    
    def __init__(self):
        self.metrics = {}
        print("📊 Custom Metrics Provider initialized")
    
    def increment_counter(self, name: str, value: float = 1.0, tags: Optional[Dict[str, str]] = None) -> None:
        """Increment a counter metric."""
        key = f"counter_{name}"
        if key not in self.metrics:
            self.metrics[key] = 0
        self.metrics[key] += value
        print(f"📈 Counter {name}: {self.metrics[key]}")
    
    def record_gauge(self, name: str, value: float, tags: Optional[Dict[str, str]] = None) -> None:
        """Record a gauge metric."""
        key = f"gauge_{name}"
        self.metrics[key] = value
        print(f"📏 Gauge {name}: {value}")
    
    def record_histogram(self, name: str, value: float, tags: Optional[Dict[str, str]] = None) -> None:
        """Record a histogram metric."""
        key = f"histogram_{name}"
        if key not in self.metrics:
            self.metrics[key] = []
        self.metrics[key].append(value)
        print(f"📊 Histogram {name}: added {value}")


def setup_custom_providers():
    """Setup custom providers for this example."""
    
    print("🔧 Setting up custom providers...")
    
    # Register custom analytics provider
    analytics_provider = CustomAnalyticsProvider()
    register_analytics_provider(analytics_provider)
    
    # Register custom metrics provider
    metrics_provider = CustomMetricsProvider()
    register_metrics_provider(metrics_provider)
    
    print("✅ Custom providers registered successfully!")


def demonstrate_plugin_usage():
    """Demonstrate using the plugin system."""
    
    from src.common.providers import get_analytics_provider, get_metrics_provider
    
    print("\n🎯 Demonstrating plugin usage...")
    
    # Get providers (will be our custom ones)
    analytics = get_analytics_provider()
    metrics = get_metrics_provider()
    
    # Simulate some application activity
    print("\n🏃‍♂️ Simulating application activity...")
    
    # Track some costs and values
    analytics.track_cost("task_001", 0.05, {"task_type": "data_processing"})
    analytics.track_cost("task_002", 0.03, {"task_type": "model_inference"})
    analytics.track_value("task_001", 0.25, {"output_quality": "high"})
    analytics.track_value("task_002", 0.15, {"output_quality": "medium"})
    
    # Record some metrics
    metrics.increment_counter("tasks_completed", 2.0)
    metrics.record_gauge("cpu_usage", 75.5)
    metrics.record_histogram("response_time", 0.125)
    metrics.record_histogram("response_time", 0.098)
    
    # Show analytics summary
    total_cost = analytics.get_total_cost()
    roi = analytics.calculate_roi()
    
    print(f"\n📊 Analytics Summary:")
    print(f"   Total Cost: ${total_cost:.4f}")
    print(f"   ROI: {roi:.2f}%")


def main():
    """Main example function."""
    
    print("MCP Codex Plugin System Example")
    print("===============================\n")
    
    # Setup custom providers
    setup_custom_providers()
    
    # Demonstrate usage
    demonstrate_plugin_usage()
    
    print("\n✨ Plugin example completed!")
    print("\n💡 Key takeaways:")
    print("   • MCP Codex uses a plugin-based architecture")
    print("   • You can implement custom providers for analytics, metrics, etc.")
    print("   • Providers are registered globally and used throughout the framework")
    print("   • This enables easy extensibility and customization")


if __name__ == "__main__":
    main()