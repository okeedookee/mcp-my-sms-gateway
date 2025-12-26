import os
import csv
import io
from typing import List, Dict
from dotenv import load_dotenv
from .client import GitHubStorage

# Load environment variables
load_dotenv()

def _get_storage() -> GitHubStorage:
    url = os.environ.get("SMS_GATEWAY_FILE_URL")
    token = os.environ.get("GITHUB_TOKEN")
    
    if not url or not token:
        raise ValueError("Environment variables SMS_GATEWAY_FILE_URL and GITHUB_TOKEN must be set.")
    
    return GitHubStorage(url, token)

def get_sms_list() -> List[Dict[str, str]]:
    storage = _get_storage()
    content, _ = storage.read_content()
    
    if not content:
        return []

    sms_list = []
    # Parse CSV from string

    f = io.StringIO(content)
    reader = csv.DictReader(f, fieldnames=["number", "message"])
    
    for row in reader:
        if row["number"] and row["message"]: # validation
             sms_list.append({"number": row["number"], "message": row["message"]})
             
    return sms_list

def update_sms_list(number: str, message: str) -> str:
    """
    Updates (upserts) a single SMS to the list.
    """
    storage = _get_storage()
    content, sha = storage.read_content()
    
    sms_list = []
    # Reuse parsing logic? Or just call get_sms_list?
    # get_sms_list uses _get_storage which makes a new request.
    # We want to use the SHA from the read we just did to ensure atomicity/optimistic locking (if supported by client, but client returns sha).
    
    # Parse existing content
    if content:
        f = io.StringIO(content)
        # Check integrity or just read? 
        # If we mistakenly read a header as a row, it might be bad if the user manually added one.
        # But requirement says "no need to have csv header".
        # If user manually modified file with header, we might duplicate it or treat it as data.
        # I will strictly assume NO header as per instruction.
        reader = csv.DictReader(f, fieldnames=["number", "message"])
            
        for row in reader:
             if row["number"] and row["message"]:
                 sms_list.append(row)

    # Upsert logic
    found = False
    for item in sms_list:
        if item["number"] == number:
            item["message"] = message
            found = True
            break
    
    if not found:
        sms_list.append({"number": number, "message": message})
        
    # Serialize to CSV
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=["number", "message"], quoting=csv.QUOTE_NONNUMERIC)
    # writer.writeheader() # REMOVED
    writer.writerows(sms_list)
    new_content = output.getvalue()
    
    storage.write_content(new_content, f"Update SMS for {number}", sha)
    return f"Updated SMS for {number}"

def delete_sms_list() -> str:
    """
    Clears the SMS list.
    """
    storage = _get_storage()
    content, sha = storage.read_content()
    
    # Write empty file (or nothing)
    storage.write_content("", "Clear SMS list", sha)
    return "Cleared SMS list"

def delete_sms_by_number(number: str) -> str:
    storage = _get_storage()
    content, sha = storage.read_content()
    
    if not content:
        return "List is empty"

    sms_list = []

    f = io.StringIO(content)
    reader = csv.DictReader(f, fieldnames=["number", "message"])

    original_count = 0
    for row in reader:
        original_count += 1
        if row["number"] != number:
             sms_list.append(row)
             
    if len(sms_list) == original_count:
        return f"Number {number} not found"
        
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=["number", "message"], quoting=csv.QUOTE_NONNUMERIC)
    # writer.writeheader() # REMOVED
    writer.writerows(sms_list)
    new_content = output.getvalue()
    
    storage.write_content(new_content, f"Delete SMS for {number}", sha)
    return f"Deleted SMS for {number}"
