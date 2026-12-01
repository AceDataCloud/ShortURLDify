from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from tools.client import ShortURLClient, ShortURLRequestError


class AceShortURLProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict) -> None:
        try:
            ShortURLClient(credentials.get("acedata_bearer_token")).validate()
        except (TypeError, ValueError, ShortURLRequestError) as error:
            raise ToolProviderCredentialValidationError(str(error)) from None
