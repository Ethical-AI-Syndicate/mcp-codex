"""Basic MCP Codex Workflow Example.

This example demonstrates how to use the MCP Codex framework
to create and execute a simple workflow.
"""

import os
import asyncio
from typing import Dict, Any

# Import the public MCP Codex interfaces
from src.common.interfaces import MetricsProvider
from src.common.providers import get_analytics_provider, auto_register_providers


async def create_simple_workflow() -> Dict[str, Any]:
    """Create a simple workflow example."""
    
    # Auto-register providers based on environment configuration
    auto_register_providers()
    
    # Get the analytics provider (will be null provider if not configured)
    analytics = get_analytics_provider()
    
    workflow_data = {
        "id": "example-workflow-001",
        "name": "Basic Task Processing",
        "description": "Example workflow showing MCP Codex capabilities",
        "steps": [
            {
                "id": "step-1",
                "name": "Initialize Task",
                "type": "initialization",
                "config": {
                    "timeout": 30,
                    "retry_count": 3
                }
            },
            {
                "id": "step-2", 
                "name": "Process Data",
                "type": "processing",
                "config": {
                    "parallel": True,
                    "batch_size": 10
                }
            },
            {
                "id": "step-3",
                "name": "Generate Output",
                "type": "output",
                "config": {
                    "format": "json",
                    "validate": True
                }
            }
        ]
    }
    
    # Track workflow creation cost (if analytics enabled)
    analytics.track_cost("workflow_creation", 0.01, {"workflow_id": workflow_data["id"]})
    
    print(f"Created workflow: {workflow_data['name']}")
    print(f"Steps: {len(workflow_data['steps'])}")
    
    return workflow_data


async def execute_workflow_step(step: Dict[str, Any]) -> bool:
    """Execute a single workflow step."""
    
    print(f"Executing step: {step['name']}")
    
    # Simulate step execution
    await asyncio.sleep(0.1)
    
    # Track step completion
    analytics = get_analytics_provider()
    analytics.track_value("step_completion", 1.0, {"step_id": step["id"]})
    
    print(f"✓ Completed step: {step['name']}")
    return True


async def run_workflow(workflow: Dict[str, Any]) -> bool:
    """Run the complete workflow."""
    
    print(f"\n🚀 Starting workflow: {workflow['name']}")
    
    try:
        # Execute each step in sequence
        for step in workflow["steps"]:
            success = await execute_workflow_step(step)
            if not success:
                print(f"❌ Workflow failed at step: {step['name']}")
                return False
        
        # Track workflow completion
        analytics = get_analytics_provider()
        analytics.track_value("workflow_completion", 10.0, {"workflow_id": workflow["id"]})
        
        print(f"✅ Workflow completed successfully: {workflow['name']}")
        return True
        
    except Exception as e:
        print(f"❌ Workflow failed with error: {e}")
        return False


async def main():
    """Main example function."""
    
    print("MCP Codex Basic Workflow Example")
    print("================================\n")
    
    # Check if analytics is enabled
    analytics_enabled = os.getenv("ENABLE_ANALYTICS", "false").lower() == "true"
    print(f"Analytics enabled: {analytics_enabled}")
    
    # Create and run workflow
    workflow = await create_simple_workflow()
    success = await run_workflow(workflow)
    
    if success:
        # Show analytics if enabled
        if analytics_enabled:
            analytics = get_analytics_provider()
            total_cost = analytics.get_total_cost(24)
            roi = analytics.calculate_roi(24)
            print(f"\n📊 Analytics Summary:")
            print(f"   Total cost: ${total_cost:.4f}")
            print(f"   ROI: {roi:.2f}%")
    
    print("\n✨ Example completed!")


if __name__ == "__main__":
    # Run the example
    asyncio.run(main())