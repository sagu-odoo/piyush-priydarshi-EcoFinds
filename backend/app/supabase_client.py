
import os
from supabase import create_client, Client

SUPABASE_URL = os.environ["https://ukxkpdtjxhzxapwjnooq.supabase.co"]
SUPABASE_ANON_KEY = os.environ["eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InVreGtwZHRqeGh6eGFwd2pub29xIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTcxNTE5NjUsImV4cCI6MjA3MjcyNzk2NX0.E-3YQnkvDizFzN0i9_K8YueEMmWjp1LhozjyGCX9CaU"]
supabase: Client = create_client(SUPABASE_URL, SUPABASE_ANON_KEY)
