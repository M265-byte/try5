import streamlit as st
from PIL import Image
import time

# -----------------------------
# Helper function to load images
# -----------------------------
def load_image(img_path):
    return Image.open(f"images/{img_path}")

# -----------------------------
# Session state initialization
# -----------------------------
if "page" not in st.session_state:
    st.session_state.page = "menu"
if "email" not in st.session_state:
    st.session_state.email = ""
if "password" not in st.session_state:
    st.session_state.password = ""
if "character" not in st.session_state:
    st.session_state.character = None
if "score" not in st.session_state:
    st.session_state.score = 0
if "hearts" not in st.session_state:
    st.session_state.hearts = 4
if "start_time" not in st.session_state:
    st.session_state.start_time = None
if "crew_intro_done" not in st.session_state:
    st.session_state.crew_intro_done = False

# -----------------------------
# Menu Page
# -----------------------------
if st.session_state.page == "menu":
    st.image(load_image("menu_background.png"))
    st.title("Welcome to Ancient Tale")
    if st.button("Start"):
        st.session_state.page = "login"

# -----------------------------
# Login Page
# -----------------------------
elif st.session_state.page == "login":
    st.title("Login / Register")
    email = st.text_input("Enter your email")
    password = st.text_input("Create a password", type="password")
    verification = st.text_input("Enter verification code sent to email")
    if st.button("Submit"):
        if email and password and verification:
            st.session_state.email = email
            st.session_state.password = password
            st.session_state.page = "character_select"
        else:
            st.error("Please fill all fields and verify your email.")

# -----------------------------
# Character Selection
# -----------------------------
elif st.session_state.page == "character_select":
    st.title("Choose Your Character")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Select Nahyan"):
            st.session_state.character = "nahyan.png"
            st.session_state.page = "seacoast"
    with col2:
        if st.button("Select Dhabia"):
            st.session_state.character = "dhabia.png"
            st.session_state.page = "seacoast"

# -----------------------------
# Seacoast with Kids Quiz
# -----------------------------
elif st.session_state.page == "seacoast":
    st.title("Seacoast Scene")
    st.image(load_image("seacoast_background.png"))
    st.image(load_image(st.session_state.character), width=100)

    st.write("You see kids playing traditional games. Ask them what they are playing:")

    first_question = st.radio(
        "Choose the correct game:",
        ["Tile", "Qubba", "Salam Bil-Aqal", "Khosah Bibusah"]
    )
    if st.button("Submit Answer 1"):
        if first_question == "Tile":
            st.success("Correct! +1 point")
            st.session_state.score += 1
        else:
            st.error("Wrong! No point")

    second_question = st.radio(
        "What game are the other kids playing?",
        ["Khosah Bibusah", "Tile", "Mawieha", "Ghamayah"]
    )
    if st.button("Submit Answer 2"):
        if second_question == "Khosah Bibusah":
            st.success("Correct! +1 point")
            st.session_state.score += 1
        else:
            st.error("Wrong! No point")

    if st.button("Go to Ship"):
        st.session_state.page = "ship_intro"

# -----------------------------
# Ship Scene – Crew Introduction + Diving
# -----------------------------
elif st.session_state.page == "ship_intro":
    st.image(load_image("ship_background.png"))
    st.image(load_image(st.session_state.character), width=100)

    st.subheader("Naukhada: Welcome aboard! Let me introduce the crew.")

    crew = [
        {"name": "Naukhada", "role": "Captain of the ship", "img": "naukhada.png"},
        {"name": "Ghais / Diver", "role": "Main diver, strong and holds breath long", "img": "diver.png"},
        {"name": "Seeb", "role": "Diver's assistant, pulls rope to surface diver", "img": "seeb.png"},
        {"name": "Nahham", "role": "Sings sea songs to keep rhythm", "img": "nahham.png"},
        {"name": "Jallas", "role": "Opens oysters carefully", "img": "jallas.png"},
        {"name": "Sakooni", "role": "Steers the ship following Naukhada's orders", "img": "sakooni.png"},
        {"name": "Cook", "role": "Responsible for food", "img": "cook.png"},
        {"name": "Radeef / Tabab", "role": "Young apprentices, assist Seeb", "img": "radeef.png"},
    ]

    for member in crew:
        st.image(load_image(member["img"]), width=100)
        st.write(f"**{member['name']}**: {member['role']}")

    if not st.session_state.crew_intro_done:
        st.subheader("Diving Procedure:")
        st.write("""
1. The diver places the **futam** (nose plug) on their nose and holds a rope tied to a weight.
2. They descend quickly to the seabed with the help of the weight.
3. They start collecting oysters with their hands and place them in the **zabeel** (small basket).
4. When they are about to run out of air, the **Seeb** (assistant) pulls the rope to bring the diver back to the surface.
5. The diver rests briefly, then dives again multiple times during the day.
        """)
        st.session_state.crew_intro_done = True

    if st.button("Proceed to Pearl Diving"):
        st.session_state.page = "pearl_game"
        st.session_state.start_time = None
        st.session_state.hearts = 4
        st.session_state.score = st.session_state.score  # keep accumulated points

# -----------------------------
# Underwater Pearl Game
# -----------------------------
elif st.session_state.page == "pearl_game":
    st.title("Pearl Diving Game")
    st.image(load_image("underwater_background.png"))
    st.image(load_image(st.session_state.character), width=80)

    # Timer and hearts
    if st.session_state.start_time is None:
        st.session_state.start_time = time.time()

    elapsed_time = time.time() - st.session_state.start_time
    if elapsed_time > (4 - st.session_state.hearts) * 30:
        if st.session_state.hearts > 0:
            st.session_state.hearts -= 1

    col1, col2 = st.columns([1,1])
    with col1:
        st.write("Hearts:")
        for i in range(4):
            if i < st.session_state.hearts:
                st.image(load_image("heart_full.png"), width=30)
            else:
                st.image(load_image("heart_empty.png"), width=30)
    with col2:
        st.write(f"Score: {st.session_state.score}")

    # Pearls and questions
    pearl_positions = [(100,100), (250,150), (400,200), (350,300)]
    pearl_questions = [
        {"question": "What is the knife used to open oysters called?", "options": ["Sukaria", "Mafak", "Tasa"], "answer": "Sukaria"},
        {"question": "Which pearl is large and pure white with a pink or silver tint?", "options": ["Dana", "Yaqouti", "Jiwan"], "answer": "Dana"},
        {"question": "Which pearl is slightly smaller than Jiwan, shiny white, resembles ruby?", "options": ["Yaqouti", "Yeka", "Mawz"], "answer": "Yaqouti"},
        {"question": "Which pearl has a yellowish or light blue tint?", "options": ["Batniya", "Qimashi", "Rasiyya"], "answer": "Qimashi"},
    ]

    for i, pos in enumerate(pearl_positions):
        if st.button(f"Pearl {i+1}"):
            question = pearl_questions[i]
            answer = st.radio(question["question"], question["options"])
            if st.button("Submit Answer"):
                if answer == question["answer"]:
                    st.session_state.score += 1
                    st.success("Correct!")
                else:
                    st.error("Wrong!")
                pearl_positions[i] = None  # Disable pearl

    if st.session_state.hearts == 0:
        st.error("You lost! All hearts are gone.")
        if st.button("Restart the Pearl
