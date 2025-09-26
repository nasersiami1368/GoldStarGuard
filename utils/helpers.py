from db import supabase

DEFAULT_LANG = "fa"

def get_lang(user_id: int) -> str:
    res = supabase.table("users").select("language").eq("id", user_id).execute()
    if res.data and res.data[0].get("language"):
        return res.data[0]["language"]
    return DEFAULT_LANG
