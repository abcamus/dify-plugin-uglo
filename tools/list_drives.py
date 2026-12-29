from collections.abc import Generator
from typing import Any
from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage
from uglo_client import client_for


class ListDrivesTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        result = client_for(self).get("/api/drives")
        drives = result.get("drives") or []
        if drives:
            lines = [f"- {d.get('name')} ({d.get('cloudType')}) id={d.get('id')}" for d in drives]
            text = f"{len(drives)} connected drive(s):\n" + "\n".join(lines)
        else:
            text = "No cloud drives are connected. Connect one in the Uglo Dashboard at https://uglohub.com/dashboard."
        yield self.create_json_message({"drives": drives})
        yield self.create_text_message(text)
