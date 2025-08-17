# MCP Code

**Open-source AI development framework for collaborative programming**

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Overview

MCP Code is an open-source framework that provides a plugin-based architecture for AI-assisted software development. Built with extensibility in mind, it offers core interfaces for analytics, metrics, payments, and predictions while maintaining clean separation between framework and business logic.

### 🌟 Key Features

- **Plugin Architecture**: Extensible provider system for custom implementations
- **Interface-Based Design**: Clean abstractions for analytics, metrics, and predictions
- **Null Provider Pattern**: Graceful degradation when optional features are disabled
- **Environment-Based Configuration**: Runtime configuration without code changes
- **CLI Tools**: Command-line interface for development workflows
- **Microservices Ready**: Foundation for scalable service architectures

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Redis (for caching)
- SQLite (development) or PostgreSQL (production)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/ethical-ai-syndicate/mcp-code.git
   cd mcp-code
   ```

2. **Set up environment:**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run examples:**
   ```bash
   python examples/public_basic_workflow.py
   python examples/public_plugin_example.py
   ```

## 🏗️ Architecture

### Core Components

| Component | Purpose |
|-----------|---------|
| **Common Interfaces** | Abstract base classes for providers |
| **Provider Registry** | Plugin management and registration |
| **CLI Tools** | Command-line development tools |
| **Base Agent** | Foundation for AI agent implementations |

### Plugin System

The framework uses a provider-based architecture:

```python
from src.common.interfaces import AnalyticsProvider
from src.common.providers import register_analytics_provider

class MyAnalyticsProvider(AnalyticsProvider):
    def track_cost(self, item_id: str, cost: float, metadata=None):
        # Custom implementation
        pass

# Register your provider
register_analytics_provider(MyAnalyticsProvider())
```

## 📚 Examples

### Basic Workflow

```python
from src.common.providers import get_analytics_provider

# Get provider (null provider if not configured)
analytics = get_analytics_provider()

# Track events
analytics.track_cost("task_001", 0.05)
analytics.track_value("task_001", 0.25)

# Calculate ROI
roi = analytics.calculate_roi(24)  # Last 24 hours
```

### Custom Provider

```python
from src.common.interfaces import MetricsProvider
from src.common.providers import register_metrics_provider

class PrometheusMetricsProvider(MetricsProvider):
    def increment_counter(self, name: str, value: float = 1.0, tags=None):
        # Send to Prometheus
        pass

register_metrics_provider(PrometheusMetricsProvider())
```

## 🔧 Configuration

### Environment Variables

```bash
# Feature flags
ENABLE_ANALYTICS=false
ENABLE_METRICS=true
ENABLE_PAYMENTS=false
ENABLE_PREDICTIONS=false

# Database
DATABASE_URL=sqlite:///data/mcp.db

# Cache
REDIS_URL=redis://localhost:6379/0

# Security
SECRET_KEY=your-secret-key-here
```

### Configuration File

Copy `config/public-template.yml` and customize:

```yaml
framework:
  name: "MCP Code"
  version: "1.0.0"
  log_level: "INFO"

features:
  analytics: "${ENABLE_ANALYTICS:-false}"
  metrics: "${ENABLE_METRICS:-true}"

database:
  url: "${DATABASE_URL:-sqlite:///data/mcp.db}"
```

## 📦 Available Interfaces

### AnalyticsProvider
- `track_cost()` - Track cost events
- `track_value()` - Track value events  
- `get_total_cost()` - Get cost totals
- `calculate_roi()` - Calculate ROI

### MetricsProvider
- `increment_counter()` - Increment counters
- `record_gauge()` - Record gauge values
- `record_histogram()` - Record histogram data

### PaymentProvider
- `process_payment()` - Process payments
- `validate_payment_method()` - Validate payment methods
- `get_supported_currencies()` - Get supported currencies

### PredictionProvider
- `predict_performance()` - Predict task performance
- `estimate_completion_time()` - Estimate completion times

## 🛠️ Development

### Project Structure

```
src/
├── common/           # Core framework components
│   ├── interfaces.py # Provider interfaces
│   ├── providers.py  # Provider registry
│   └── ...          # Utilities and helpers
├── agents/          # Base agent implementations
└── ...

cli/                 # Command-line tools
examples/           # Usage examples
config/             # Configuration templates
tests/              # Test suite
```

### Running Tests

```bash
# Run all tests
make test

# Run specific tests
python -m pytest tests/unit/test_basic.py
```

### Code Quality

```bash
# Format code
make format

# Run linting
make lint
```

## 🎯 Use Cases

### Analytics Integration

```python
# Custom analytics for cost tracking
class CloudCostAnalytics(AnalyticsProvider):
    def track_cost(self, item_id: str, cost: float, metadata=None):
        # Track AWS/GCP costs
        self.cloud_billing.record_cost(cost, metadata)
```

### Metrics Collection

```python
# Custom metrics for monitoring
class DatadogMetrics(MetricsProvider):
    def increment_counter(self, name: str, value: float = 1.0, tags=None):
        self.datadog_client.increment(name, value, tags)
```

### Payment Processing

```python
# Custom payment provider
class StripePayments(PaymentProvider):
    def process_payment(self, amount: float, currency: str, metadata):
        return self.stripe_client.charge(amount, currency)
```

## 🤝 Contributing

We welcome contributions! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

See [examples/README.md](examples/README.md) for detailed contribution guidelines.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Documentation**: See `examples/` and `src/common/`
- **Issues**: [GitHub Issues](https://github.com/ethical-ai-syndicate/mcp-code/issues)
- **Examples**: [examples/README.md](examples/README.md)

## 🔄 Changelog

- **v1.0.0**: Initial release with plugin architecture
- Plugin system with provider interfaces
- Null provider pattern for optional features
- CLI tools and examples
- Environment-based configuration

---

**MCP Code** - Building the foundation for AI-powered development tools.