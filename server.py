from mcp.server.fastmcp import FastMCP
from typing import List, Optional, Dict
import anki_client
import storage

# Initialize the MCP server
mcp = FastMCP("FlashcardIt")

@mcp.tool()
def list_decks() -> List[str]:
    """
    Lists all available Anki decks. Use this to find the correct deck name before adding cards.
    """
    return anki_client.get_deck_names()

@mcp.tool()
def create_flashcard(front: str, back: str, deck_name: str = "Default", tags: List[str] = None) -> str:
    """
    Adds a single flashcard to the PENDING list.
    NOTE: This does NOT add it to Anki yet. Use 'commit_flashcards' to save to Anki.
    
    Args:
        front: The text for the front of the card.
        back: The text for the back of the card.
        deck_name: The name of the deck (default: "Default").
        tags: Optional list of tags (e.g., ["lecture1", "biology"])
    """
    storage.add_pending_card(front, back, deck_name, tags)
    return f"Card added to pending list. Front: '{front}'"

@mcp.tool()
def create_flashcards_bulk(cards: List[dict], deck_name: str = "Default") -> str:
    """
    Adds multiple flashcards to the PENDING list.
    
    Args:
        cards: A list of dictionaries, where each dict has "front" and "back" keys. 
               Example: [{"front": "Term", "back": "Def"}, {"front": "Q", "back": "A"}]
        deck_name: The target deck.
    """
    count = 0
    for card in cards:
        front = card.get("front")
        back = card.get("back")
        tags = card.get("tags", [])
        
        if front and back:
            storage.add_pending_card(front, back, deck_name, tags)
            count += 1
            
    return f"Added {count} cards to pending list. Run 'commit_flashcards' to save them to Anki."

@mcp.tool()
def list_pending_cards() -> str:
    """
    Lists all cards currently in the pending staging area, grouped by deck.
    Returns a formatted string with global indices to facilitate removal or editing.
    """
    cards = storage.get_pending_cards()
    if not cards:
        return "No pending cards."

    cards_by_deck = {}
    for i, card in enumerate(cards):
        deck_name = card['deck']
        if deck_name not in cards_by_deck:
            cards_by_deck[deck_name] = []
        cards_by_deck[deck_name].append((i, card))

    output = "Pending Cards (grouped by deck):\n"
    for deck_name, deck_cards in cards_by_deck.items():
        output += f"\nDeck: {deck_name}\n"
        for global_idx, card in deck_cards:
            output += f"  [{global_idx}] Front: {card['front']} | Back: {card['back']} | Tags: {card['tags']}\n"
    return output

@mcp.tool()
def remove_pending_card(index: int) -> str:
    """
    Removes a card from the pending list by its index (see 'list_pending_cards').
    """
    if storage.delete_pending_card(index):
        return f"Removed card at index {index}."
    return f"Failed: Invalid index {index}."

@mcp.tool()
def edit_pending_card(index: int, front: Optional[str] = None, back: Optional[str] = None, deck: Optional[str] = None, tags: Optional[List[str]] = None) -> str:
    """
    Edits a card in the pending list.
    Args:
        index: The index of the card to edit (from 'list_pending_cards').
        front: (Optional) New front text.
        back: (Optional) New back text.
        deck: (Optional) New deck name.
        tags: (Optional) New list of tags.
    """
    if storage.update_pending_card(index, front, back, deck, tags):
        return f"Updated card at index {index}."
    return f"Failed: Invalid index {index}."

@mcp.tool()
def commit_flashcards() -> str:
    """
    Commits all pending cards to Anki and the local backup file.
    After successful commit, clears the pending list and triggers a sync.
    """
    cards = storage.get_pending_cards()
    if not cards:
        return "No pending cards to commit."
    
    success_count = 0
    errors = []
    
    # 1. Process cards
    for card in cards:
        front = card['front']
        back = card['back']
        deck = card['deck']
        tags = card['tags']
        
        try:
            # Ensure deck exists
            anki_client.create_deck(deck)
            
            # Add to Anki
            anki_client.add_note(front, back, deck, tags)
            
            # Log to storage (backup file)
            storage.log_card(front, back, deck)
            
            success_count += 1
        except Exception as e:
            errors.append(f"Failed to add '{front}': {e}")
    
    # 2. Clear pending if anything was processed
    if success_count > 0:
        # If there were errors, we might want to keep the failed ones? 
        # For simplicity in this iteration, we clear all and report errors.
        # Ideally, we'd rewrite the pending file with only failed ones.
        
        # Let's rewrite pending with failed ones? Or just keep all and let user sort it out?
        # Let's clear and re-add failed ones? Or simpler: Just don't clear if errors exist.
        # But then we duplicate successful ones if we retry.
        # Strategy: We consumed the list. We should empty it and maybe re-populate with failed ones?
        # Or better: We iterate and build a list of 'remaining'.
        
        # Let's redo the loop logic slightly to handle this better.
        pass # See revised logic below
        
    # Revised Logic:
    remaining_cards = []
    success_count = 0
    errors = []
    
    for card in cards:
        front = card['front']
        back = card['back']
        deck = card['deck']
        tags = card['tags']
        
        try:
            anki_client.create_deck(deck)
            anki_client.add_note(front, back, deck, tags)
            storage.log_card(front, back, deck)
            success_count += 1
        except Exception as e:
            errors.append(f"'{front}': {e}")
            remaining_cards.append(card)
            
    storage.save_pending(remaining_cards)
    
    # 3. Sync
    sync_msg = ""
    if success_count > 0:
        try:
            anki_client.sync()
            sync_msg = " Anki sync triggered."
        except:
            sync_msg = " Anki sync failed."
            
    result = f"Committed {success_count}/{len(cards)} cards.{sync_msg}"
    if errors:
        result += f"\nErrors:\n" + "\n".join(errors)
        result += "\nFailed cards remain in pending list."
        
    return result

@mcp.tool()
def sync_anki_and_backup() -> str:
    """
    Manually triggers Anki synchronization and Git backup.
    """
    anki_res = "Anki Sync: "
    try:
        anki_client.sync()
        anki_res += "Success"
    except Exception as e:
        anki_res += f"Failed ({e})"
        
    git_res = storage.git_backup()
    
    return f"{anki_res}. {git_res}"

if __name__ == "__main__":
    mcp.run()