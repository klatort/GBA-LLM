"""
Quick test script for mGBA HTTP API

This script performs a rapid validation of the API endpoints.
Run this to quickly check if everything is working.
"""

import sys
import os
import time
from colorama import init, Fore, Style

# Add parent directory to path to import mgba_client
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mgba_client import MGBAClient

# Initialize colorama
init()

def main():
    """Run quick API validation tests"""
    print(f"{Fore.MAGENTA}🚀 mGBA API Quick Test{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*40}{Style.RESET_ALL}")
    
    # Initialize client
    client = MGBAClient()
    
    tests = [
        ("Connection Test", lambda: client.test_connection()),
        ("API Status", lambda: client.get_status()),
        ("Button A Press", lambda: client.press_button("A")),
        ("Button B Press", lambda: client.press_button("B")),
        ("START Button", lambda: client.press_button("START")),
        ("Button Release", lambda: client.release_button("A")),
        ("Button Tap", lambda: client.tap_button("SELECT", 0.1)),
        ("Console Log", lambda: client.get_console_log()),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n{Fore.CYAN}🧪 {test_name}...{Style.RESET_ALL}", end=" ")
        
        try:
            result = test_func()
            if result is True or (isinstance(result, dict) and "error" not in result):
                print(f"{Fore.GREEN}✅ PASS{Style.RESET_ALL}")
                results.append((test_name, True, None))
            else:
                print(f"{Fore.RED}❌ FAIL{Style.RESET_ALL}")
                results.append((test_name, False, str(result)))
        except Exception as e:
            print(f"{Fore.RED}❌ ERROR{Style.RESET_ALL}")
            results.append((test_name, False, str(e)))
        
        time.sleep(0.2)  # Small delay between tests
    
    # Print summary
    print(f"\n{Fore.CYAN}{'='*40}")
    print(f"📊 Test Summary")
    print(f"{'='*40}{Style.RESET_ALL}")
    
    passed = sum(1 for _, success, _ in results if success)
    total = len(results)
    
    for test_name, success, error in results:
        status = f"{Fore.GREEN}✅ PASS" if success else f"{Fore.RED}❌ FAIL"
        print(f"{status:<20}{Style.RESET_ALL} {test_name}")
        if error and not success:
            print(f"   {Fore.YELLOW}└─ {error[:60]}...{Style.RESET_ALL}")
    
    print(f"\n{Fore.CYAN}Results: {passed}/{total} tests passed{Style.RESET_ALL}")
    
    if passed == total:
        print(f"{Fore.GREEN}🎉 All tests passed! mGBA API is working correctly.{Style.RESET_ALL}")
    elif passed > 0:
        print(f"{Fore.YELLOW}⚠️  Some tests failed. Check mGBA connection and ROM loading.{Style.RESET_ALL}")
    else:
        print(f"{Fore.RED}❌ All tests failed. Please check:{Style.RESET_ALL}")
        print("   • mGBA-http server is running on localhost:5000")
        print("   • mGBA emulator is open")
        print("   • mGBASocketServer.lua script is loaded in mGBA")
        print("   • A ROM is loaded in the emulator")
    
    print(f"\n{Fore.CYAN}💡 For interactive testing, run: python manual_test.py{Style.RESET_ALL}")
    print(f"{Fore.CYAN}💡 For full test suite, run: python -m pytest tests/ -v{Style.RESET_ALL}")

if __name__ == "__main__":
    main()
