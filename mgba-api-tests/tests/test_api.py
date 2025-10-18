"""
Automated tests for mGBA HTTP API

Run with: python -m pytest tests/ -v
"""

import pytest
import time
from mgba_client import MGBAClient

@pytest.fixture
def client():
    """Create mGBA client for testing"""
    return MGBAClient("http://localhost:5000")

class TestMGBAAPI:
    """Test suite for mGBA HTTP API"""
    
    def test_api_connection(self, client):
        """Test basic API connection"""
        assert client.test_connection(), "Failed to connect to mGBA API"
    
    def test_get_status(self, client):
        """Test API status endpoint"""
        status = client.get_status()
        assert isinstance(status, dict), "Status should return a dictionary"
        assert "error" not in status, f"Status check failed: {status}"
    
    def test_button_press_a(self, client):
        """Test pressing A button"""
        result = client.press_button("A")
        assert result, "Failed to press A button"
    
    def test_button_press_b(self, client):
        """Test pressing B button"""
        result = client.press_button("B")
        assert result, "Failed to press B button"
    
    def test_button_press_start(self, client):
        """Test pressing START button"""
        result = client.press_button("START")
        assert result, "Failed to press START button"
    
    def test_button_press_select(self, client):
        """Test pressing SELECT button"""
        result = client.press_button("SELECT")
        assert result, "Failed to press SELECT button"
    
    def test_button_press_directions(self, client):
        """Test pressing directional buttons"""
        directions = ["UP", "DOWN", "LEFT", "RIGHT"]
        for direction in directions:
            result = client.press_button(direction)
            assert result, f"Failed to press {direction} button"
            time.sleep(0.1)  # Small delay between presses
    
    def test_button_release(self, client):
        """Test button release functionality"""
        # Press and then release
        assert client.press_button("A"), "Failed to press A button"
        time.sleep(0.1)
        assert client.release_button("A"), "Failed to release A button"
    
    def test_button_tap(self, client):
        """Test button tap functionality"""
        result = client.tap_button("A", duration=0.2)
        assert result, "Failed to tap A button"
    
    def test_console_log(self, client):
        """Test console log retrieval"""
        log = client.get_console_log()
        assert isinstance(log, dict), "Console log should return a dictionary"
    
    @pytest.mark.parametrize("button", ["A", "B", "START", "SELECT", "UP", "DOWN", "LEFT", "RIGHT", "L", "R"])
    def test_all_buttons(self, client, button):
        """Test all emulator buttons"""
        result = client.press_button(button)
        assert result, f"Failed to press {button} button"
        
        # Small delay
        time.sleep(0.05)
        
        # Test release too
        result = client.release_button(button)
        assert result, f"Failed to release {button} button"

class TestROMLoading:
    """Test ROM loading functionality"""
    
    def test_load_rom_invalid_path(self, client):
        """Test loading ROM with invalid path"""
        # This should fail gracefully
        result = client.load_rom("invalid/path/to/rom.gba")
        # We expect this to fail, but the API should handle it properly
        # The exact behavior depends on the API implementation
    
    def test_load_rom_empty_path(self, client):
        """Test loading ROM with empty path"""
        result = client.load_rom("")
        # Should handle empty path gracefully

class TestAPIRobustness:
    """Test API robustness and error handling"""
    
    def test_invalid_button_name(self, client):
        """Test pressing invalid button name"""
        result = client.press_button("INVALID_BUTTON")
        # Should handle invalid button gracefully
    
    def test_multiple_rapid_button_presses(self, client):
        """Test rapid button presses"""
        for i in range(10):
            client.press_button("A")
            time.sleep(0.01)  # Very rapid presses
    
    def test_concurrent_button_presses(self, client):
        """Test overlapping button presses"""
        client.press_button("A")
        client.press_button("B")
        time.sleep(0.1)
        client.release_button("A")
        client.release_button("B")

if __name__ == "__main__":
    # Run tests directly
    pytest.main([__file__, "-v"])
