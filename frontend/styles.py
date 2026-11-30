"""Dashboard theme styles."""


def load_css(dark_mode=False):
    """Return dashboard styles for the selected color theme."""
    if dark_mode:
        background = "#10121a"
        surface = "#191c27"
        text = "#f4f3fa"
        muted = "#a3a6b8"
        border = "#303446"
        accent_soft = "#211d32"
        hero_background = "linear-gradient(125deg, #201a35 0%, #191d2c 60%, #172334 100%)"
        hero_highlight = "#a78bfa"
        hero_tagline = "#c4b5fd"
    else:
        background = "#f7f8fc"
        surface = "#ffffff"
        text = "#202234"
        muted = "#686b80"
        border = "#e3e5ef"
        accent_soft = "#f3edff"
        hero_background = "linear-gradient(125deg, #f1eaff 0%, #f8f7ff 58%, #edf5ff 100%)"
        hero_highlight = "#6d28d9"
        hero_tagline = "#5b21b6"

    return f"""
    <style>
    :root {{
        color-scheme: {"dark" if dark_mode else "light"};
    }}

    .stApp {{
        background: {background};
        color: {text};
    }}

    html {{
        scroll-behavior: smooth;
    }}

    [data-testid="stHeader"] {{
        background: transparent;
    }}

    [data-testid="stMainBlockContainer"] {{
        max-width: 1120px;
        padding-top: 1.3rem;
        padding-bottom: 4rem;
    }}

    section[data-testid="stSidebar"][data-collapsed="false"] {{
        display: block !important;
        min-width: 260px;
        background: {surface};
        border-right: 1px solid {border};
    }}

    [data-testid="stSidebar"] > div:first-child {{
        background: {surface};
    }}

    [data-testid="stSidebarContent"] {{
        padding-top: 1.2rem;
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

    .sidebar-brand {{
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 8px 8px 24px;
    }}

    .sidebar-logo {{
        display: grid;
        place-items: center;
        width: 42px;
        height: 42px;
        flex: 0 0 42px;
        border-radius: 12px;
        background: linear-gradient(140deg, #7457ed, #3985df);
        color: #fff;
        font-size: 23px;
        font-weight: 800;
        box-shadow: 0 6px 18px #3b5fca40;
    }}

    .sidebar-title {{
        color: {text};
        font-size: 15px;
        font-weight: 800;
        letter-spacing: 0.3px;
    }}

    .sidebar-subtitle {{
        color: {muted};
        font-size: 12px;
        margin-top: 2px;
    }}

    .sidebar-section-label {{
        color: {muted};
        font-size: 10px;
        font-weight: 750;
        letter-spacing: 1.25px;
        margin: 0 0 8px 11px;
    }}

    .top-brand span {{
        color: #8851d8;
    }}

    .st-key-hero_landing {{
        position: relative;
        isolation: isolate;
        display: flex;
        flex-direction: column;
        justify-content: center;
        box-sizing: border-box;
        min-height: max(560px, calc(100svh - 190px));
        overflow: hidden;
        padding: 48px 38px 34px;
        border: 1px solid {border};
        border-radius: 24px;
        background: {hero_background};
        box-shadow: 0 16px 54px #05060d30;
        animation: hero-rise 800ms cubic-bezier(.2,.8,.2,1) both;
    }}

    .st-key-hero_landing > div[data-testid="stVerticalBlock"] {{
        justify-content: center;
        gap: 1rem;
    }}

    .st-key-hero_landing::before {{
        position: absolute;
        z-index: -1;
        inset: -55%;
        background:
            radial-gradient(ellipse at 28% 42%, #8b5cf633 0, transparent 38%),
            radial-gradient(ellipse at 72% 55%, #3b82f633 0, transparent 40%);
        content: "";
        filter: blur(20px);
        animation: hero-glow 12s ease-in-out infinite alternate;
    }}

    .st-key-hero_landing [data-testid="stHorizontalBlock"] {{
        max-width: 500px;
        width: 100%;
        margin: 0 auto;
    }}

    .hero-panel {{
        position: relative;
        text-align: center;
        width: 100%;
    }}

    .hero-eyebrow {{
        color: #8851d8;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 2px;
        margin-bottom: 13px;
        animation: hero-fade-up 650ms 100ms both;
    }}

    .hero-panel h1 {{
        color: {text};
        font-size: clamp(34px, 5.2vw, 58px);
        font-weight: 800;
        letter-spacing: -2px;
        line-height: 1.08;
        margin: 0 auto 18px;
        animation: hero-text-reveal 1100ms 180ms cubic-bezier(.2,.7,.2,1) both;
    }}

    .hero-panel h1 span {{
        color: {hero_highlight};
        text-shadow: 0 0 34px #8b5cf655;
    }}

    .hero-subheading {{
        color: {text};
        font-size: clamp(17px, 2.2vw, 21px);
        font-weight: 650;
        margin: 0 auto 11px;
        animation: hero-fade-up 700ms 360ms both;
    }}

    .hero-panel p {{
        color: {muted};
        font-size: 16px;
        line-height: 1.65;
        margin: 0 auto;
        max-width: 650px;
        animation: hero-fade-up 700ms 470ms both;
    }}

    .hero-tagline {{
        color: {hero_tagline};
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 0.5px;
        margin-top: 4px;
        text-align: center;
        animation: hero-fade-up 700ms 580ms both;
    }}

    .hero-credit {{
        color: {muted};
        font-size: 11px;
        letter-spacing: 0.4px;
        margin-top: -12px;
        text-align: center;
        animation: hero-fade-up 700ms 680ms both;
    }}

    #workspace,
    #auto-rag,
    #ask-documents,
    #cost-analytics {{
        scroll-margin-top: 1.5rem;
    }}

    .section-link {{
        color: {hero_highlight} !important;
        display: inline-flex;
        font-size: 13px;
        font-weight: 700;
        gap: 7px;
        margin-top: 12px;
        text-decoration: none !important;
        transition: gap 160ms ease;
    }}

    .section-link:hover {{
        gap: 11px;
    }}

    .st-key-explore_retrix button {{
        background: linear-gradient(110deg, #7c3aed, #6366f1);
        border: 1px solid transparent;
        color: #fff;
        font-size: 14px;
        font-weight: 750;
        min-height: 46px;
        box-shadow: 0 7px 24px #7c3aed40;
        transition:
            transform 180ms ease,
            box-shadow 180ms ease,
            background 180ms ease;
        animation: hero-fade-up 700ms 760ms both;
    }}

    .st-key-explore_retrix button:hover {{
        background: linear-gradient(110deg, #6d28d9, #4f46e5);
        box-shadow: 0 10px 32px #7c3aed70;
        transform: translateY(-2px);
    }}

    .st-key-hero_upload_documents button {{
        background: #ffffff0a;
        border: 1px solid #a78bfa70;
        color: {text};
        font-weight: 700;
        min-height: 46px;
        transition:
            transform 180ms ease,
            box-shadow 180ms ease,
            border-color 180ms ease,
            background 180ms ease;
    }}

    .st-key-hero_upload_documents button:hover {{
        background: #8b5cf61a;
        border-color: #a78bfa;
        box-shadow: 0 8px 26px #8b5cf626;
        transform: translateY(-2px);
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
        font-weight: 700;
    }}

    [data-testid="stBaseButton-primary"]:hover {{
        background: #713cc0;
        border-color: #713cc0;
    }}

    @keyframes hero-rise {{
        from {{ opacity: 0; transform: translateY(18px) scale(.99); }}
        to {{ opacity: 1; transform: translateY(0) scale(1); }}
    }}

    @keyframes hero-fade-up {{
        from {{ opacity: 0; transform: translateY(12px); }}
        to {{ opacity: 1; transform: translateY(0); }}
    }}

    @keyframes hero-text-reveal {{
        from {{
            clip-path: inset(0 100% 0 0);
            opacity: .35;
            transform: translateY(8px);
        }}
        to {{
            clip-path: inset(0 0 0 0);
            opacity: 1;
            transform: translateY(0);
        }}
    }}

    @keyframes hero-glow {{
        from {{ transform: translate3d(-2%, -1%, 0) scale(.96); }}
        to {{ transform: translate3d(2%, 1%, 0) scale(1.04); }}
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

    [data-testid="stSidebar"] [data-testid="stBaseButton-secondary"],
    [data-testid="stSidebar"] [data-testid="stBaseButton-primary"] {{
        width: 100%;
        justify-content: flex-start;
        min-height: 40px;
        padding-left: 12px;
        text-align: left;
        font-size: 14px;
    }}

    [data-testid="stSidebar"] [data-testid="stBaseButton-secondary"] {{
        background: transparent;
        border-color: transparent;
        color: {text};
        font-weight: 500;
    }}

    [data-testid="stSidebar"] [data-testid="stBaseButton-secondary"]:hover {{
        background: {accent_soft};
        border-color: transparent;
    }}

    [data-testid="stSidebar"] [data-testid="stBaseButton-primary"] {{
        background: {"#242b36" if dark_mode else "#e9edf5"};
        border-color: transparent;
        color: {text};
        font-weight: 700;
        box-shadow: none;
    }}

    footer {{
        visibility: hidden;
    }}

    @media (max-width: 700px) {{
        [data-testid="stMainBlockContainer"] {{
            padding-left: 1rem;
            padding-right: 1rem;
        }}

        .hero-panel {{
            padding: 0;
        }}

        .st-key-hero_landing {{
            min-height: max(560px, calc(100svh - 155px));
            padding: 34px 18px 28px;
            border-radius: 18px;
        }}

        .st-key-hero_landing [data-testid="stHorizontalBlock"] {{
            gap: 0.5rem;
        }}

        .hero-panel h1 {{
            font-size: clamp(30px, 8vw, 40px);
            letter-spacing: -1.2px;
        }}

        .hero-tagline {{
            font-size: 11px;
            line-height: 1.8;
        }}

        .st-key-explore_retrix button,
        .st-key-hero_upload_documents button {{
            font-size: 12px;
            padding-left: 8px;
            padding-right: 8px;
        }}

        .section-heading {{
            font-size: 21px;
        }}
    }}

    @media (prefers-reduced-motion: reduce) {{
        *,
        *::before,
        *::after {{
            animation-duration: 0.01ms !important;
            animation-iteration-count: 1 !important;
            scroll-behavior: auto !important;
            transition-duration: 0.01ms !important;
        }}
    }}
    </style>
    """
