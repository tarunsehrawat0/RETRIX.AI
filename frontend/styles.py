"""Dashboard theme styles."""


def load_css(dark_mode=False):
    """Return dashboard styles for the selected color theme."""
    if dark_mode:
        background = "#000000"
        surface = "#111111"
        text = "#f5f5f5"
        muted = "#b3b3b3"
        border = "#333333"
        accent_soft = "#1a1a1a"
        accent = "#d8ccff"
    else:
        background = "#f5f4ee"
        surface = "#ffffff"
        text = "#10292d"
        muted = "#66726f"
        border = "#e2e0d6"
        accent_soft = "#f0efe8"
        accent = "#8c7b33"

    sidebar_background = "#080808" if dark_mode else "#10383c"
    sidebar_border = "#292929" if dark_mode else "#285057"
    sidebar_text = "#eef2ec"
    sidebar_muted = "#aaaaaa" if dark_mode else "#a2b8b2"
    sidebar_active = "#1a1a1a" if dark_mode else "#0c2f35"

    hero_background = background if dark_mode else "#f5f4ee"
    hero_ink = text if dark_mode else "#10292d"
    hero_muted = muted if dark_mode else "#66726f"
    hero_accent = accent if dark_mode else "#8c7b33"
    hero_lilac = "#65589b" if dark_mode else "#cdc8f6"
    preview_topbar = "#171717" if dark_mode else "#fbfbf8"
    preview_border = border if dark_mode else "#e2e0d6"
    preview_text = text if dark_mode else "#10292d"
    preview_muted = muted if dark_mode else "#66726f"
    preview_surface = surface if dark_mode else "#fbfbf8"

    return f"""
    <style>
    :root {{
        color-scheme: {"dark" if dark_mode else "light"};
        --primary-color: #0f3238;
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

    [data-testid="stMain"] {{
        color: {text};
        color-scheme: {"dark" if dark_mode else "light"};
    }}

    [data-testid="stMain"] [data-testid="stWidgetLabel"],
    [data-testid="stMain"] [data-testid="stWidgetLabel"] *,
    [data-testid="stMain"] [data-testid="stFileUploader"] label,
    [data-testid="stMain"] [data-testid="stCheckbox"] label {{
        color: {text} !important;
    }}

    [data-testid="stMain"] [data-testid="stBaseButton-primary"],
    [data-testid="stMain"] [data-testid="stBaseButton-primaryFormSubmit"] {{
        background: #0f3238 !important;
        border-color: #0f3238 !important;
        color: #ffffff !important;
    }}

    [data-testid="stMain"] [data-testid="stBaseButton-primary"]:hover,
    [data-testid="stMain"] [data-testid="stBaseButton-primaryFormSubmit"]:hover {{
        background: #17464d !important;
        border-color: #17464d !important;
    }}

    [data-testid="stMain"] [data-testid="stFileUploader"] [role="presentation"] {{
        background: {surface} !important;
        border: 1px dashed {border} !important;
        color: {text} !important;
    }}

    [data-testid="stMain"] [data-testid="stFileUploader"] [role="presentation"] span {{
        color: {muted} !important;
    }}

    [data-testid="stMain"] [data-testid="stFileUploader"] [role="presentation"] button {{
        background: #0f3238 !important;
        border-color: #0f3238 !important;
        color: #ffffff !important;
    }}

    [data-testid="stMain"] [data-testid="stFileUploader"] [role="presentation"] button * {{
        color: #ffffff !important;
    }}

    [data-testid="stMain"] [data-testid="stMultiSelect"] [role="group"],
    [data-testid="stMain"] [data-testid="stSelectbox"] [role="group"] {{
        background: {surface} !important;
        border: 1px solid {border} !important;
        border-radius: 9px;
        color: {text} !important;
    }}

    [data-testid="stMain"] [data-testid="stMultiSelect"] [role="group"]:focus-within,
    [data-testid="stMain"] [data-testid="stSelectbox"] [role="group"]:focus-within {{
        border-color: #0f3238 !important;
        box-shadow: 0 0 0 1px #0f3238;
    }}

    [data-testid="stMain"] [data-testid="stMultiSelect"] [role="combobox"],
    [data-testid="stMain"] [data-testid="stSelectbox"] [role="combobox"] {{
        color: {text} !important;
        caret-color: {text};
    }}

    [data-testid="stMain"] [data-testid="stMultiSelect"] [data-tag] {{
        background: #0f3238 !important;
        color: #ffffff !important;
        border-radius: 6px;
    }}

    [data-testid="stMain"] [data-testid="stMultiSelect"] [data-tag] *,
    [data-testid="stMain"] [data-testid="stMultiSelect"] [data-tag] button {{
        color: #ffffff !important;
    }}

    [role="listbox"] {{
        background: {surface} !important;
        color: {text} !important;
        border: 1px solid {border} !important;
    }}

    [role="option"] {{
        color: {text} !important;
    }}

    section[data-testid="stSidebar"][data-collapsed="false"] {{
        display: block !important;
        min-width: 260px;
        background: {sidebar_background};
        border-right: 1px solid {sidebar_border};
    }}

    [data-testid="stSidebar"] > div:first-child {{
        background: {sidebar_background};
    }}

    [data-testid="stSidebarContent"] {{
        padding-top: 1.2rem;
        background: {sidebar_background};
    }}

    [data-testid="stVerticalBlockBorderWrapper"] {{
        background: {surface};
        border-color: {border};
        border-radius: 17px;
        box-shadow: 0 4px 18px #10292d0a;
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
        border-radius: 14px;
        background: #0c2f35;
        color: #ffffff;
        font-size: 23px;
        font-weight: 800;
        box-shadow: 0 6px 18px #0f32382b;
    }}

    .sidebar-title {{
        color: {sidebar_text};
        font-size: 15px;
        font-weight: 800;
        letter-spacing: 0.3px;
    }}

    .sidebar-subtitle {{
        color: {sidebar_muted};
        font-size: 12px;
        margin-top: 2px;
    }}

    .sidebar-section-label {{
        color: {sidebar_muted};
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
        min-height: 0;
        overflow: hidden;
        padding: clamp(42px, 7vh, 78px) clamp(18px, 5vw, 64px) 40px;
        border: 0;
        border-radius: 22px;
        background: {hero_background};
        box-shadow: 0 16px 54px #10292d0b;
        animation: hero-rise 800ms cubic-bezier(.2,.8,.2,1) both;
    }}

    .st-key-hero_landing > [data-testid="stElementContainer"] {{
        width: 100%;
    }}

    .st-key-hero_landing::before {{
        position: absolute;
        z-index: -1;
        inset: 0;
        background:
            radial-gradient(ellipse at 12% 4%, #cdc8f640 0, transparent 26%),
            radial-gradient(ellipse at 92% 18%, #f2c4b433 0, transparent 22%);
        content: "";
        pointer-events: none;
    }}

    .st-key-hero_landing [data-testid="stHorizontalBlock"] {{
        max-width: 460px;
        width: 100%;
        margin: 0 auto;
        gap: 12px;
    }}

    .hero-panel {{
        position: relative;
        text-align: center;
        width: 100%;
        margin: 0 auto;
    }}

    .hero-eyebrow {{
        color: {hero_accent};
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 2.2px;
        margin-bottom: 19px;
        animation: hero-fade-up 650ms 100ms both;
    }}

    .hero-panel h1 {{
        color: {hero_ink};
        font-family: Georgia, "Times New Roman", serif;
        font-size: clamp(42px, 6vw, 76px);
        font-weight: 500;
        letter-spacing: -2.7px;
        line-height: 0.99;
        margin: 0 auto 22px;
        animation: hero-fade-up 850ms 220ms both;
    }}

    .hero-panel h1 span {{
        color: {hero_accent};
        font-style: italic;
    }}

    .hero-subheading {{
        color: {hero_ink};
        font-size: clamp(16px, 2vw, 19px);
        font-weight: 650;
        margin: 0 auto 10px;
        animation: hero-fade-up 700ms 360ms both;
    }}

    .hero-panel p {{
        color: {hero_muted};
        font-size: 15px;
        line-height: 1.7;
        margin: 0 auto;
        max-width: 650px;
        animation: hero-fade-up 700ms 470ms both;
    }}

    .hero-tagline {{
        color: {hero_muted};
        font-size: 12px;
        font-weight: 600;
        letter-spacing: 0.5px;
        margin-top: 17px;
        text-align: center;
        animation: hero-fade-up 700ms 580ms both;
    }}

    .hero-preview {{
        position: relative;
        max-width: 850px;
        margin: 34px auto 0;
        overflow: hidden;
        border: 1px solid {preview_border};
        border-radius: 18px;
        background: {surface};
        box-shadow: 0 24px 70px #10292d16, 0 3px 12px #10292d0a;
        animation: hero-fade-up 850ms 400ms both;
        text-align: left;
    }}

    .preview-topbar {{
        display: flex;
        align-items: center;
        gap: 10px;
        min-height: 54px;
        padding: 0 22px;
        border-bottom: 1px solid {preview_border};
        background: {preview_topbar};
    }}

    .preview-brand-mark {{
        display: grid;
        width: 26px;
        height: 26px;
        place-items: center;
        border-radius: 8px;
        background: #0f3238;
        color: #ffffff;
        font-size: 13px;
        font-weight: 800;
    }}

    .preview-brand-name {{
        color: {preview_text};
        font-size: 12px;
        font-weight: 750;
        letter-spacing: 0.1px;
    }}

    .preview-live {{
        display: inline-flex;
        align-items: center;
        gap: 7px;
        margin-left: auto;
        color: {preview_muted};
        font-size: 9px;
        font-weight: 800;
        letter-spacing: 1.2px;
    }}

    .preview-live i {{
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: #2f7d57;
        box-shadow: 0 0 0 3px #2f7d5718;
    }}

    .preview-content {{
        padding: 26px clamp(18px, 4vw, 40px) 28px;
    }}

    .preview-heading-row {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 16px;
        margin-bottom: 21px;
    }}

    .preview-overline {{
        color: {hero_accent};
        font-size: 9px;
        font-weight: 800;
        letter-spacing: 1.35px;
    }}

    .preview-heading {{
        color: {preview_text};
        font-family: Georgia, "Times New Roman", serif;
        font-size: 22px;
        letter-spacing: -0.45px;
        margin-top: 5px;
    }}

    .preview-ready {{
        padding: 7px 10px;
        border: 1px solid {preview_border};
        border-radius: 999px;
        color: {preview_muted};
        font-size: 9px;
        font-weight: 750;
        letter-spacing: 0.7px;
        white-space: nowrap;
    }}

    .preview-metrics {{
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 12px;
        margin-bottom: 25px;
    }}

    .preview-metric {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 12px;
        padding: 15px 17px;
        border: 1px solid {preview_border};
        border-radius: 12px;
        background: {preview_surface};
    }}

    .preview-metric span {{
        color: {preview_muted};
        font-size: 12px;
        font-weight: 550;
    }}

    .preview-metric strong {{
        color: {preview_text};
        font-family: Georgia, "Times New Roman", serif;
        font-size: 27px;
        font-weight: 500;
        line-height: 1;
    }}

    #workspace,
    #auto-rag,
    #ask-documents,
    #cost-analytics {{
        scroll-margin-top: 1.5rem;
    }}

    .section-link {{
        color: {accent} !important;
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
        background: #0f3238;
        border: 1px solid #0f3238;
        color: #ffffff;
        font-size: 14px;
        font-weight: 750;
        min-height: 46px;
        box-shadow: 0 7px 24px #0f32382e;
        transition:
            transform 180ms ease,
            box-shadow 180ms ease,
            background 180ms ease;
        animation: hero-fade-up 700ms 760ms both;
    }}

    .st-key-explore_retrix button:hover {{
        background: #17464b;
        border-color: #17464b;
        box-shadow: 0 10px 32px #0f32383b;
        transform: translateY(-2px);
    }}

    .st-key-hero_upload_documents button {{
        background: {hero_lilac};
        border: 1px solid {hero_lilac};
        color: #1e1a44;
        font-weight: 700;
        min-height: 46px;
        transition:
            transform 180ms ease,
            box-shadow 180ms ease,
            border-color 180ms ease,
            background 180ms ease;
    }}

    .st-key-hero_upload_documents button:hover {{
        background: #beb8ef;
        border-color: #beb8ef;
        box-shadow: 0 8px 26px #cdc8f644;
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
        background: #0f3238;
        border-color: #0f3238;
        color: #ffffff;
        font-weight: 700;
    }}

    [data-testid="stBaseButton-primary"]:hover {{
        background: #17464b;
        border-color: #17464b;
        color: #ffffff;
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
        border-color: #0f3238;
        box-shadow: 0 0 0 1px #0f3238;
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

    [data-testid="stDataFrame"] [data-testid="stDataFrameResizable"] {{
        border-color: {border} !important;
    }}

    [data-testid="stDataFrame"] .stDataFrameGlideDataEditor {{
        color-scheme: {"dark" if dark_mode else "light"};
        --gdg-accent-color: #0f3238 !important;
        --gdg-accent-fg: #ffffff !important;
        --gdg-accent-light: #0f32381a !important;
        --gdg-text-dark: {text} !important;
        --gdg-text-medium: {muted} !important;
        --gdg-text-light: {muted} !important;
        --gdg-text-bubble: {text} !important;
        --gdg-bg-icon-header: {muted} !important;
        --gdg-fg-icon-header: {text} !important;
        --gdg-text-header: {muted} !important;
        --gdg-text-group-header: {muted} !important;
        --gdg-bg-group-header: {accent_soft} !important;
        --gdg-bg-group-header-hovered: {border} !important;
        --gdg-text-header-selected: {text} !important;
        --gdg-bg-cell: {surface} !important;
        --gdg-bg-cell-medium: {surface} !important;
        --gdg-bg-header: {accent_soft} !important;
        --gdg-bg-header-has-focus: {border} !important;
        --gdg-bg-header-hovered: {border} !important;
        --gdg-bg-bubble: {accent_soft} !important;
        --gdg-bg-bubble-selected: {border} !important;
        --gdg-border-color: {border} !important;
        --gdg-horizontal-border-color: {border} !important;
        --gdg-drilldown-border: {border} !important;
        --gdg-link-color: #0f3238 !important;
        --gdg-resize-indicator-color: #0f3238 !important;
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
        color: {sidebar_text};
        font-weight: 500;
    }}

    [data-testid="stSidebar"] [data-testid="stBaseButton-secondary"]:hover {{
        background: {sidebar_active};
        border-color: transparent;
        color: #ffffff;
    }}

    [data-testid="stSidebar"] [data-testid="stBaseButton-primary"] {{
        background: {sidebar_active};
        border-color: {sidebar_active};
        color: #ffffff;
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
            padding: 38px 16px 26px;
            border-radius: 17px;
        }}

        .st-key-hero_landing [data-testid="stHorizontalBlock"] {{
            gap: 0.5rem;
        }}

        .hero-panel h1 {{
            font-size: clamp(42px, 11vw, 60px);
            letter-spacing: -1.8px;
        }}

        .hero-panel p {{
            font-size: 13px;
        }}

        .hero-tagline {{
            font-size: 11px;
            line-height: 1.8;
        }}

        .hero-preview {{
            margin-top: 27px;
            border-radius: 14px;
        }}

        .preview-topbar {{
            min-height: 48px;
            padding: 0 14px;
        }}

        .preview-content {{
            padding: 20px 14px;
        }}

        .preview-metrics {{
            gap: 8px;
        }}

        .preview-metric {{
            align-items: flex-start;
            flex-direction: column-reverse;
            gap: 7px;
            padding: 12px;
        }}

        .preview-metric span {{
            font-size: 10px;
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
