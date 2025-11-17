import streamlit as st

# -------------------------
# JEOPARDY - Matching Tile Sizes
# -------------------------
# Save this file as app.py and run with:
#   streamlit run app.py
#
# Change summary:
# - Introduced a single CSS variable --cell-height and applied it to both category headers
#   and point buttons so they share the same size.
# - Matched border-radius, padding, and centering for visual parity.
# - Kept all logic and questions unchanged.
# -------------------------

# Initialize game state
if 'num_teams' not in st.session_state:
    st.session_state.num_teams = None
if 'team_names' not in st.session_state:
    st.session_state.team_names = []
if 'team_scores' not in st.session_state:
    st.session_state.team_scores = {}
if 'answered' not in st.session_state:
    st.session_state.answered = []
if 'current_question' not in st.session_state:
    st.session_state.current_question = None
if 'show_answer' not in st.session_state:
    st.session_state.show_answer = False
if 'setup_step' not in st.session_state:
    st.session_state.setup_step = 1

# Categories (updated to be more descriptive)
categories = ["Space & Science", "Ancient History", "Countries & Places", "Language & Life", "Math & Nature"]

# Questions replaced with user's new list (kept original point values)
questions = [
    # Row 1 - 100 points
    {"points": 100, "category": 0, "question": "What element is the main component of the Sun?", "answer": "Hydrogen."},
    {"points": 100, "category": 1, "question": "What ancient civilization built the city of Petra?", "answer": "The Nabataeans."},
    {"points": 100, "category": 2, "question": "What European country uses the krona as its currency?", "answer": "Sweden."},
    {"points": 100, "category": 3, "question": "What language has the most words in its dictionary?", "answer": "English."},
    {"points": 100, "category": 4, "question": "What is the fastest land animal in the world?", "answer": "The cheetah."},
    # Row 2 - 200 points
    {"points": 200, "category": 0, "question": "What ocean current keeps Western Europe warmer than other regions at similar latitudes?", "answer": "The Gulf Stream."},
    {"points": 200, "category": 1, "question": "What empire built the Hagia Sophia before it became a mosque and then a museum?", "answer": "The Byzantine Empire."},
    {"points": 200, "category": 2, "question": "What scientist is known for the laws of planetary motion?", "answer": "Johannes Kepler."},
    {"points": 200, "category": 3, "question": "What country is the world’s largest producer of cocoa beans?", "answer": "Côte d’Ivoire (Ivory Coast)."},
    {"points": 200, "category": 4, "question": "What is the smallest bone in the human body?", "answer": "The stapes (in the ear)."},
    # Row 3 - 300 points
    {"points": 300, "category": 0, "question": "What mountain is the tallest from base to peak, not just above sea level?", "answer": "Mauna Kea."},
    {"points": 300, "category": 1, "question": "What dynasty built most of the sections of the Great Wall that survive today?", "answer": "The Ming dynasty."},
    {"points": 300, "category": 2, "question": "What chemical element has the highest melting point?", "answer": "Tungsten."},
    {"points": 300, "category": 3, "question": "What African lake is the deepest on the continent?", "answer": "Lake Tanganyika."},
    {"points": 300, "category": 4, "question": "What major city is located on two continents?", "answer": "Istanbul."},
    # Row 4 - 400 points
    {"points": 400, "category": 0, "question": "What mathematician invented the coordinate plane, combining algebra and geometry?", "answer": "René Descartes."},
    {"points": 400, "category": 1, "question": "What ancient trade route linked China to the Mediterranean?", "answer": "The Silk Road."},
    {"points": 400, "category": 2, "question": "What is the only mammal capable of true sustained flight?", "answer": "The bat."},
    {"points": 400, "category": 3, "question": "What nation was formerly known as Abyssinia?", "answer": "Ethiopia."},
    {"points": 400, "category": 4, "question": "What physicist discovered that electrons occupy “orbitals” rather than fixed orbits?", "answer": "Erwin Schrödinger."},
    # Row 5 - 500 points
    {"points": 500, "category": 0, "question": "What ancient kingdom built the rock-carved temples of Abu Simbel?", "answer": "Ancient Egypt (under Pharaoh Ramesses II)."},
    {"points": 500, "category": 1, "question": "What is the longest river in Europe?", "answer": "The Volga River."},
    {"points": 500, "category": 2, "question": "What is the most abundant gas in Earth’s atmosphere after nitrogen?", "answer": "Oxygen."},
    {"points": 500, "category": 3, "question": "What mathematician gave us the constant “e” used in calculus?", "answer": "Leonhard Euler."},
    {"points": 500, "category": 4, "question": "What protein structure shape is described as an “alpha helix”?", "answer": "A spiral-shaped secondary structure of proteins."},
]

# Improved CSS with shared cell height for category header and point tiles
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');

:root{
  --bg-start: #0f1724;
  --bg-end: #071033;
  --accent: #4f2cff;
  --accent-2: #2f7bff;
  --muted: #bfc9df;
  --text-light: #e8f0ff;
  --cell-height: 140px; /* single source of truth for header/tile height */
  --cell-radius: 16px;
}

/* Overall app background */
.stApp {
  background: linear-gradient(180deg, var(--bg-start) 0%, var(--bg-end) 100%);
  font-family: 'Inter', sans-serif;
  color: var(--text-light);
  padding: 18px 28px;
}

/* Header area */
.top-bar {
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:12px;
  margin-bottom: 18px;
}
.header-title {
  padding: 14px 18px;
  background: linear-gradient(90deg, var(--accent), var(--accent-2));
  border-radius: 10px;
  box-shadow: 0 6px 18px rgba(47,123,255,0.12);
  font-weight:700;
  font-size:20px;
  color:white;
}

/* Score cards */
.score-card {
  background: linear-gradient(180deg, rgba(255,255,255,0.02), rgba(255,255,255,0.01));
  border-radius: 10px;
  padding: 10px;
  text-align:center;
  box-shadow: 0 6px 20px rgba(0,0,0,0.6);
  border: 1px solid rgba(255,255,255,0.03);
}
.score-team {
  font-weight:600;
  color: var(--muted);
}
.score-value {
  font-size:28px;
  font-weight:700;
  color: white;
}

/* Category headers: use shared cell height and radius */
.category-header {
  background: linear-gradient(180deg, rgba(255,255,255,0.03), rgba(255,255,255,0.01));
  border-radius: var(--cell-radius);
  padding: 10px 16px;
  text-align:center;
  font-weight:700;
  color: white;
  box-shadow: 0 6px 18px rgba(0,0,0,0.6);
  border: 1px solid rgba(255,255,255,0.04);
  height: var(--cell-height);
  display:flex;
  align-items:center;
  justify-content:center;
  font-size:18px;
  margin-bottom: 12px;
  box-sizing: border-box;
}

/* Board container */
.board-row {
  margin-top: 12px;
  margin-bottom: 12px;
}

/* Point buttons: match header height, radius and centering */
.stButton > button {
  width: 100%;
  height: var(--cell-height); /* match header */
  border-radius: var(--cell-radius);
  background: linear-gradient(180deg, #2e1bff 0%, #3b2bff 100%);
  color: white;
  font-size: 20px;
  font-weight:700;
  border: none;
  box-shadow: 0 6px 18px rgba(79,44,255,0.18);
  transition: transform 0.08s ease, box-shadow 0.08s ease;
  display:flex;
  align-items:center;
  justify-content:center;
  padding: 8px 12px;
  box-sizing: border-box;
}
.stButton > button:hover {
  transform: translateY(-3px);
  box-shadow: 0 12px 28px rgba(79,44,255,0.22);
}

/* Disabled / answered cells */
.stButton > button[disabled], .stButton > button:disabled {
  background: linear-gradient(180deg, rgba(255,255,255,0.03), rgba(255,255,255,0.01));
  color: rgba(255,255,255,0.35);
  box-shadow: none;
  border: 1px solid rgba(255,255,255,0.02);
}

/* Question screen */
.question-screen {
  padding: 30px;
  text-align:center;
  border-radius: 12px;
  background: linear-gradient(180deg, rgba(255,255,255,0.02), rgba(255,255,255,0.01));
  box-shadow: 0 12px 30px rgba(2,6,23,0.6);
}

/* Answer highlight */
.answer {
  color: #00d66a;
  font-weight:700;
  margin-top: 18px;
  margin-bottom: 18px;
}

/* Back to board button small */
.back-btn .stButton>button {
  min-height:48px;
  font-size:16px;
  border-radius:10px;
}

/* Small tweaks for inputs */
[data-testid="stNumberInput"] input, [data-testid="stTextInput"] input {
  border-radius: 8px;
  height: 44px;
  padding: 8px 12px;
}
</style>
""", unsafe_allow_html=True)

# Top area: Title + Scores (when game started)
st.markdown("<div class='top-bar'>", unsafe_allow_html=True)
st.markdown("<div class='header-title'>🎮 JEOPARDY - Friendly Edition</div>", unsafe_allow_html=True)

# If no teams yet, show small placeholder for scores
if st.session_state.num_teams is None or len(st.session_state.team_scores) == 0:
    placeholder_cols = st.columns(2)
    with placeholder_cols[0]:
        st.markdown("<div class='score-card'><div class='score-team'>Teams</div><div class='score-value'>—</div></div>", unsafe_allow_html=True)
    with placeholder_cols[1]:
        st.markdown("<div class='score-card'><div class='score-team'>Status</div><div class='score-value'>Setup</div></div>", unsafe_allow_html=True)
else:
    score_cols = st.columns(max(3, st.session_state.num_teams))
    for i, (team, score) in enumerate(st.session_state.team_scores.items()):
        with score_cols[i]:
            st.markdown(f"<div class='score-card'><div class='score-team'>{team}</div><div class='score-value'>{score}</div></div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)
st.markdown("---")

# Team setup screen
if st.session_state.num_teams is None or len(st.session_state.team_scores) == 0:
    st.markdown("<div class='question-screen'>", unsafe_allow_html=True)
    st.markdown("<h2 style='margin-bottom:6px;'>Set up teams</h2>", unsafe_allow_html=True)

    if st.session_state.setup_step == 1:
        st.markdown("<p style='color:var(--muted)'>Choose how many teams will play.</p>", unsafe_allow_html=True)
        num = st.number_input("Number of teams (2-8):", min_value=2, max_value=8, value=2, key="num_teams_input")
        st.write("")
        if st.button("Next: Enter Team Names", type="primary", use_container_width=True, key="next_btn"):
            st.session_state.num_teams = num
            st.session_state.setup_step = 2
            st.rerun()

    elif st.session_state.setup_step == 2:
        st.markdown("<p style='color:var(--muted)'>Enter team names (you can leave defaults).</p>", unsafe_allow_html=True)
        team_names = []
        for i in range(st.session_state.num_teams):
            name = st.text_input(f"Team {i+1} name:", value=f"Team {i+1}", key=f"team_name_{i}")
            team_names.append(name)
        st.write("")
        if st.button("Start Game", type="primary", use_container_width=True, key="start_game_btn"):
            st.session_state.team_names = team_names
            st.session_state.team_scores = {name: 0 for name in team_names}
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# Main game
else:
    st.title("")  # keep spacing under top-bar

    # If no question is selected, show the board
    if st.session_state.current_question is None:
        # Categories row
        cols = st.columns(5)
        for i, cat in enumerate(categories):
            with cols[i]:
                st.markdown(f"<div class='category-header'>{cat}</div>", unsafe_allow_html=True)

        # Show question board (5 rows x 5 columns)
        for point_value in [100, 200, 300, 400, 500]:
            st.markdown("<div class='board-row'>", unsafe_allow_html=True)
            cols = st.columns(5)
            for cat_idx in range(5):
                with cols[cat_idx]:
                    # Find question for this cell
                    q_idx = None
                    for idx, q in enumerate(questions):
                        if q['points'] == point_value and q['category'] == cat_idx:
                            q_idx = idx
                            break

                    if q_idx is not None and q_idx not in st.session_state.answered:
                        if st.button(f"{point_value}", key=f"btn_{q_idx}"):  # numeric tile
                            st.session_state.current_question = q_idx
                            st.session_state.show_answer = False
                            st.rerun()
                    else:
                        # show a disabled button so the cell looks done
                        st.button("✓", key=f"done_{point_value}_{cat_idx}", disabled=True)
            st.markdown("</div>", unsafe_allow_html=True)

    # If a question is selected, show it full screen
    else:
        q_idx = st.session_state.current_question
        q = questions[q_idx]

        st.markdown("<div class='question-screen'>", unsafe_allow_html=True)
        st.markdown(f"<h1 style='font-size:52px; margin:6px 0;'>{q['points']}</h1>", unsafe_allow_html=True)
        st.markdown(f"<h3 style='font-size:22px; color:var(--muted); margin-top:6px;'>{q['question']}</h3>", unsafe_allow_html=True)

        # Show answer button
        if not st.session_state.show_answer:
            if st.button("Show Answer", type="primary", use_container_width=True):
                st.session_state.show_answer = True
                st.rerun()

        # If answer is shown, display it and team buttons
        if st.session_state.show_answer:
            st.markdown(f"<div class='answer'>✅ Answer: {q['answer']}</div>", unsafe_allow_html=True)
            st.markdown("---")
            st.markdown("<h4 style='text-align:center; color:var(--muted)'>Which team got it correct?</h4>", unsafe_allow_html=True)

            # Create buttons for each team to award points
            cols = st.columns(st.session_state.num_teams + 1)
            team_list = list(st.session_state.team_scores.keys())
            for i, team in enumerate(team_list):
                with cols[i]:
                    if st.button(f"✅ {team}", key=f"correct_{i}_{q_idx}", use_container_width=True):
                        st.session_state.team_scores[team] += q['points']
                        st.session_state.answered.append(q_idx)
                        st.session_state.current_question = None
                        st.session_state.show_answer = False
                        st.rerun()

            with cols[st.session_state.num_teams]:
                if st.button("❌ No one", key=f"no_one_{q_idx}", use_container_width=True):
                    st.session_state.answered.append(q_idx)
                    st.session_state.current_question = None
                    st.session_state.show_answer = False
                    st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='back-btn'>", unsafe_allow_html=True)
        if st.button("Back to Board"):
            st.session_state.current_question = None
            st.session_state.show_answer = False
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    # Game over
    if len(st.session_state.answered) == 25:
        st.markdown("---")
        st.success("🎉 Game Complete!")

        # Show final scores
        for team, score in st.session_state.team_scores.items():
            st.write(f"**{team}: {score}**")

        # Find winner (handle tie by choosing first max)
        winner = max(st.session_state.team_scores, key=st.session_state.team_scores.get)
        st.balloons()
        st.write(f"### 🏆 Winner: {winner}!")

        if st.button("Play Again"):
            st.session_state.num_teams = None
            st.session_state.team_names = []
            st.session_state.team_scores = {}
            st.session_state.answered = []
            st.session_state.current_question = None
            st.session_state.show_answer = False
            st.session_state.setup_step = 1
            st.rerun()