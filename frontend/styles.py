"""Dashboard theme styles."""


def load_css(dark_mode=False):
    """Return dashboard styles for the selected color theme."""
    if dark_mode:
        background = "#779990"
        surface = "#424a67"
        text = "#1B6868"
        muted = "#9ca3b4"
        border = "#303442"
        accent_soft = "#2c1657"
    else:
        background = "#f7f7fa"
        surface = "#ffffff"
        text = "#806453"
        muted = "#747684"
        border = "#a8a56a"
        accent_soft = "#f3edff"

    return f"""
    <style>
    :root {{
        color-scheme: {"dark" if dark_mode else "light"};
    }}

    .stApp {{
        background: {background};
        color: {text};
    }}

    [data-testid="stHeader"] {{
        background: transparent;
    }}

    [data-testid="stMainBlockContainer"] {{
        max-width: 1040px;
        padding-top: 1.15rem;
        padding-bottom: 4rem;
    }}

    [data-testid="stSidebar"] {{
        display: none;
    }}

    [data-testid="stVerticalBlockBorderWrapper"] {{
        background: {surface};
        border-color: {border};
        border-radius: 15px;
        box-shadow: 0 3px 14px #1315220a;
    }}

    [data-testid="stVerticalBlockBorderWrapper"] > div {{
        padding: 18px 20px;
    }}

    .top-brand {{
        color: {text};
        font-size: 25px;
        font-weight: 850;
        letter-spacing: 1.4px;
        text-align: center;
        padding-top: 3px;
    }}

    .top-brand span {{
        color: #8851d8;
    }}

    .section-kicker {{
        color: #8851d8;
        font-size: 10px;
        font-weight: 800;
        letter-spacing: 1.6px;
        margin-top: 14px;
    }}

    .section-heading {{
        color: {text};
        font-size: 24px;
        font-weight: 750;
        letter-spacing: -0.5px;
        margin: 2px 0 12px;
    }}

    .feature-icon {{
        color: #8851d8;
        font-size: 22px;
        font-weight: 700;
        margin-bottom: 6px;
    }}

    .feature-title {{
        color: {text};
        font-size: 17px;
        font-weight: 750;
        margin-bottom: 3px;
    }}

    .feature-description {{
        color: {muted};
        font-size: 13px;
        min-height: 20px;
        margin-bottom: 9px;
    }}

    [data-testid="stBaseButton-secondary"],
    [data-testid="stBaseButton-primary"] {{
        border-radius: 9px;
        min-height: 38px;
    }}

    [data-testid="stBaseButton-primary"] {{
        background: #8550d4;
        border-color: #8550d4;
    }}

    [data-testid="stBaseButton-primary"]:hover {{
        background: #713cc0;
        border-color: #713cc0;
    }}

    [data-testid="stSelectbox"] [data-baseweb="select"] > div {{
        background: {surface};
        border-color: {border};
    }}

    .ask-kicker {{
        margin-top: 23px;
    }}

    .ask-heading {{
        color: #4283ac;
        margin-bottom: 8px;
    }}

    [data-testid="stTextInput"] input {{
        background: {surface};
        color: {text};
        border: 1px solid {border};
        border-radius: 24px;
        min-height: 48px;
        padding-left: 18px;
    }}

    [data-testid="stTextInput"] input:focus {{
        border-color: #8851d8;
        box-shadow: 0 0 0 1px #8851d8;
    }}

    [data-testid="stFileUploader"] {{
        background: {accent_soft};
        border: 1px dashed {border};
        border-radius: 12px;
        padding: 12px;
    }}

    [data-testid="stDataFrame"] {{
        border: 1px solid {border};
        border-radius: 12px;
    }}

    [data-testid="stPopover"] button {{
        border-radius: 9px;
    }}

    footer {{
        visibility: hidden;
    }}

    @media (max-width: 700px) {{
        [data-testid="stMainBlockContainer"] {{
            padding-left: 1rem;
            padding-right: 1rem;
        }}

        .section-heading {{
            font-size: 21px;
        }}
    }}
    </style>
    """
