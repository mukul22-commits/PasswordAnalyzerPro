import streamlit as st


def glass_card(title, value, icon="📊"):

    html = f"""<div class="metric-card">

<div class="card-header">

<span class="icon">

{icon}

</span>

<span class="card-title">

{title}

</span>

</div>

<div class="card-value">

{value}

</div>

</div>"""

    st.markdown(

        html,

        unsafe_allow_html=True

    )