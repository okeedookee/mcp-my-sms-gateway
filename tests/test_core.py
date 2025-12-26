import pytest
from unittest.mock import MagicMock, patch
from mcp_my_sms_gateway import core

@pytest.fixture
def mock_storage():
    with patch("mcp_my_sms_gateway.core._get_storage") as mock:
        storage_instance = MagicMock()
        mock.return_value = storage_instance
        yield storage_instance

def test_get_sms_list_empty(mock_storage):
    mock_storage.read_content.return_value = ("", "sha1")
    assert core.get_sms_list() == []

def test_get_sms_list_with_content(mock_storage):
    # CSV without header
    content = "123,hello\r\n456,world"
    mock_storage.read_content.return_value = (content, "sha1")
    expected = [
        {"number": "123", "message": "hello"},
        {"number": "456", "message": "world"}
    ]
    assert core.get_sms_list() == expected



def test_update_sms_list_add(mock_storage):
    mock_storage.read_content.return_value = ("123,hello\r\n", "sha1")
    
    core.update_sms_list("789", "new")
    
    args, _ = mock_storage.write_content.call_args
    written_content = args[0]
    # Expect quoting now (QUOTE_NONNUMERIC quotes strings)
    assert '"123","hello"' in written_content
    assert '"789","new"' in written_content

def test_update_sms_list_update(mock_storage):
    mock_storage.read_content.return_value = ("123,hello\r\n", "sha1")
    
    core.update_sms_list("123", "updated")
    
    args, _ = mock_storage.write_content.call_args
    written_content = args[0]
    assert '"123","updated"' in written_content
    assert '"123","hello"' not in written_content

def test_delete_sms_by_number(mock_storage):
    content = "123,hello\r\n456,world"
    mock_storage.read_content.return_value = (content, "sha1")
    
    core.delete_sms_by_number("123")
    
    args, _ = mock_storage.write_content.call_args
    args, _ = mock_storage.write_content.call_args
    written_content = args[0]
    assert "123" not in written_content
    assert '"456","world"' in written_content

def test_update_sms_list_creates_file_if_missing(mock_storage):
    # Simulate 404/file missing
    mock_storage.read_content.return_value = ("", "")
    
    core.update_sms_list("101", "first")
    
    args, kwargs = mock_storage.write_content.call_args
    written_content = args[0]
    sha = args[2] if len(args) > 2 else kwargs.get("sha")
    
    assert "number,message" not in written_content
    assert '"101","first"' in written_content
    # SHA should be falsy (empty string or None) to trigger creation
    assert not sha

