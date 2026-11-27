
import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from streamlit.errors import StreamlitSecretNotFoundError
from supabase import create_client

# Project root directory
ROOT_DIR = Path(__file__).resolve().parents[1]

# Load environment variables from project root
load_dotenv(ROOT_DIR / ".env")


@st.cache_resource
def get_supabase_client():

    credentials = {}
    for name in ("SUPABASE_URL", "SUPABASE_KEY"):
        try:
            credentials[name] = st.secrets.get(name)
        except StreamlitSecretNotFoundError:
            credentials[name] = None
        credentials[name] = credentials[name] or os.getenv(name)

    missing_credentials = [
        name for name, value in credentials.items() if not value
    ]
    if missing_credentials:
        raise ValueError(
            "Missing Supabase credentials: "
            f"{', '.join(missing_credentials)}. "
            "Set them in Streamlit Community Cloud app settings > Secrets "
            "or in your local .env file."
        )

    return create_client(
        credentials["SUPABASE_URL"],
        credentials["SUPABASE_KEY"],
    )


def fetch_data(view_name):

    supabase = get_supabase_client()

    response = (
        supabase
        .table(view_name)
        .select("*")
        .execute()
    )

    return response.data
