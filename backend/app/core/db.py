from supabase import create_client
from app.core.config import SUPABASE_URL, SUPABASE_SERVICE_KEY

database = create_client(SUPABASE_URL, SUPABASE_SERVICE_KEY)