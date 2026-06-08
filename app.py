import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="For You, My Home",
    page_icon="🖤",
    layout="wide"
)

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
### 1. I felt you before I knew you
Songs 1–8: cosmic longing, recognition, destiny.

### 2. You saved me
Songs 9–20: love as rescue, safety, and home.

### 3. We belong to each other
Songs 21–30: timeless love, devotion, and transcendence.
""")

st.divider()

selected_song = st.selectbox(
    "Choose a song to highlight",
    df["Song"].tolist()
)

song_row = df[df["Song"] == selected_song].iloc[0]

st.markdown(f"""
## Now playing
### {selected_song}
**Artist:** {song_row["Artist"]}
**Vibe:** {song_row["Vibe"]}

Search it on YouTube Music or Spotify and add it to the playlist.
""")
