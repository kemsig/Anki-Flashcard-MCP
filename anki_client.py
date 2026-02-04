import requests
import json
from typing import List, Dict, Any, Optional

ANKI_CONNECT_URL = "http://localhost:8765"

class AnkiConnectError(Exception):
    pass

def invoke(action: str, **params) -> Any:
    """
    Generic method to invoke AnkiConnect actions.
    """
    request_json = {
        "action": action,
        "version": 6,
        "params": params
    }
    
    try:
        response = requests.post(ANKI_CONNECT_URL, json=request_json)
        response_data = response.json()
    except requests.exceptions.ConnectionError:
        raise AnkiConnectError("Could not connect to Anki. Is Anki running and AnkiConnect installed?")
    
    if len(response_data) != 2:
        raise AnkiConnectError("Response has an unexpected number of fields.")
        
    if "error" not in response_data:
        raise AnkiConnectError("Response is missing required error field.")
        
    if "result" not in response_data:
        raise AnkiConnectError("Response is missing required result field.")
        
    if response_data["error"] is not None:
        raise AnkiConnectError(response_data["error"])
        
    return response_data["result"]

def get_deck_names() -> List[str]:
    """Retrieves a list of all deck names."""
    try:
        return invoke("deckNames")
    except AnkiConnectError:
        return []

def create_deck(deck_name: str) -> None:
    """Creates a deck if it doesn't exist."""
    try:
        invoke("createDeck", deck=deck_name)
    except AnkiConnectError:
        pass # Handle gracefully or re-raise

def add_note(front: str, back: str, deck_name: str, tags: List[str] = None) -> int:
    """
    Adds a note to Anki.
    Returns the Note ID.
    """
    if tags is None:
        tags = []
        
    note = {
        "deckName": deck_name,
        "modelName": "Basic",
        "fields": {
            "Front": front,
            "Back": back
        },
        "options": {
            "allowDuplicate": False
        },
        "tags": tags
    }
    
    return invoke("addNote", note=note)

def sync() -> None:
    """Triggers a synchronization in Anki."""
    invoke("sync")
