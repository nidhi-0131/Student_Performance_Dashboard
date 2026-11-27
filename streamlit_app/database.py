
import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from supabase import create_client

# Project root directory
ROOT_DIR = Path(__file__).resolve().parents[1]

# Load environment variables from project root
load_dotenv(ROOT_DIR / ".env")


@st.cache_resource
def get_supabase_client():

    supabase_url = os.getenv("SUPABASE_URL")
    supabase_key = os.getenv("SUPABASE_KEY")

    if not supabase_url or not supabase_key:
        raise ValueError(
            "Supabase credentials are missing. "
            "Check your .env file."
        )

    return create_client(supabase_url, supabase_key)


def fetch_data(view_name):

    supabase = get_supabase_client()

    response = (
        supabase
        .table(view_name)
        .select("*")
        .execute()
    )

    return response.data
