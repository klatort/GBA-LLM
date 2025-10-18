"""
mGBA HTTP API Client

A Python client for interacting with the mGBA HTTP API interface.
Provides methods for ROM loading, button inputs, and emulator control.
"""

import requests
import json
import time
from typing import Optional, Dict, Any
from colorama import init, Fore, Style

# Initialize colorama for Windows
init()

class MGBAClient:
    """Client for mGBA HTTP API"""
    
    def __init__(self, base_url: str = "http://localhost:5000"):
        """
        Initialize the mGBA API client
        
        Args:
            base_url: Base URL of the mGBA HTTP server
        """
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        })
    
    def _make_request(self, method: str, endpoint: str, data: Optional[Dict] = None) -> requests.Response:
        """
        Make HTTP request to mGBA API
        
        Args:
            method: HTTP method (GET, POST, etc.)
            endpoint: API endpoint
            data: Request data for POST requests
            
        Returns:
            Response object
        """
        url = f"{self.base_url}{endpoint}"
        
        try:
            if method.upper() == 'GET':
                response = self.session.get(url, timeout=10)
            elif method.upper() == 'POST':
                # Send empty body for button endpoints that use query parameters
                if data is not None and len(data) == 0:
                    response = self.session.post(url, timeout=10)
                else:
                    response = self.session.post(url, json=data, timeout=10)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")
                
            return response
            
        except requests.exceptions.ConnectionError:
            print(f"{Fore.RED}❌ Connection failed: Is mGBA-http server running?{Style.RESET_ALL}")
            raise
        except requests.exceptions.Timeout:
            print(f"{Fore.RED}❌ Request timeout{Style.RESET_ALL}")
            raise
    
    def get_status(self) -> Dict[str, Any]:
        """
        Get API status
        
        Returns:
            Status information
        """
        print(f"{Fore.CYAN}ℹ️  Checking API status...{Style.RESET_ALL}")
        
        # Use platform endpoint for status check since root returns HTML
        response = self._make_request('GET', '/core/platform')
        
        if response.status_code == 200:
            print(f"{Fore.GREEN}✅ API is responding{Style.RESET_ALL}")
            try:
                platform = response.text.strip()
                return {"status": "ok", "platform": platform, "connected": True}
            except Exception:
                return {"status": "ok", "platform": response.text, "connected": True}
        else:
            print(f"{Fore.RED}❌ API status check failed: {response.status_code}{Style.RESET_ALL}")
            return {"error": f"HTTP {response.status_code}", "text": response.text}
    
    def load_rom(self, rom_path: str) -> bool:
        """
        Load ROM file into emulator
        
        Args:
            rom_path: Path to ROM file
            
        Returns:
            True if successful, False otherwise
        """
        print(f"{Fore.CYAN}📁 Loading ROM: {rom_path}{Style.RESET_ALL}")
        
        data = {"filePath": rom_path}
        response = self._make_request('POST', '/core/loadfile', data)
        
        if response.status_code == 200:
            print(f"{Fore.GREEN}✅ ROM loaded successfully{Style.RESET_ALL}")
            return True
        else:
            print(f"{Fore.RED}❌ ROM loading failed: {response.status_code} - {response.text}{Style.RESET_ALL}")
            return False
    
    def press_button(self, button: str) -> bool:
        """
        Press emulator button
        
        Args:
            button: Button name (A, B, START, SELECT, UP, DOWN, LEFT, RIGHT, L, R)
            
        Returns:
            True if successful, False otherwise
        """
        print(f"{Fore.CYAN}🎮 Pressing button: {button}{Style.RESET_ALL}")
        
        # Map button names to the format expected by the Lua script
        button_map = {
            'START': 'Start',
            'SELECT': 'Select',
            'A': 'A',
            'B': 'B',
            'UP': 'Up',
            'DOWN': 'Down', 
            'LEFT': 'Left',
            'RIGHT': 'Right',
            'L': 'L',
            'R': 'R'
        }
        
        mapped_button = button_map.get(button.upper(), button)
        endpoint = f'/mgba-http/button/tap?key={mapped_button}'
        response = self._make_request('POST', endpoint, data={})
        
        if response.status_code == 200:
            print(f"{Fore.GREEN}✅ Button press sent{Style.RESET_ALL}")
            return True
        else:
            print(f"{Fore.RED}❌ Button press failed: {response.status_code} - {response.text}{Style.RESET_ALL}")
            return False
    
    def release_button(self, button: str) -> bool:
        """
        Release emulator button (using hold with 0 frames)
        
        Args:
            button: Button name (A, B, START, SELECT, UP, DOWN, LEFT, RIGHT, L, R)
            
        Returns:
            True if successful, False otherwise
        """
        print(f"{Fore.CYAN}🎮 Releasing button: {button}{Style.RESET_ALL}")
        
        # Map button names to the format expected by the Lua script
        button_map = {
            'START': 'Start',
            'SELECT': 'Select',
            'A': 'A',
            'B': 'B',
            'UP': 'Up',
            'DOWN': 'Down', 
            'LEFT': 'Left',
            'RIGHT': 'Right',
            'L': 'L',
            'R': 'R'
        }
        
        mapped_button = button_map.get(button.upper(), button)
        endpoint = f'/mgba-http/button/hold?key={mapped_button}&frames=0'
        response = self._make_request('POST', endpoint, data={})
        
        if response.status_code == 200:
            print(f"{Fore.GREEN}✅ Button release sent{Style.RESET_ALL}")
            return True
        else:
            print(f"{Fore.RED}❌ Button release failed: {response.status_code} - {response.text}{Style.RESET_ALL}")
            return False
    
    def tap_button(self, button: str, duration: float = 0.1) -> bool:
        """
        Tap button (press and release with delay)
        
        Args:
            button: Button name
            duration: Time to hold button in seconds
            
        Returns:
            True if successful, False otherwise
        """
        # Use the tap endpoint directly for simplicity
        return self.press_button(button)
    
    def hold_button(self, button: str, frames: int = 30) -> bool:
        """
        Hold button for specified number of frames
        
        Args:
            button: Button name
            frames: Number of frames to hold
            
        Returns:
            True if successful, False otherwise
        """
        print(f"{Fore.CYAN}🎮 Holding button: {button} for {frames} frames{Style.RESET_ALL}")
        
        # Map button names to the format expected by the Lua script
        button_map = {
            'START': 'Start',
            'SELECT': 'Select',
            'A': 'A',
            'B': 'B',
            'UP': 'Up',
            'DOWN': 'Down', 
            'LEFT': 'Left',
            'RIGHT': 'Right',
            'L': 'L',
            'R': 'R'
        }
        
        mapped_button = button_map.get(button.upper(), button)
        endpoint = f'/mgba-http/button/hold?key={mapped_button}&frames={frames}'
        response = self._make_request('POST', endpoint, data={})
        
        if response.status_code == 200:
            print(f"{Fore.GREEN}✅ Button hold sent{Style.RESET_ALL}")
            return True
        else:
            print(f"{Fore.RED}❌ Button hold failed: {response.status_code} - {response.text}{Style.RESET_ALL}")
            return False
    
    def get_console_log(self) -> Dict[str, Any]:
        """
        Get console log from emulator
        
        Returns:
            Console log information
        """
        print(f"{Fore.CYAN}📋 Getting console log...{Style.RESET_ALL}")
        
        # Try using query parameter for console log message
        response = self._make_request('POST', '/console/log?message=API Test', data={})
        
        if response.status_code == 200:
            print(f"{Fore.GREEN}✅ Console log sent{Style.RESET_ALL}")
            try:
                return response.json()
            except json.JSONDecodeError:
                return {"log": "success", "response": response.text}
        else:
            print(f"{Fore.RED}❌ Console log failed: {response.status_code} - {response.text}{Style.RESET_ALL}")
            return {"error": f"HTTP {response.status_code}", "text": response.text}
    
    def get_game_title(self) -> str:
        """
        Get the title of the loaded game
        
        Returns:
            Game title or error message
        """
        print(f"{Fore.CYAN}📋 Getting game title...{Style.RESET_ALL}")
        
        response = self._make_request('GET', '/core/getgametitle')
        
        if response.status_code == 200:
            title = response.text.strip('"')  # Remove quotes if present
            print(f"{Fore.GREEN}✅ Game title: {title}{Style.RESET_ALL}")
            return title
        else:
            print(f"{Fore.RED}❌ Failed to get game title: {response.status_code}{Style.RESET_ALL}")
            return f"Error: {response.status_code}"
    
    def get_game_code(self) -> str:
        """
        Get the product code of the loaded game
        
        Returns:
            Game code or error message
        """
        print(f"{Fore.CYAN}📋 Getting game code...{Style.RESET_ALL}")
        
        response = self._make_request('GET', '/core/getgamecode')
        
        if response.status_code == 200:
            code = response.text.strip('"')  # Remove quotes if present
            print(f"{Fore.GREEN}✅ Game code: {code}{Style.RESET_ALL}")
            return code
        else:
            print(f"{Fore.RED}❌ Failed to get game code: {response.status_code}{Style.RESET_ALL}")
            return f"Error: {response.status_code}"
    
    def get_current_frame(self) -> int:
        """
        Get the current frame number
        
        Returns:
            Current frame number or -1 on error
        """
        print(f"{Fore.CYAN}📋 Getting current frame...{Style.RESET_ALL}")
        
        response = self._make_request('GET', '/core/currentFrame')
        
        if response.status_code == 200:
            try:
                frame = int(response.text)
                print(f"{Fore.GREEN}✅ Current frame: {frame}{Style.RESET_ALL}")
                return frame
            except ValueError:
                print(f"{Fore.RED}❌ Invalid frame response: {response.text}{Style.RESET_ALL}")
                return -1
        else:
            print(f"{Fore.RED}❌ Failed to get current frame: {response.status_code}{Style.RESET_ALL}")
            return -1

    def test_connection(self) -> bool:
        """
        Test connection to mGBA API
        
        Returns:
            True if connection successful, False otherwise
        """
        try:
            status = self.get_status()
            return "error" not in status
        except Exception as e:
            print(f"{Fore.RED}❌ Connection test failed: {e}{Style.RESET_ALL}")
            return False

if __name__ == "__main__":
    # Quick test when run directly
    client = MGBAClient()
    
    print(f"{Fore.YELLOW}🚀 Testing mGBA API connection...{Style.RESET_ALL}")
    
    if client.test_connection():
        print(f"{Fore.GREEN}✅ mGBA API is accessible{Style.RESET_ALL}")
    else:
        print(f"{Fore.RED}❌ mGBA API is not accessible{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}💡 Make sure mGBA-http server is running on localhost:5000{Style.RESET_ALL}")
