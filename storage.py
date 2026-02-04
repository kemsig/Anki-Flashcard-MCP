import os
import subprocess
import json
from datetime import datetime
from typing import List, Dict, Optional

STORAGE_FILE = "flashcards.md"
PENDING_FILE = "pending_cards.json"

def log_card(front: str, back: str, deck: str) -> None:
    """
    Appends the card to a Markdown file for backup/reference.
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"""
## {front}
{back}

*Deck: {deck} | Added: {timestamp}*
---
"""
    with open(STORAGE_FILE, "a", encoding="utf-8") as f:
        f.write(entry)

def git_backup() -> str:
    """
    Attempts to commit and push the changes to GitHub.
    Returns a status message.
    """
    if not os.path.exists(".git"):
        return "Not a git repository. Skipped git sync."
    
    try:
        subprocess.run(["git", "add", STORAGE_FILE], check=True, capture_output=True)
        # Check if there are changes to commit
        status = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True)
        if not status.stdout.strip():
             return "No changes to sync."

        subprocess.run(["git", "commit", "-m", f"Add flashcards {datetime.now().strftime('%Y-%m-%d')}"], check=True, capture_output=True)
        # We assume 'origin' and current branch are set up
        subprocess.run(["git", "push"], check=True, capture_output=True)
        return "Successfully synced to GitHub."
    except subprocess.CalledProcessError as e:
        return f"Git sync failed: {e}"

# --- Pending Cards Management ---

def load_pending() -> List[Dict]:
    if not os.path.exists(PENDING_FILE):
        return []
    try:
        with open(PENDING_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_pending(cards: List[Dict]) -> None:
    with open(PENDING_FILE, "w", encoding="utf-8") as f:
        json.dump(cards, f, indent=2)

def add_pending_card(front: str, back: str, deck: str, tags: List[str] = None) -> None:
    cards = load_pending()
    cards.append({
        "front": front,
        "back": back,
        "deck": deck,
        "tags": tags or []
    })
    save_pending(cards)

def get_pending_cards() -> List[Dict]:
    return load_pending()

def delete_pending_card(index: int) -> bool:
    cards = load_pending()
    if 0 <= index < len(cards):
        cards.pop(index)
        save_pending(cards)
        return True
    return False

def update_pending_card(index: int, front: Optional[str] = None, back: Optional[str] = None, deck: Optional[str] = None, tags: Optional[List[str]] = None) -> bool:
    cards = load_pending()
    if 0 <= index < len(cards):
        if front is not None: cards[index]["front"] = front
        if back is not None: cards[index]["back"] = back
        if deck is not None: cards[index]["deck"] = deck
        if tags is not None: cards[index]["tags"] = tags
        save_pending(cards)
        return True
    return False

def clear_pending() -> None:
    if os.path.exists(PENDING_FILE):
        os.remove(PENDING_FILE)