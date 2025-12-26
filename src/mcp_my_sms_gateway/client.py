import base64
import os
import httpx
from urllib.parse import urlparse

class GitHubStorage:
    def __init__(self, file_url: str, token: str):
        self.file_url = file_url
        self.token = token
        self.owner, self.repo, self.path, self.branch = self._parse_url(file_url)
        self.api_url = f"https://api.github.com/repos/{self.owner}/{self.repo}/contents/{self.path}"
        self.headers = {
            "Authorization": f"Bearer {self.token}",
            "Accept": "application/vnd.github.v3+json",
            "X-GitHub-Api-Version": "2022-11-28"
        }

    def _parse_url(self, url: str):
        # Expected format: https://github.com/owner/repo/blob/branch/path/to/file
        parsed = urlparse(url)
        parts = parsed.path.strip("/").split("/")
        if len(parts) < 5 or parts[2] != "blob":
            raise ValueError(f"Invalid GitHub file URL: {url}. Expected format: https://github.com/owner/repo/blob/branch/path/to/file")
        
        owner = parts[0]
        repo = parts[1]
        branch = parts[3]
        path = "/".join(parts[4:])
        return owner, repo, path, branch

    def read_content(self) -> tuple[str, str]:
        """
        Returns content (str) and sha (str).
        """
        response = httpx.get(self.api_url, headers=self.headers, params={"ref": self.branch})
        
        if response.status_code == 404:
            return "", "" # File not found
            
        response.raise_for_status()
        data = response.json()
        content = base64.b64decode(data["content"]).decode("utf-8")
        return content, data["sha"]

    def write_content(self, content: str, message: str, sha: str = None) -> None:
        """
        Writes content to file.
        """
        encoded_content = base64.b64encode(content.encode("utf-8")).decode("utf-8")
        payload = {
            "message": message,
            "content": encoded_content,
            "branch": self.branch
        }
        if sha:
            payload["sha"] = sha
            
        response = httpx.put(self.api_url, headers=self.headers, json=payload)
        
        if response.status_code == 404:
             raise ValueError(f"Failed to write to {self.api_url}. The Repository '{self.owner}/{self.repo}' or Branch '{self.branch}' may not exist.")
             
        response.raise_for_status()
