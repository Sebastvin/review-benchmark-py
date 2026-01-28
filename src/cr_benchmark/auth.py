from typing import Optional, Dict, Any


def get_login(state: Dict[str, Any]) -> Optional[str]:
    """Safely read login from auth state. Returns None if missing/invalid."""
    user = state.get("github_authenticated_user")
    if not isinstance(user, dict):
        return None
    login = user.get("login")
    return login if isinstance(login, str) else None
