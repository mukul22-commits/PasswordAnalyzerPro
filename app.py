import streamlit as st
import requests
import plotly.express as px
import pandas as pd

from streamlit_option_menu import option_menu

from modules.entropy import calculate_entropy
from modules.strength import analyze_password
from modules.generator import generate_password
from modules.composition import analyze
from modules.hibp import check_password

from components.gauge import create_gauge
from components.cards import glass_card

from database.db import save_history
from database.db import get_history


st.set_page_config(

    page_title="Password Analyzer Pro",

    page_icon="🔐",

    layout="wide"

)

####################################################
# LOAD CSS
####################################################

def load_css():

    with open(
        "css/style.css",
        encoding="utf-8"
    ) as css:

        st.markdown(
            f"<style>{css.read()}</style>",
            unsafe_allow_html=True
        )


load_css()
###################################

###################################


def load_lottie(url):

    r = requests.get(url)

    if r.status_code != 200:

        return None

    return r.json()


shield = load_lottie(

"https://assets1.lottiefiles.com/packages/lf20_49rdyysj.json"

)

####################################################
# SIDEBAR
####################################################

with st.sidebar:

    st.image(
        "assets/banner.png",
        width="stretch"
    )

    st.markdown("## 🔐 Password Analyzer Pro")

    selected = option_menu(

        menu_title=None,

        options=[

            "Dashboard",

            "Generator",

            "History",

            "About"

        ],

        icons=[

            "house",

            "key",

            "clock-history",

            "info-circle"

        ],

        default_index=0

    )

    st.markdown("---")

    st.caption(
        "Cyber Security Dashboard"
    )

####################################################
# PASSWORD GENERATOR
####################################################

if selected == "Generator":

    st.title("🔑 Secure Password Generator")

    st.write(
        "Generate strong passwords for better account security."
    )

    length = st.slider(
        "Password Length",
        8,
        40,
        16
    )

    upper = st.checkbox(
        "Uppercase Letters",
        True
    )

    lower = st.checkbox(
        "Lowercase Letters",
        True
    )

    digits = st.checkbox(
        "Numbers",
        True
    )

    symbols = st.checkbox(
        "Special Characters",
        True
    )

    if st.button("Generate Password"):

        password = generate_password(

            length,

            upper,

            lower,

            digits,

            symbols

        )

        st.success("Password Generated Successfully")

        st.code(
            password,
            language="text"
        )

        st.info(
            "Store this password securely."
        )

elif selected == "History":

    st.title("📊 Password Analysis Dashboard")

    history = get_history()

    if len(history) == 0:

        st.info("No analysis history available.")

    else:

        columns = [
            "ID",
            "Timestamp",
            "Entropy",
            "Score",
            "Length",
            "Crack Time"
        ]

        df = pd.DataFrame(history, columns=columns)

        st.subheader("📋 Dashboard Overview")

        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric(
                "Total Analyses",
                len(df)
            )

        with c2:
            st.metric(
                "Average Score",
                round(df["Score"].mean(), 2)
            )

        with c3:
            st.metric(
                "Average Entropy",
                round(df["Entropy"].mean(), 2)
            )

        st.divider()

        st.subheader("🗃 Analysis Records")

        st.dataframe(
            df,
            width="stretch"
        )

        st.divider()

        st.subheader("📊 Password Score Analytics")

        score_chart = px.histogram(
            df,
            x="Score",
            nbins=5,
            title="Password Strength Distribution"
        )

        st.plotly_chart(
            score_chart,
            width="stretch"
        )

        st.subheader("📈 Entropy Analysis Timeline")

        entropy_chart = px.line(
            df,
            x="ID",
            y="Entropy",
            markers=True,
            title="Entropy Over Time"
        )

        st.plotly_chart(
            entropy_chart,
            width="stretch"
        )

        csv = df.to_csv(index=False)

        st.download_button(
            "⬇ Download History (CSV)",
            csv,
            file_name="password_history.csv",
            mime="text/csv"
        )

###################################

elif selected == "About":

    st.title(

        "ℹ About Password Analyzer Pro"

    )

    st.markdown("""

## Features

- 🔐 Password Strength Analysis
- 🧠 Entropy Calculation
- 🛡 Password Security Score
- 🌐 Public Breach Intelligence
- 📊 Interactive Dashboard
- 📈 Password Analytics
- 🗃 History Tracking
- 🎲 Secure Password Generator
- 💾 SQLite Database
- 🎨 Glassmorphism Interface

---

## Technologies

- Python
- Streamlit
- Plotly
- SQLite
- zxcvbn
- Pandas
- Requests
- Lottie Animations

---

### Developed by

**Mukul Sharma**

Cyber Security Student

GLA University

""")

####################################################
# DASHBOARD
####################################################

else:

    ####################################################
    # HERO SECTION
    ####################################################

    hero_left, hero_right = st.columns([1.4, 1.8])

    with hero_left:

        st.image(
            "assets/banner.png",
            width="stretch"
        )

    with hero_right:

        st.markdown(
            """
<div class="hero-title">
PASSWORD ANALYZER PRO
</div>
""",
            unsafe_allow_html=True
        )

        st.markdown(
            """
<div class="hero-sub">

AI-Driven Password Security & Threat Intelligence Platform

</div>
""",
            unsafe_allow_html=True
        )

        st.info("""
### Platform Features

✔ Password Strength Analysis

✔ Entropy Calculation

✔ Public Breach Intelligence

✔ Password Analytics

✔ Secure Password Generator

✔ SQLite History Tracking

✔ Interactive Dashboard
""")

    st.divider()

    ####################################################
    # PASSWORD INPUT
    ####################################################

    password = st.text_input(

        "🔑 Enter Password",

        type="password",

        placeholder="Enter your password..."

    )

    if password:

        entropy = calculate_entropy(password)

        result = analyze_password(password)

        score = result["score"]

        crack = result["crack_times_display"][
            "offline_fast_hashing_1e10_per_second"
        ]

        upper_count, lower_count, digit_count, symbol_count = analyze(
            password
        )

        save_history(
            entropy,
            score,
            len(password),
            crack
        )

        ####################################################
        # METRIC CARDS
        ####################################################

        c1, c2, c3, c4 = st.columns(4)

        with c1:

            glass_card(
                "Entropy",
                f"{entropy:.2f} bits",
                "🧠"
            )

        with c2:

            glass_card(
                "Security",
                f"{score}/4",
                "🛡"
            )

        with c3:

            glass_card(
                "Length",
                f"{len(password)} Characters",
                "📏"
            )

        with c4:

            glass_card(
                "Crack Time",
                crack,
                "⏱"
            )

        ####################################################
        # PASSWORD SECURITY SCORE
        ####################################################

        st.subheader("🛡 Password Security Score")

        fig = create_gauge(score)

        st.plotly_chart(
            fig,
            width="stretch"
        )

        ####################################################
        # SECURITY ASSESSMENT
        ####################################################

        st.subheader("📈 Security Assessment")

        progress = score / 4

        st.progress(progress)

        if score == 0:

            st.error("🔴 Very Weak Password")

        elif score == 1:

            st.warning("🟠 Weak Password")

        elif score == 2:

            st.info("🟡 Moderate Password")

        elif score == 3:

            st.success("🔵 Strong Password")

        else:

            st.success("🟢 Very Strong Password")

        ####################################################
        # SECURITY RECOMMENDATIONS
        ####################################################

        st.subheader("💡 Security Recommendations")

        suggestions = result["feedback"]["suggestions"]

        if suggestions:

            for suggestion in suggestions:

                st.warning(f"⚠ {suggestion}")

        else:

            st.success("✅ Excellent Password! No recommendations.")

        ####################################################
        # BREACH INTELLIGENCE
        ####################################################

        st.subheader("🌐 Public Breach Intelligence")

        found, count = check_password(password)

        if found is None:

            st.warning(
                "Unable to connect to the Have I Been Pwned database."
            )

        elif found:

            st.error(
                f"⚠ This password has appeared in public data breaches {count:,} times."
            )

        else:

            st.success(
                "✅ This password was not found in the public breach database."
            )

        ####################################################
        # PASSWORD COMPOSITION ANALYSIS
        ####################################################

        st.subheader("🔤 Password Composition Analysis")

        labels = [

            "Uppercase",

            "Lowercase",

            "Numbers",

            "Symbols"

        ]

        values = [

            upper_count,

            lower_count,

            digit_count,

            symbol_count

        ]

        pie = px.pie(

            names=labels,

            values=values,

            hole=0.55,

            title="Character Distribution"

        )

        pie.update_traces(

            textposition="inside",

            textinfo="percent+label",

            marker=dict(

                colors=[

                    "#00F5A0",

                    "#00D9FF",

                    "#5D7CFF",

                    "#FF4D6D"

                ]

            )

        )

        pie.update_layout(

            paper_bgcolor="rgba(0,0,0,0)",

            plot_bgcolor="rgba(0,0,0,0)",

            font=dict(

                color="white",

                size=14

            ),

            showlegend=True

        )

        st.plotly_chart(

            pie,

            width="stretch"

        )

        ####################################################
        # PASSWORD SECURITY CHECKLIST
        ####################################################

        st.subheader("🛡 Password Compliance Checklist")

        checklist = [

            ("Length ≥ 12 Characters", len(password) >= 12),

            ("Contains Uppercase Letter", upper_count > 0),

            ("Contains Lowercase Letter", lower_count > 0),

            ("Contains Number", digit_count > 0),

            ("Contains Symbol", symbol_count > 0)

        ]

        left, right = st.columns(2)

        for index, (rule, status) in enumerate(checklist):

            with left if index < 3 else right:

                if status:

                    st.success(f"✅ {rule}")

                else:

                    st.error(f"❌ {rule}")

        ####################################################
        # PASSWORD STATISTICS
        ####################################################

        st.subheader("📊 Password Statistics")

        s1, s2, s3, s4 = st.columns(4)

        with s1:

            st.metric(

                "Password Length",

                len(password)

            )

        with s2:

            st.metric(

                "Unique Characters",

                len(set(password))

            )

        with s3:

            st.metric(

                "Repeated Characters",

                len(password) - len(set(password))

            )

        with s4:

            st.metric(

                "Character Variety",

                f"{(len(set(password))/len(password))*100:.1f}%"

            )

        ####################################################
        # FINAL SECURITY VERDICT
        ####################################################

        st.subheader("🏆 Final Security Verdict")

        if score == 4:

            st.success("""
### 🟢 Enterprise Grade

Excellent password.

This password is highly resistant to brute-force attacks and follows modern security practices.
""")

        elif score == 3:

            st.success("""
### 🔵 Strong Password

This password provides good protection.

Adding a few more random characters can further improve its security.
""")

        elif score == 2:

            st.warning("""
### 🟡 Moderate Password

This password is acceptable but can be improved.

Consider increasing its length and adding more character diversity.
""")

        elif score == 1:

            st.error("""
### 🟠 Weak Password

This password is vulnerable.

Use uppercase, lowercase, numbers, symbols, and increase the length.
""")

        else:

            st.error("""
### 🔴 Very Weak Password

This password can be cracked very quickly.

Choose a completely different password with high randomness.
""")
            
####################################################
# FOOTER
####################################################

st.markdown("---")

footer_left, footer_center, footer_right = st.columns([1,2,1])

with footer_left:

    st.markdown(
        """
### 👨‍💻 Developer

**Mukul Sharma**

Cyber Security Student

GLA University
"""
    )

with footer_center:

    st.markdown(
        """
<div style="text-align:center;">

<h2 style="
color:#00F5A0;
font-family:Orbitron;
">

🔐 Password Analyzer Pro

</h2>

AI-Driven Password Security & Threat Intelligence Platform

<br><br>

Built with

🐍 Python • ⚡ Streamlit • 📊 Plotly • 🗄 SQLite • 🔒 zxcvbn

<br><br>

Version 2.0

</div>
""",
        unsafe_allow_html=True
    )

with footer_right:

    st.markdown(
        """
### 🚀 Features

✅ Password Analysis

✅ Password Generator

✅ Breach Intelligence

✅ Analytics

✅ History

✅ Security Dashboard
"""
    )

st.markdown("---")

st.caption(
    "© 2026 Mukul Sharma | Password Analyzer Pro | For Educational & Cyber Security Research Purposes"
)
