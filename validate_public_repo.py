#!/usr/bin/env python3
"""Validation script for public MCP Code repository."""

import os
import sys
import importlib.util


def check_file_exists(filepath):
    """Check if a file exists."""
    if os.path.exists(filepath):
        print(f"✅ {filepath}")
        return True
    else:
        print(f"❌ Missing: {filepath}")
        return False


def check_no_secrets():
    """Check for any hardcoded secrets."""
    import subprocess
    
    # Check for patterns that might indicate secrets
    result = subprocess.run([
        'grep', '-r', '-E', 
        '(sk-[a-zA-Z0-9]{48}|ghp_[a-zA-Z0-9]{36}|AKIA[0-9A-Z]{16})',
        '--include=*.py', '--include=*.yml', '--include=*.md', '.'
    ], capture_output=True, text=True)
    
    if result.returncode == 0 and result.stdout.strip():
        print("❌ Found potential secrets:")
        print(result.stdout)
        return False
    else:
        print("✅ No hardcoded secrets found")
        return True


def check_syntax(filepath):
    """Check Python file syntax."""
    try:
        with open(filepath, 'r') as f:
            compile(f.read(), filepath, 'exec')
        print(f"✅ Syntax OK: {filepath}")
        return True
    except Exception as e:
        print(f"❌ Syntax error in {filepath}: {e}")
        return False


def main():
    """Run validation checks."""
    print("🔍 Validating MCP Code Public Repository")
    print("=" * 40)
    
    checks_passed = 0
    total_checks = 0
    
    # Check required files exist
    required_files = [
        "README.md",
        "LICENSE", 
        ".env.example",
        "src/common/interfaces.py",
        "src/common/providers.py",
        "examples/public_basic_workflow.py",
        "examples/public_plugin_example.py",
        "config/public-template.yml",
        "docker-compose.yml"
    ]
    
    print("\n📁 Checking required files:")
    for filepath in required_files:
        total_checks += 1
        if check_file_exists(filepath):
            checks_passed += 1
    
    # Check Python syntax
    python_files = [
        "src/common/interfaces.py",
        "src/common/providers.py"
    ]
    
    print("\n🐍 Checking Python syntax:")
    for filepath in python_files:
        if os.path.exists(filepath):
            total_checks += 1
            if check_syntax(filepath):
                checks_passed += 1
    
    # Check for secrets
    print("\n🔒 Security check:")
    total_checks += 1
    if check_no_secrets():
        checks_passed += 1
    
    # Check for proprietary references
    print("\n🏢 Checking for proprietary references:")
    total_checks += 1
    
    import subprocess
    result = subprocess.run([
        'grep', '-r', '-i', 
        'mcp-codex-internal',
        '--include=*.py', '--include=*.md', '.'
    ], capture_output=True, text=True)
    
    # Filter out expected references
    filtered_lines = []
    if result.stdout:
        for line in result.stdout.split('\n'):
            if line and 'github.com/ethical-ai-syndicate/mcp-code' not in line:
                filtered_lines.append(line)
    
    # Filter out self-references from validation script
    actual_issues = [line for line in filtered_lines if 'validate_public_repo.py' not in line]
    
    if actual_issues:
        print("❌ Found proprietary references:")
        for line in actual_issues[:5]:  # Show first 5
            print(f"  {line}")
    else:
        print("✅ No problematic proprietary references")
        checks_passed += 1
    
    # Summary
    print(f"\n📊 Validation Summary:")
    print(f"Checks passed: {checks_passed}/{total_checks}")
    
    if checks_passed == total_checks:
        print("🎉 Repository validation passed!")
        return True
    else:
        print("❌ Repository validation failed!")
        return False


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)