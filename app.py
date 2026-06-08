import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="For You, My Home",
    page_icon="🖤",
    layout="wide"
)

st.markdown("""
<style>
    /* Warm background */
    .stApp {
        background: linear-gradient(135deg, #1a0a00 0%, #2d1200 40%, #1a0a00 100%);
        color: #f5e6d3;
    }

    /* Main content area */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* Title */
    h1 {
        font-size: 3rem !important;
        font-weight: 800 !important;
        background: linear-gradient(90deg, #ff8c42, #ffb347, #e05c00);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: -1px;
    }

    /* Subheaders */
    h2, h3 {
        color: #ffb347 !important;
    }

    /* Caption */
    .stCaption {
        color: #c8956c !important;
        font-size: 1rem !important;
    }

    /* Metrics */
    [data-testid="stMetric"] {
        background: linear-gradient(135deg, #3d1c00, #5a2d00);
        border: 1px solid #7a4010;
        border-radius: 16px;
        padding: 1.2rem 1.5rem;
    }
    [data-testid="stMetricLabel"] {
        color: #c8956c !important;
        font-size: 0.85rem !important;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    [data-testid="stMetricValue"] {
        color: #ffb347 !important;
        font-size: 1.8rem !important;
        font-weight: 700 !important;
    }

    /* Search input */
    .stTextInput input {
        background-color: #2d1200 !important;
        border: 1px solid #7a4010 !important;
        border-radius: 12px !important;
        color: #f5e6d3 !important;
        padding: 0.75rem 1rem !important;
        font-size: 1rem !important;
    }
    .stTextInput input:focus {
        border-color: #ff8c42 !important;
        box-shadow: 0 0 0 2px rgba(255, 140, 66, 0.25) !important;
    }
    .stTextInput label {
        color: #c8956c !important;
    }

    /* Selectbox */
    .stSelectbox select, [data-baseweb="select"] {
        background-color: #2d1200 !important;
        border-color: #7a4010 !important;
        color: #f5e6d3 !important;
        border-radius: 12px !important;
    }
    .stSelectbox label {
        color: #c8956c !important;
    }

    /* Dataframe */
    .stDataFrame {
        border-radius: 16px;
        overflow: hidden;
        border: 1px solid #7a4010 !important;
    }
    [data-testid="stDataFrame"] > div {
        background-color: #2d1200 !important;
    }

    /* Divider */
    hr {
        border-color: #5a2d00 !important;
        margin: 1.5rem 0 !important;
    }

    /* Now playing card */
    .now-playing {
        background: linear-gradient(135deg, #3d1c00, #5a2d00);
        border: 1px solid #ff8c42;
        border-radius: 20px;
        padding: 2rem 2.5rem;
        margin-top: 1rem;
    }

    /* Arc sections */
    .arc-card {
        background: linear-gradient(135deg, #2d1200, #3d1c00);
        border-left: 4px solid #ff8c42;
        border-radius: 0 12px 12px 0;
        padding: 1rem 1.5rem;
        margin: 0.75rem 0;
    }

    /* General text */
    p, li {
        color: #e8d5bf !important;
    }

    /* Strong */
    strong {
        color: #ffb347 !important;
    }
</style>
""", unsafe_allow_html=True)

songs = [
    ("Wish You Were Here", "Pink Floyd", "psychedelic rock"),
    ("Romeo and Juliet", "Dire Straits", "rock / storytelling"),
    ("Under the Pressure", "The War on Drugs", "modern rock"),
    ("Space Song", "Beach House", "dream pop / indie"),
    ("Northern Sky", "Nick Drake", "folk rock"),
    ("Svefn-g-englar", "Sigur Rós", "post-rock / Icelandic"),
    ("This Must Be the Place (Naive Melody)", "Talking Heads", "art rock"),
    ("Andromeda", "Weyes Blood", "psychedelic pop-rock"),
    ("Apocalypse", "Cigarettes After Sex", "dream rock"),
    ("Holocene", "Bon Iver", "indie folk"),

    ("La Cura", "Franco Battiato", "Italian / art pop-rock"),
    ("Je te laisserai des mots", "Patrick Watson", "French / indie"),
    ("Into My Arms", "Nick Cave & The Bad Seeds", "alternative rock"),
    ("Nude", "Radiohead", "art rock"),
    ("The Night We Met", "Lord Huron", "indie rock"),
    ("Anchor", "Novo Amor", "indie folk"),
    ("Only Love", "Ben Howard", "indie folk-rock"),
    ("Mykonos", "Fleet Foxes", "indie folk-rock"),
    ("Nothing to Find", "The War on Drugs", "modern rock"),
    ("K.", "Cigarettes After Sex", "dream rock"),

    ("Heroes", "David Bowie", "classic rock"),
    ("Cosmic Love", "Florence + The Machine", "indie rock"),
    ("All I Need", "Radiohead", "alternative rock"),
    ("To Build a Home", "The Cinematic Orchestra", "cinematic indie"),
    ("Cherry Wine (Live)", "Hozier", "folk rock"),
    ("The Stable Song", "Gregory Alan Isakov", "indie folk"),
    ("An Ending (Ascent)", "Brian Eno", "ambient"),
    ("Shine On You Crazy Diamond", "Pink Floyd", "psychedelic rock"),
    ("Brothers in Arms", "Dire Straits", "rock ballad"),
    ("Comfortably Numb", "Pink Floyd", "psychedelic rock"),
]

df = pd.DataFrame(songs, columns=["Song", "Artist", "Vibe"])
df.index = df.index + 1

st.title("🖤 For You, My Home")
st.caption("A 30-song soulmate / twin flame playlist — psychedelic, indie, rock, and deeply romantic.")

st.markdown("""
This playlist is about **soulmates**, **twin flames**, **being saved by love**,
and that quiet feeling of: **"you are the one."**

Inspired by **Pink Floyd**, **Dire Straits**, **The War on Drugs**, **Radiohead**,
and emotional contemporary indie rock.
""")

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Songs", "30")

with col2:
    st.metric("Mood", "Cosmic love")

with col3:
    st.metric("Sound", "Rock / Psychedelic / Indie")

st.divider()

search = st.text_input("Search by song, artist, or vibe")

filtered_df = df.copy()

if search:
    filtered_df = df[
        df.apply(
            lambda row: search.lower() in " ".join(row.astype(str)).lower(),
            axis=1
        )
    ]

st.subheader("Playlist")
st.dataframe(filtered_df, use_container_width=True)

st.divider()

st.subheader("Emotional Arc")

st.markdown("""
<div class="arc-card">
<strong>I. I felt you before I knew you</strong><br>
<span style="color:#c8956c">Songs 1–8 · Cosmic longing, recognition, destiny</span>
</div>
<div class="arc-card">
<strong>II. You saved me</strong><br>
<span style="color:#c8956c">Songs 9–20 · Love as rescue, safety, and home</span>
</div>
<div class="arc-card">
<strong>III. We belong to each other</strong><br>
<span style="color:#c8956c">Songs 21–30 · Timeless love, devotion, and transcendence</span>
</div>
""", unsafe_allow_html=True)

st.divider()

selected_song = st.selectbox(
    "Choose a song to highlight",
    df["Song"].tolist()
)

song_row = df[df["Song"] == selected_song].iloc[0]

st.markdown(f"""
<div class="now-playing">
    <div style="color:#c8956c; font-size:0.8rem; text-transform:uppercase; letter-spacing:2px; margin-bottom:0.5rem">▶ Now Playing</div>
    <div style="font-size:1.8rem; font-weight:800; color:#ffb347; margin-bottom:0.25rem">{selected_song}</div>
    <div style="font-size:1.1rem; color:#e8d5bf; margin-bottom:0.5rem">{song_row["Artist"]}</div>
    <div style="display:inline-block; background:#5a2d00; color:#ffb347; border-radius:20px; padding:0.25rem 0.9rem; font-size:0.85rem; margin-bottom:1rem">{song_row["Vibe"]}</div>
    <div style="color:#a07050; font-size:0.9rem">Search on YouTube Music or Spotify to add it to your playlist.</div>
</div>
""", unsafe_allow_html=True)
