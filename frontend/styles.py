"""Dashboard theme styles."""


def load_css(dark_mode=False):
    """Return dashboard styles for the selected color theme."""
    if dark_mode:
        background = "#0d0d0d"
        surface = "#171717"
        text = "#f4f1df"
        muted = "#a9a69a"
        border = "#34332d"
        accent_soft = "#29260f"
        hero_background = "#f6d400"
        hero_highlight = "#0d0d0d"
        hero_tagline = "#0d0d0d"
        hero_ink = "#0d0d0d"
        accent = "#f6d400"
    else:
        background = "#f6d400"
        surface = "#ffe978"
        text = "#0d0d0d"
        muted = "#4d4617"
        border = "#d4b900"
        accent_soft = "#fff19b"
        hero_background = "#0d0d0d"
        hero_highlight = "#f6d400"
        hero_tagline = "#f6d400"
        hero_ink = "#f6d400"
        accent = "#0d0d0d"

    return f"""
    <style>
    :root {{
        color-scheme: {"dark" if dark_mode else "light"};
        --primary-color: #f6d400;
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
        background: #f6d400;
        color: #0d0d0d;
        font-size: 23px;
        font-weight: 800;
        box-shadow: 0 6px 18px #0d0d0d24;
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
        color: {accent};
    }}

    .st-key-hero_landing {{
        position: relative;
        isolation: isolate;
        display: flex;
        flex-direction: column;
        justify-content: center;
        box-sizing: border-box;
        min-height: max(620px, calc(100svh - 130px));
        overflow: hidden;
        padding: 44px 38px 32px;
        border: 0;
        border-radius: 4px;
        background: {hero_background};
        box-shadow: none;
        animation: hero-rise 800ms cubic-bezier(.2,.8,.2,1) both;
    }}

    .st-key-hero_landing > div[data-testid="stVerticalBlock"] {{
        justify-content: center;
        gap: 1rem;
    }}

    .st-key-hero_landing::before {{
        position: absolute;
        z-index: -1;
        inset: -12%;
        border-radius: 46% 54% 60% 40% / 48% 42% 58% 52%;
        background:
            radial-gradient(ellipse at 12% 12%, {hero_ink} 0 8%, transparent 8.5%),
            radial-gradient(ellipse at 95% 12%, {hero_ink} 0 4%, transparent 4.5%),
            radial-gradient(ellipse at 108% 108%, {hero_ink} 0 9%, transparent 9.5%),
            radial-gradient(ellipse at 12% 88%, {hero_ink} 0 7%, transparent 7.5%);
        content: "";
        filter: blur(1px);
        animation: ink-drift 16s ease-in-out infinite alternate;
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
        color: {hero_ink};
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 2px;
        margin-bottom: 14px;
        animation: hero-fade-up 650ms 100ms both;
    }}

    .hero-wordmark {{
        display: flex;
        justify-content: center;
        align-items: baseline;
        gap: 0.04em;
        margin: 0 auto 22px;
        color: {hero_ink};
        font-size: clamp(68px, 13vw, 178px);
        font-weight: 850;
        letter-spacing: -0.085em;
        line-height: 0.8;
        animation: hero-text-reveal 1000ms 100ms cubic-bezier(.2,.7,.2,1) both;
    }}

    .hero-wordmark em {{
        color: {hero_ink};
        font-family: "Brush Script MT", "Segoe Script", cursive;
        font-size: 0.78em;
        font-weight: 700;
        letter-spacing: -0.04em;
        transform: rotate(-8deg) translateY(0.06em);
    }}

    .hero-panel h1 {{
        color: {hero_ink};
        font-size: clamp(22px, 2.8vw, 36px);
        font-weight: 600;
        letter-spacing: -1.5px;
        line-height: 1.08;
        margin: 0 auto 18px;
        text-transform: uppercase;
        animation: hero-fade-up 850ms 220ms both;
    }}

    .hero-panel h1 span {{
        color: {hero_highlight};
        text-shadow: none;
    }}

    .hero-subheading {{
        color: {hero_ink};
        font-size: clamp(17px, 2.2vw, 21px);
        font-weight: 650;
        margin: 0 auto 11px;
        animation: hero-fade-up 700ms 360ms both;
    }}

    .hero-panel p {{
        color: {hero_ink};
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
        margin-top: 12px;
        text-align: center;
        animation: hero-fade-up 700ms 580ms both;
    }}

    .hero-credit {{
        color: {hero_ink};
        opacity: 0.62;
        font-size: 11px;
        letter-spacing: 0.4px;
        margin-top: 4px;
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
        background: {hero_ink};
        border: 1px solid transparent;
        color: {hero_background};
        font-size: 14px;
        font-weight: 750;
        min-height: 46px;
        box-shadow: 0 7px 24px #0d0d0d2e;
        transition:
            transform 180ms ease,
            box-shadow 180ms ease,
            background 180ms ease;
        animation: hero-fade-up 700ms 760ms both;
    }}

    .st-key-explore_retrix button:hover {{
        background: {hero_highlight};
        box-shadow: 0 10px 32px #0d0d0d45;
        transform: translateY(-2px);
    }}

    .st-key-hero_upload_documents button {{
        background: transparent;
        border: 1px solid {hero_ink}80;
        color: {hero_ink};
        font-weight: 700;
        min-height: 46px;
        transition:
            transform 180ms ease,
            box-shadow 180ms ease,
            border-color 180ms ease,
            background 180ms ease;
    }}

    .st-key-hero_upload_documents button:hover {{
        background: {hero_ink}12;
        border-color: {hero_ink};
        box-shadow: 0 8px 26px {hero_ink}20;
        transform: translateY(-2px);
    }}

    .section-kicker {{
        color: {accent};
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
        color: {accent};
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
        background: #0d0d0d;
        border-color: #0d0d0d;
        color: #f6d400;
        font-weight: 700;
    }}

    [data-testid="stBaseButton-primary"]:hover {{
        background: #29260f;
        border-color: #29260f;
        color: #f6d400;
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

    @keyframes ink-drift {{
        from {{ transform: rotate(-4deg) scale(.98); }}
        to {{ transform: rotate(4deg) scale(1.05); }}
    }}

    [data-testid="stSelectbox"] [data-baseweb="select"] > div {{
        background: {surface};
        border-color: {border};
    }}

    .ask-kicker {{
        margin-top: 23px;
    }}

    .ask-heading {{
        color: {accent};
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
        border-color: {accent};
        box-shadow: 0 0 0 1px {accent};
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

    @media (prefers-reduced-motion: reduce) {{
        *,
        *::before,
        *::after {{
            scroll-behavior: auto !important;
            animation-duration: 0.01ms !important;
            animation-iteration-count: 1 !important;
            transition-duration: 0.01ms !important;
        }}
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
        background: #0d0d0d;
        border-color: #0d0d0d;
        color: #f6d400;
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

        .hero-wordmark {{
            font-size: clamp(44px, 14vw, 84px);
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
