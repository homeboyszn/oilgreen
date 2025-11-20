# components/navbar.py

import streamlit as st
from pathlib import Path


# -----------------------------------------------------
# AVATAR LOADING LOGIC
# -----------------------------------------------------
def _avatar_source():
    """
    Determines which avatar image to show:
    1) Uploaded avatar stored in session_state["user"]["avatar"]
    2) Default logo in assets/images/logo.png
    """

    # User uploaded avatar (from profile or create account)
    user = st.session_state.get("user", {})
    avatar_bytes = user.get("avatar")

    if avatar_bytes:
        return avatar_bytes  # raw bytes

    # Default app logo
    default_logo = Path("assets/images/logo.png")
    if default_logo.exists():
        return str(default_logo)

    return None



# -----------------------------------------------------
# NAVBAR RENDER
# -----------------------------------------------------
def render(title="Campus Resource Hub"):

    # ---- Inject fixed CSS ----
    st.markdown("""
        <style>
            .navbar-container {
                width: 100%;
                background: linear-gradient(90deg, #0A3D91, #1666C5, #13B5C8);
                padding: 18px 28px;
                border-radius: 14px;
                display: flex;
                align-items: center;
                justify-content: space-between;
                margin-bottom: 25px;
                box-shadow: 0 4px 14px rgba(0,0,0,0.08);
            }

            .navbar-left {
                display: flex;
                align-items: center;
                gap: 14px;
            }

            .navbar-title {
                font-size: 22px;
                font-weight: 700;
                color: white !important;
                letter-spacing: 0.4px;
                text-shadow: 0px 1px 3px rgba(0,0,0,0.35);
            }

            .notif-btn {
                background: white;
                border-radius: 12px;
                padding: 6px 12px;
                font-size: 18px;
                border: none;
                cursor: pointer;
                box-shadow: 0px 2px 6px rgba(0,0,0,0.15);
            }
        </style>
    """, unsafe_allow_html=True)

    # ---- NAVBAR LAYOUT ----
    st.markdown("<div class='navbar-container'>", unsafe_allow_html=True)

    col_left, col_right = st.columns([9, 1])

    # -------------------------
    # LEFT SECTION (AVATAR + TITLE)
    # -------------------------
    with col_left:
        st.markdown("<div class='navbar-left'>", unsafe_allow_html=True)

        avatar = _avatar_source()
        if avatar:
            st.image(avatar, width=44)
        else:
            st.write("")

        st.markdown(f"<div class='navbar-title'>{title}</div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    # -------------------------
    # RIGHT SECTION (NOTIFICATION BUTTON)
    # -------------------------
    with col_right:
        if st.button("🔔", key="nav_notif", help="Notifications"):
            st.session_state.setdefault("notifications", []).append("New campus announcement")
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

    # -------------------------
    # NOTIFICATIONS DROPDOWN
    # -------------------------
    notes = st.session_state.get("notifications", [])
    if notes:
        with st.expander(f"Notifications ({len(notes)})"):
            for n in notes[-6:][::-1]:
                st.markdown(f"- {n}")
