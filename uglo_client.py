from typing import Any
import httpx

BASE_URL = "https://api.uglohub.com"


class UgloError(Exception):
    pass


class UgloClient:
    def __init__(self, api_key: str):
        if not api_key:
            raise UgloError("Uglo API key is missing")
        self.api_key = api_key

    def get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        clean = {k: v for k, v in (params or {}).items() if v is not None and v != ""}
        try:
            response = httpx.get(
                f"{BASE_URL}{path}",
                params=clean,
                headers={"Authorization": f"Bearer {self.api_key}"},
                timeout=60,
            )
        except httpx.HTTPError as exc:
            raise UgloError(f"Uglo request failed: {exc}") from exc
        if response.status_code >= 400:
            try:
                body = response.json()
                message = body.get("error") or body.get("message") or response.text
            except Exception:
                message = response.text
            raise UgloError(f"Uglo HTTP {response.status_code}: {message}")
        return response.json()


def client_for(tool: Any) -> UgloClient:
    credentials = getattr(tool.runtime, "credentials", None) or {}
    return UgloClient(str(credentials.get("api_key") or "").strip())
