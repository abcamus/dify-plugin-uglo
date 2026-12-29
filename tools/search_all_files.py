from collections.abc import Generator
from typing import Any
from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage
from uglo_client import client_for


class SearchAllFilesTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        query = str(tool_parameters.get("query") or "").strip()
        if not query:
            yield self.create_text_message("query is required")
            return
        limit = int(tool_parameters.get("limit") or 20)
        result = client_for(self).get("/api/namespace/search", {"query": query, "limit": max(1, min(limit, 50))})
        files = result.get("results") or []
        if files:
            lines = []
            for f in files[:20]:
                lines.append(f"- {f.get('uri')} · {f.get('name')} · {f.get('size')} bytes")
            text = f"Found {len(files)} result(s) for {query!r}:\n" + "\n".join(lines)
        else:
            text = f"No files found for {query!r}."
        yield self.create_json_message({"results": files, "total": result.get("total"), "traceId": result.get("traceId")})
        yield self.create_text_message(text)
