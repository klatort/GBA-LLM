# mGBA HTTP API Testing Repository

This repository contains automated tests for the mGBA HTTP API interface, allowing you to test ROM loading, button inputs, and emulator control programmatically.

## Prerequisites

1. **mGBA Emulator** - Download from [mgba.io](https://mgba.io/downloads.html)
2. **mGBA-http Server** - The HTTP API server executable
3. **mGBASocketServer.lua** - Lua script for mGBA scripting interface
4. **Python 3.7+** - For running the test scripts

## Setup

1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Start mGBA emulator and load the Lua script (`mGBASocketServer.lua`)

3. Start the mGBA-http server:
   ```bash
   .\mGBA-http-0.7.0-win-x86.exe
   ```

4. Verify the server is running at http://localhost:5000

## Usage

### Basic API Client
```python
from mgba_client import MGBAClient

client = MGBAClient("http://localhost:5000")
client.load_rom("path/to/rom.gba")
client.press_button("A")
client.get_status()
```

### Running Tests
```bash
# Run all tests
python -m pytest tests/ -v

# Run specific test
python -m pytest tests/test_api.py::test_load_rom -v

# Generate HTML report
python -m pytest tests/ --html=report.html --self-contained-html
```

### Manual Testing
```bash
# Interactive testing
python manual_test.py

# Quick API status check
python quick_test.py
```

## API Endpoints

- `GET /` - API status
- `POST /Console/LoadRom` - Load ROM file
- `POST /Input/PressButton` - Press emulator button
- `POST /Input/ReleaseButton` - Release emulator button
- `GET /Console/Log` - Get console log

## File Structure

```
mgba-api-tests/
├── mgba_client.py      # Main API client class
├── tests/              # Automated test suite
├── manual_test.py      # Interactive testing script
├── quick_test.py       # Quick API validation
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Troubleshooting

1. **Connection refused**: Ensure mGBA-http server is running
2. **400/500 errors**: Check that mGBA emulator is connected via Lua script
3. **ROM loading fails**: Verify ROM file path and format
