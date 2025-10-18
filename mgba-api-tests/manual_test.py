"""
Interactive manual testing script for mGBA HTTP API

Run this script to manually test the API with user input.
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

def print_menu():
    """Print the main menu"""
    print(f"\n{Fore.CYAN}{'='*50}")
    print(f"🎮 mGBA HTTP API Manual Tester")
    print(f"{'='*50}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}1.{Style.RESET_ALL} Test API Connection")
    print(f"{Fore.YELLOW}2.{Style.RESET_ALL} Get API Status")
    print(f"{Fore.YELLOW}3.{Style.RESET_ALL} Load ROM")
    print(f"{Fore.YELLOW}4.{Style.RESET_ALL} Press Button")
    print(f"{Fore.YELLOW}5.{Style.RESET_ALL} Tap Button (Press + Release)")
    print(f"{Fore.YELLOW}6.{Style.RESET_ALL} Get Console Log")
    print(f"{Fore.YELLOW}7.{Style.RESET_ALL} Button Sequence Test")
    print(f"{Fore.YELLOW}8.{Style.RESET_ALL} All Buttons Test")
    print(f"{Fore.YELLOW}9.{Style.RESET_ALL} Quick Game Demo")
    print(f"{Fore.YELLOW}0.{Style.RESET_ALL} Exit")
    print(f"{Fore.CYAN}{'='*50}{Style.RESET_ALL}")

def test_connection(client):
    """Test API connection"""
    print(f"\n{Fore.CYAN}🔌 Testing connection...{Style.RESET_ALL}")
    if client.test_connection():
        print(f"{Fore.GREEN}✅ Connection successful!{Style.RESET_ALL}")
    else:
        print(f"{Fore.RED}❌ Connection failed!{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}💡 Make sure:{Style.RESET_ALL}")
        print("   - mGBA-http server is running")
        print("   - mGBA emulator is open")
        print("   - mGBASocketServer.lua is loaded in mGBA")

def get_status(client):
    """Get API status"""
    print(f"\n{Fore.CYAN}📊 Getting API status...{Style.RESET_ALL}")
    status = client.get_status()
    print(f"{Fore.GREEN}Status:{Style.RESET_ALL} {status}")

def load_rom(client):
    """Load ROM file"""
    print(f"\n{Fore.CYAN}📁 Load ROM{Style.RESET_ALL}")
    rom_path = input("Enter ROM file path: ").strip()
    if rom_path:
        client.load_rom(rom_path)
    else:
        print(f"{Fore.RED}❌ No ROM path provided{Style.RESET_ALL}")

def press_button(client):
    """Press a button"""
    print(f"\n{Fore.CYAN}🎮 Press Button{Style.RESET_ALL}")
    print("Available buttons: A, B, START, SELECT, UP, DOWN, LEFT, RIGHT, L, R")
    button = input("Enter button name: ").strip().upper()
    if button:
        client.press_button(button)
    else:
        print(f"{Fore.RED}❌ No button specified{Style.RESET_ALL}")

def tap_button(client):
    """Tap a button (press and release)"""
    print(f"\n{Fore.CYAN}🎮 Tap Button{Style.RESET_ALL}")
    print("Available buttons: A, B, START, SELECT, UP, DOWN, LEFT, RIGHT, L, R")
    button = input("Enter button name: ").strip().upper()
    if button:
        duration = input("Enter duration in seconds (default 0.1): ").strip()
        try:
            duration = float(duration) if duration else 0.1
        except ValueError:
            duration = 0.1
        client.tap_button(button, duration)
    else:
        print(f"{Fore.RED}❌ No button specified{Style.RESET_ALL}")

def get_console_log(client):
    """Get console log"""
    print(f"\n{Fore.CYAN}📋 Getting console log...{Style.RESET_ALL}")
    log = client.get_console_log()
    print(f"{Fore.GREEN}Console Log:{Style.RESET_ALL} {log}")

def button_sequence_test(client):
    """Test a sequence of button presses"""
    print(f"\n{Fore.CYAN}🎮 Button Sequence Test{Style.RESET_ALL}")
    print("Testing common button sequence...")
    
    sequence = [
        ("START", 0.5),    # Start button
        ("A", 0.2),        # A button
        ("RIGHT", 0.1),    # Move right
        ("A", 0.2),        # A button
        ("B", 0.2),        # B button
        ("SELECT", 0.3),   # Select
    ]
    
    for button, delay in sequence:
        print(f"Pressing {button}...")
        client.tap_button(button, 0.1)
        time.sleep(delay)
    
    print(f"{Fore.GREEN}✅ Sequence complete!{Style.RESET_ALL}")

def all_buttons_test(client):
    """Test all buttons"""
    print(f"\n{Fore.CYAN}🎮 Testing All Buttons{Style.RESET_ALL}")
    
    buttons = ["A", "B", "START", "SELECT", "UP", "DOWN", "LEFT", "RIGHT", "L", "R"]
    
    for button in buttons:
        print(f"Testing {button}...")
        client.tap_button(button, 0.1)
        time.sleep(0.2)
    
    print(f"{Fore.GREEN}✅ All buttons tested!{Style.RESET_ALL}")

def quick_game_demo(client):
    """Quick game demo sequence"""
    print(f"\n{Fore.CYAN}🎮 Quick Game Demo{Style.RESET_ALL}")
    print("Running a quick demo sequence...")
    
    # Typical game startup sequence
    demo_sequence = [
        ("START", "Press START to begin"),
        ("A", "Confirm/Select"),
        ("A", "Continue"),
        ("DOWN", "Navigate down"),
        ("A", "Select option"),
        ("RIGHT", "Move right"),
        ("UP", "Move up"),
        ("A", "Action button"),
        ("B", "Back/Cancel"),
    ]
    
    for button, description in demo_sequence:
        print(f"  {description} ({button})")
        client.tap_button(button, 0.15)
        time.sleep(0.5)
    
    print(f"{Fore.GREEN}✅ Demo complete!{Style.RESET_ALL}")

def main():
    """Main interactive loop"""
    print(f"{Fore.MAGENTA}🚀 Starting mGBA HTTP API Manual Tester{Style.RESET_ALL}")
    
    # Initialize client
    client = MGBAClient()
    
    # Test initial connection
    print(f"\n{Fore.CYAN}🔌 Testing initial connection...{Style.RESET_ALL}")
    if not client.test_connection():
        print(f"{Fore.RED}❌ Cannot connect to mGBA API{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}💡 Please ensure:{Style.RESET_ALL}")
        print("   1. mGBA-http server is running on localhost:5000")
        print("   2. mGBA emulator is open")
        print("   3. mGBASocketServer.lua script is loaded in mGBA")
        print("\nYou can still continue to test, but commands may fail.")
    
    while True:
        try:
            print_menu()
            choice = input(f"\n{Fore.YELLOW}Enter your choice (0-9):{Style.RESET_ALL} ").strip()
            
            if choice == "0":
                print(f"\n{Fore.GREEN}👋 Goodbye!{Style.RESET_ALL}")
                break
            elif choice == "1":
                test_connection(client)
            elif choice == "2":
                get_status(client)
            elif choice == "3":
                load_rom(client)
            elif choice == "4":
                press_button(client)
            elif choice == "5":
                tap_button(client)
            elif choice == "6":
                get_console_log(client)
            elif choice == "7":
                button_sequence_test(client)
            elif choice == "8":
                all_buttons_test(client)
            elif choice == "9":
                quick_game_demo(client)
            else:
                print(f"{Fore.RED}❌ Invalid choice. Please select 0-9.{Style.RESET_ALL}")
            
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
            
        except KeyboardInterrupt:
            print(f"\n\n{Fore.YELLOW}👋 Interrupted by user. Goodbye!{Style.RESET_ALL}")
            break
        except Exception as e:
            print(f"\n{Fore.RED}❌ Error: {e}{Style.RESET_ALL}")
            input(f"{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")

if __name__ == "__main__":
    main()
