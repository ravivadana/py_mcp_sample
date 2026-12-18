> setup uv
    > powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
> uv env setup
    >$env:Path = "C:\Users\ravik\.local\bin;$env:Path"
> create and activate venv
    >uv venv
    > .\.venv\Scripts\activate
>initialize project
    >uv init mcpsample
>cd mcpsample
>create folder and file
    > server > wheather.py
> add mcp library
    >uv pip install "mcp[cli]" httpx

>run
    > uv run mcp dev .\server\wheather.py

> Browse MCP Inspector