"""
Setup and troubleshooting guide for mGBA HTTP API

This script helps you set up and troubleshoot the mGBA HTTP API connection.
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

def print_header(title):
    """Print a formatted header"""
    print(f"\n{Fore.CYAN}{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}{Style.RESET_ALL}")

def print_step(step_num, description):
    """Print a numbered step"""
    print(f"\n{Fore.YELLOW}{step_num}.{Style.RESET_ALL} {description}")

def check_server_status():
    """Check if mGBA-http server is running"""
    print_header("🔍 Checking mGBA-http Server Status")
    
    client = MGBAClient()
    
    try:
        status = client.get_status()
        if "error" not in status:
            print(f"{Fore.GREEN}✅ mGBA-http server is running and accessible{Style.RESET_ALL}")
            return True
        else:
            print(f"{Fore.RED}❌ Server returned error: {status}{Style.RESET_ALL}")
            return False
    except Exception as e:
        print(f"{Fore.RED}❌ Cannot connect to mGBA-http server: {e}{Style.RESET_ALL}")
        return False

def test_basic_endpoints():
    """Test basic API endpoints"""
    print_header("🧪 Testing Basic API Endpoints")
    
    client = MGBAClient()
    
    tests = [
        ("Game Title", lambda: client.get_game_title()),
        ("Game Code", lambda: client.get_game_code()),
        ("Current Frame", lambda: client.get_current_frame()),
    ]
    
    for test_name, test_func in tests:
        print(f"\n{Fore.CYAN}Testing {test_name}...{Style.RESET_ALL}")
        try:
            result = test_func()
            print(f"Result: {result}")
        except Exception as e:
            print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")

def test_button_input():
    """Test button input functionality"""
    print_header("🎮 Testing Button Input")
    
    client = MGBAClient()
    
    print(f"{Fore.CYAN}Testing button tap functionality...{Style.RESET_ALL}")
    
    buttons = ["A", "B", "START", "SELECT"]
    for button in buttons:
        print(f"\nTesting {button} button...")
        try:
            result = client.press_button(button)
            if result:
                print(f"{Fore.GREEN}✅ {button} button test passed{Style.RESET_ALL}")
            else:
                print(f"{Fore.RED}❌ {button} button test failed{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}❌ {button} button error: {e}{Style.RESET_ALL}")
        time.sleep(0.2)

def print_setup_instructions():
    """Print complete setup instructions"""
    print_header("📋 Complete Setup Instructions")
    
    print_step(1, "Start mGBA Emulator")
    print("   • Download mGBA from https://mgba.io/downloads.html")
    print("   • Open mGBA emulator")
    
    print_step(2, "Load Lua Script in mGBA")
    print("   • In mGBA, go to Tools → Scripting")
    print("   • Load the mGBASocketServer.lua script")
    print("   • The script should show 'Socket server started'")
    
    print_step(3, "Load a ROM in mGBA")
    print("   • File → Load ROM...")
    print("   • Load any GBA ROM file")
    print("   • The game should start running")
    
    print_step(4, "Start mGBA-http Server")
    print("   • Run: .\\mGBA-http-0.7.0-win-x86.exe")
    print("   • Server should start on http://localhost:5000")
    print("   • Check Swagger UI at http://localhost:5000")
    
    print_step(5, "Test the API")
    print("   • Run: python quick_test.py")
    print("   • Or run: python manual_test.py for interactive testing")
    print("   • Or run: python -m pytest tests/ -v for full test suite")

def print_troubleshooting():
    """Print troubleshooting guide"""
    print_header("🔧 Troubleshooting Guide")
    
    print(f"{Fore.YELLOW}If you get connection errors:{Style.RESET_ALL}")
    print("   • Make sure mGBA-http server is running")
    print("   • Check if port 5000 is available")
    print("   • Try restarting the mGBA-http server")
    
    print(f"\n{Fore.YELLOW}If you get 400/500 errors:{Style.RESET_ALL}")
    print("   • Make sure mGBA emulator is running")
    print("   • Load the mGBASocketServer.lua script in mGBA")
    print("   • Load a ROM in mGBA emulator")
    print("   • Check that the Lua script connects (shows 'Socket server started')")
    
    print(f"\n{Fore.YELLOW}If button inputs don't work:{Style.RESET_ALL}")
    print("   • Make sure a ROM is loaded and running")
    print("   • The emulator should be in focus (not paused)")
    print("   • Try using the manual_test.py script for step-by-step testing")
    
    print(f"\n{Fore.YELLOW}Common issues:{Style.RESET_ALL}")
    print("   • Windows firewall blocking the connection")
    print("   • Antivirus software blocking the executable")
    print("   • Port 5000 already in use by another application")

def main():
    """Main setup and test function"""
    print(f"{Fore.MAGENTA}🚀 mGBA HTTP API Setup & Test Tool{Style.RESET_ALL}")
    
    # Step 1: Check server
    server_ok = check_server_status()
    
    if server_ok:
        # Step 2: Test basic endpoints
        test_basic_endpoints()
        
        # Step 3: Test button input
        test_button_input()
        
        print_header("✅ Testing Complete")
        print(f"{Fore.GREEN}The mGBA HTTP API repository is ready to use!{Style.RESET_ALL}")
        print(f"\n{Fore.CYAN}Next steps:{Style.RESET_ALL}")
        print("• Run 'python manual_test.py' for interactive testing")
        print("• Run 'python -m pytest tests/ -v' for automated tests")
        print("• Check the README.md for more information")
        
    else:
        print_setup_instructions()
        print_troubleshooting()
    
    print(f"\n{Fore.CYAN}📚 Repository Structure:{Style.RESET_ALL}")
    print("• mgba_client.py      - Main API client class")
    print("• quick_test.py       - Quick API validation")
    print("• manual_test.py      - Interactive testing tool")
    print("• tests/              - Automated test suite")
    print("• setup_test.py       - This setup script")
    print("• README.md           - Complete documentation")

if __name__ == "__main__":
    main()
