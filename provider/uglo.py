from typing import Any

import httpx
from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError


class UgloProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        api_key = str(credentials.get("api_key") or "").strip()
        if not api_key:
            raise ToolProviderCredentialValidationError("Uglo API key is required")
        try:
            response = httpx.get(
                "https://api.uglohub.com/api/drives",
                headers={"Authorization": f"Bearer {api_key}"},
                timeout=20,
            )
            if response.status_code != 200:
                raise ToolProviderCredentialValidationError(
                    f"Uglo returned HTTP {response.status_code}: {response.text[:200]}"
                )
        except httpx.HTTPError as exc:
            raise ToolProviderCredentialValidationError(f"Could not connect to Uglo: {exc}") from exc
