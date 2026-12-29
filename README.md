# Uglo Dify Plugin

Dify tool plugin for [Uglo](https://uglohub.com) — one gateway for 20 cloud storage services.

## Tools

- **List Connected Drives** — list connected cloud drives
- **Search All Drives** — cross-drive file search
- **List Files** — list files in a cloud drive folder
- **Read File** — read text content from a cloud drive file

## Credentials

Create an API key (`sk-...`) or scoped agent token (`ag-...`) in the Uglo Dashboard at https://uglohub.com/dashboard. Connect cloud drives there before using the tools.

## Usage

1. Install the plugin in Dify and open its provider settings.
2. Enter a Uglo API key (`sk-...`) or scoped agent token (`ag-...`) created at https://uglohub.com/dashboard.
3. Connect one or more cloud drives in the Uglo Dashboard.
4. Add any Uglo tool to a workflow or agent:
   - **List Connected Drives** to see drive IDs and types
   - **Search All Drives** for a keyword across connected drives
   - **List Files** for a folder in a specific drive type
   - **Read File** with a `uglo://<driveId>/<path>` URI

Example workflow: `Search All Drives` (query `budget.xlsx`) → `Read File` (using the returned URI).

## Local development

```bash
pip install -r requirements.txt
dify plugin daemon
```

## Links

- Website: https://uglohub.com
- Docs: https://uglohub.com/docs/quickstart
- OpenAPI spec: https://uglohub.com/openapi.json
- Source: https://github.com/abcamus/dify-plugin-uglo

## License

MIT
