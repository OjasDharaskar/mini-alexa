from datetime import datetime

def get_current_time() -> str:
    """Returns the current system time in a user-friendly format (e.g., 3:45 PM)."""
    now = datetime.now()
    return f"It's currently {now.strftime('%I:%M %p').lstrip('0')}."

def get_current_date() -> str:
    """Returns the current system date in a user-friendly format (e.g., August 23, 2026)."""
    now = datetime.now()
    return f"Today's date is {now.strftime('%B %d, %Y')}."
