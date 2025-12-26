import pytest
import httpx
from unittest.mock import MagicMock, patch
from mcp_my_sms_gateway.client import GitHubStorage

def test_github_storage_write_content_raises_on_404():
    client = GitHubStorage("https://github.com/owner/repo/blob/main/file.txt", "token")
    
    with patch("httpx.put") as mock_put:
        mock_response = MagicMock()
        mock_response.status_code = 404
        mock_put.return_value = mock_response
        
        with pytest.raises(ValueError, match="The Repository 'owner/repo' or Branch 'main' may not exist"):
            client.write_content("content", "msg")
