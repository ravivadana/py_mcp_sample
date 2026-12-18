# MCP — Model Context Protocol (Visual Guide & Sample Server)

An interactive, single-file HTML/SVG/JS educational guide paired with a hands-on **FastMCP** weather alerts server (`samplemcp`) built on top of the National Weather Service API (`api.weather.gov`).

## Repository Overview

This repository brings together two complementary pieces:

1. **Interactive Architecture & Data Flow Guide (`mcp_data_flow_10.html`)**: A self-contained web visualizer explaining MCP from first principles through live animations, step-locked execution flows, and an interactive Inspector simulator.
2. **Sample Weather MCP Server (`samplemcp/`)**: A Python MCP server using `FastMCP` and `httpx` over `stdio` that exposes the `get_weather_forecast(state)` tool for two-letter US state codes (e.g., `CA`, `TX`, `NY`).

## Sections Included in the HTML Guide

1. **What is MCP?** — USB-C analogy, before/after comparison, and animated connector diagram.
2. **Why Does MCP Matter?** — Fragmented integration challenges and an animated $N \times M$ custom glue-code diagram.
3. **With MCP: Live Bidirectional Data Flow** — Interactive hub-and-spoke diagram with click-to-isolate node selection, Play/Pause, speed controls (`0.5×`, `1×`, `2×`), and Dark/Light mode.
4. **Detailed Architecture** — Client, MCP Protocol, MCP Servers, exposed Tools, external services (`A`, `B`, `C`), and the Service Provider boundary.
5. **Detailed Execution Architecture: Resources, Tools & Prompts Flow** — Sequential hop-by-hop animation runner with step-lock buttons and primitive breakdowns (**Tools**, **Resources**, **Prompts**).
6. **Sample MCP Server: Weather Alerts by US State Code** — Setup phases, copyable commands/code, and an interactive JSON-RPC `tools/call` simulator.

## Suggested Folder Structure

```text
repo-root/
├── README.md
├── mcp_data_flow_10.html
└── samplemcp/
    ├── .venv/
    ├── server/
    │   ├── __pycache__/
    │   └── wheather.py
    ├── src/
    ├── .gitignore
    ├── .python-version
    ├── pyproject.toml
    ├── README.md
    └── uv.lock
```

## Quick Start

### 1. View the Interactive HTML Guide

Open `mcp_data_flow_10.html` directly in any modern browser, or serve it locally:

```bash
python -m http.server 8080
```

Then visit `http://localhost:8080/mcp_data_flow_10.html`.

### 2. Set Up & Run the Sample Weather MCP Server (Windows PowerShell)

```powershell
# 1. Install uv
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# 2. Ensure uv is on PATH (adjust username if needed)
$env:Path = "C:\Users\ravik\.local\bin;$env:Path"

# 3. Create and activate virtual environment
uv venv
.\.venv\Scripts\activate

# 4. Initialize project and server directory
uv init mcpsample
cd mcpsample
mkdir server

# 5. Install MCP CLI and HTTP client dependencies
uv pip install "mcp[cli]" httpx

# 6. Run with MCP Inspector
uv run mcp dev .\server\wheather.py
```

## Sample Server Tool Reference

- **Server name:** `weather`
- **Transport:** `stdio`
- **Tool:** `get_weather_forecast(state: str)`
- **Input:** Two-letter US state code (e.g., `CA`, `TX`, `NY`)
- **Upstream endpoint:** `https://api.weather.gov/alerts/active/area/{STATE_CODE}`

Example JSON-RPC call:

```json
{
  "jsonrpc": "2.0",
  "method": "tools/call",
  "params": {
    "name": "get_weather_forecast",
    "arguments": {
      "state": "CA"
    }
  }
}
```

## Notes & Troubleshooting

- **File naming:** The sample server file in the original notes is named `server/wheather.py`. If you rename it to `weather.py`, update your `uv run mcp dev` command accordingly.
- **Network access:** Live calls to `api.weather.gov` require outbound internet access and a valid `User-Agent` header.
- **MCP Inspector auth token:** When `uv run mcp dev` starts, copy the printed URL (including `MCP_INSPECTOR_API_TOKEN`) to open the web inspector.