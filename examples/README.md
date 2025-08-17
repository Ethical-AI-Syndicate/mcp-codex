# MCP Codex Examples

This directory contains example code demonstrating how to use the MCP Codex framework.

## Getting Started

1. **Setup Environment**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run Examples**
   ```bash
   python examples/public_basic_workflow.py
   python examples/public_plugin_example.py
   ```

## Examples

### Basic Workflow (`public_basic_workflow.py`)
Demonstrates how to:
- Create a simple workflow
- Execute workflow steps
- Use the analytics provider (if enabled)
- Handle errors gracefully

**Key concepts:**
- Provider auto-registration
- Null provider pattern for optional features
- Async workflow execution

### Plugin System (`public_plugin_example.py`)  
Shows how to:
- Implement custom analytics and metrics providers
- Register providers with the framework
- Use the plugin architecture for extensibility

**Key concepts:**
- Interface-based design
- Provider registration
- Custom implementation examples

## Configuration

All examples respect environment variables:

- `ENABLE_ANALYTICS=true` - Enable analytics tracking
- `ENABLE_METRICS=true` - Enable metrics collection  
- `ENABLE_PAYMENTS=true` - Enable payment processing
- `ENABLE_PREDICTIONS=true` - Enable predictive analytics

## Architecture Overview

The MCP Codex framework uses a plugin-based architecture where:

1. **Core interfaces** define contracts for providers
2. **Provider registry** manages pluggable components
3. **Null providers** ensure graceful degradation when features are disabled
4. **Auto-registration** enables environment-based configuration

This design allows:
- Easy testing with mock providers
- Optional features that don't break core functionality
- Clean separation between public framework and proprietary features
- Runtime configuration without code changes

## Best Practices

1. **Always use providers** instead of direct imports to business logic
2. **Check feature flags** before using optional functionality
3. **Handle provider failures** gracefully with try/catch blocks
4. **Use environment variables** for configuration instead of hardcoded values
5. **Test with null providers** to ensure core functionality works independently

## Next Steps

- See `docs/` for detailed API documentation
- Check `src/common/interfaces.py` for all available provider interfaces
- Look at `src/common/providers.py` for auto-registration logic
- Review `config/public-template.yml` for configuration options