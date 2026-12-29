from collections.abc import Generator
from typing import Any
from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage
from uglo_client import client_for


class ListFilesTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        drive_type = str(tool_parameters.get("type") or "").strip().lower()
        if not drive_type:
            yield self.create_text_message("type is required")
            return
        path = str(tool_parameters.get("path") or "/")
        limit = int(tool_parameters.get("limit") or 50)
        drive_id = str(tool_parameters.get("drive_id") or "").strip()
        result = client_for(self).get(
            f"/api/fs/{drive_type}/list",
            {"path": path, "limit": max(1, min(limit, 200)), "driveId": drive_id or None},
        )
        files = result.get("files") or []
        lines = [f"- {'[dir] ' if f.get('isFolder') else ''}{f.get('path')} ({f.get('size')} bytes)" for f in files]
        text = f"{len(files)} item(s) in {drive_type}:{path}:\n" + "\n".join(lines) if files else f"No items found in {drive_type}:{path}."
        yield self.create_json_message({"files": files, "pagination": result.get("pagination")})
        yield self.create_text_message(text)
