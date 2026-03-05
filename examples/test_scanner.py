#!/usr/bin/env python3
"""
Quick test script for Android Feature Generator
Tests the AbstractMethodScanner functionality
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from android_feature_generator import AbstractMethodScanner


def test_java_scanner():
    """Test Java abstract method detection"""
    print("="*60)
    print("Testing Java Abstract Method Scanner")
    print("="*60)
    
    scanner = AbstractMethodScanner()
    
    # Test with BaseFragment.java
    java_file = os.path.join(os.path.dirname(__file__), "BaseFragment.java")
    
    if not os.path.exists(java_file):
        print(f"❌ File not found: {java_file}")
        return False
    
    methods = scanner.scan_java_file(java_file)
    
    print(f"\n✓ Found {len(methods)} abstract methods:\n")
    
    for i, method in enumerate(methods, 1):
        print(f"{i}. {method['return_type']} {method['method_name']}({method['parameters']})")
    
    # Verify expected methods
    expected_methods = ['getTitle', 'requiresAuth', 'getScreenName']
    found_methods = [m['method_name'] for m in methods]
    
    print("\nValidation:")
    for expected in expected_methods:
        if expected in found_methods:
            print(f"  ✓ {expected} - Found")
        else:
            print(f"  ❌ {expected} - NOT Found")
            return False
    
    return True


def test_kotlin_scanner():
    """Test Kotlin abstract method detection"""
    print("\n" + "="*60)
    print("Testing Kotlin Abstract Method Scanner")
    print("="*60)
    
    scanner = AbstractMethodScanner()
    
    # Test with BaseFragment.kt
    kotlin_file = os.path.join(os.path.dirname(__file__), "BaseFragment.kt")
    
    if not os.path.exists(kotlin_file):
        print(f"❌ File not found: {kotlin_file}")
        return False
    
    methods = scanner.scan_kotlin_file(kotlin_file)
    
    print(f"\n✓ Found {len(methods)} abstract methods:\n")
    
    for i, method in enumerate(methods, 1):
        print(f"{i}. fun {method['method_name']}({method['parameters']}): {method['return_type']}")
    
    # Verify expected methods
    expected_methods = ['getTitle', 'requiresAuth', 'getScreenName']
    found_methods = [m['method_name'] for m in methods]
    
    print("\nValidation:")
    for expected in expected_methods:
        if expected in found_methods:
            print(f"  ✓ {expected} - Found")
        else:
            print(f"  ❌ {expected} - NOT Found")
            return False
    
    return True


def main():
    """Run all tests"""
    print("\n" + "🧪 Android Feature Generator - Test Suite\n")
    
    results = {
        "Java Scanner": test_java_scanner(),
        "Kotlin Scanner": test_kotlin_scanner()
    }
    
    print("\n" + "="*60)
    print("Test Results Summary")
    print("="*60 + "\n")
    
    all_passed = True
    for test_name, result in results.items():
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{test_name}: {status}")
        if not result:
            all_passed = False
    
    print("\n" + "="*60)
    if all_passed:
        print("🎉 All tests passed!")
    else:
        print("❌ Some tests failed.")
    print("="*60 + "\n")
    
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
