from collections.abc import Generator
from typing import Any
from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage
from uglo_client import client_for


class ReadFileTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        uri = str(tool_parameters.get("uri") or "").strip()
        if not uri:
            yield self.create_text_message("uri is required")
            return
        max_length = int(tool_parameters.get("max_length") or 50000)
        result = client_for(self).get("/api/namespace/read", {"uri": uri, "maxLength": max(1, min(max_length, 1000000))})
        content = str(result.get("content") or "")
        yield self.create_json_message({"content": content, "traceId": result.get("traceId")})
        yield self.create_text_message(content[:50000] if content else "File is empty or has no text content.")
