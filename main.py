import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(
    page_title="AI Website Generator",
    page_icon="🌐",
    layout="wide"
)

st.title("AI Website Generator")
st.subheader("Build Websites Instantly With AI")

st.divider()

with st.form("website_form"):

    col1, col2 = st.columns(2)

    with col1:

        purpose = st.selectbox(
            "Website Purpose",
            [
                "Portfolio",
                "Business Website",
                "Startup Landing Page",
                "Blog",
                "E-commerce",
                "Personal Website",
                "SaaS Product Page",
            ],
        )

        website_name = st.text_input("Website / Business Name")

        description = st.text_area(
            "Website Description",
            placeholder="Describe what the website is about..."
        )

        audience = st.text_input(
            "Target Audience",
            placeholder="Students, Developers, Small Businesses..."
        )

    with col2:

        design_style = st.selectbox(
            "Design Style",
            ["Modern", "Minimal", "Corporate", "Creative", "Dark Theme"],
        )

        primary_color = st.text_input(
            "Primary Color",
            value="#2563eb"
        )

        pages = st.multiselect(
            "Pages Required",
            ["Home", "About", "Services", "Pricing", "Blog", "Contact"],
            default=["Home", "About", "Contact"]
        )

        features = st.multiselect(
            "Features",
            [
                "Contact Form",
                "Blog Section",
                "Pricing Table",
                "Newsletter",
                "Chatbot",
                "Login/Signup",
            ],
        )

    generate = st.form_submit_button("Generate Website")


def build_prompt():

    style_map = {
        "Modern": "clean lines, bold typography, vibrant gradients, glassmorphism cards with backdrop-filter blur, smooth hover transitions",
        "Minimal": "lots of whitespace, thin fonts, monochrome palette with one accent color, no decorative elements",
        "Corporate": "professional navy/gray tones, structured grid layout, trust-building icons, formal typography",
        "Creative": "asymmetric layouts, bold color blocks, large expressive typography, playful animations",
        "Dark Theme": "dark #0f0f0f background, neon accent glows, frosted glass cards, high contrast text",
    }

    style_desc = style_map.get(design_style, "modern and clean")

    prompt = f"""
You are a world-class frontend developer and UI/UX designer. Your websites are indistinguishable from those built by top agencies.

Generate a COMPLETE, PRODUCTION-READY website in a SINGLE HTML file.

--- DESIGN SYSTEM ---
Style: {design_style} — {style_desc}
Primary Color: {primary_color}
Font: Import from Google Fonts — use a premium pairing (e.g. 'Inter' for body, 'Syne' or 'Playfair Display' for headings)
Spacing: Use generous padding (80px–120px sections), never cramped
Border Radius: 12px–20px on cards and buttons
Shadows: Layered box-shadows for depth (e.g. 0 4px 6px rgba(0,0,0,0.05), 0 20px 40px rgba(0,0,0,0.1))
Animations: Subtle fade-in on scroll using IntersectionObserver, smooth hover effects (transform: translateY(-4px))

--- CSS REQUIREMENTS ---
- All CSS must be inside a <style> tag in the <head> — NO external stylesheets, NO .css files
- Use CSS custom properties (variables) for colors and spacing
- Fully responsive with CSS Grid and Flexbox
- Mobile-first breakpoints at 768px and 1024px
- Smooth scrolling: html {{ scroll-behavior: smooth }}
- Navbar: sticky, with backdrop-filter blur on scroll, logo on left, nav links on right
- Buttons: gradient background, border-radius 50px, padding 14px 32px, hover lift effect
- Hero: full viewport height, centered content, gradient or image overlay background
- Cards: white/semi-transparent background, border-radius 16px, hover shadow lift
- Footer: dark background, multi-column grid layout

--- CONTENT REQUIREMENTS ---
Website Name: {website_name}
Purpose: {purpose}
Description: {description}
Target Audience: {audience}
Pages: {', '.join(pages)}
Features: {', '.join(features) if features else 'None'}

Include ALL of these sections with REAL placeholder content (not lorem ipsum):
1. Sticky Navbar — text logo, nav links, CTA button
2. Hero — bold headline, subheadline, two CTA buttons, subtle background gradient
3. Features/Services — 3–6 icon cards in a grid
4. About — two-column layout with text and a styled visual block
5. Testimonials — 3 cards with avatar initials, name, role, quote
6. {'Pricing table with 3 tiers (Free, Pro, Enterprise) with feature lists' if 'Pricing Table' in features else 'Stats/Numbers section with 4 key metrics'}
7. Contact — styled form with name, email, message fields and submit button
8. Footer — logo, tagline, 3-column links, copyright

--- JAVASCRIPT ---
- All JS must be inside a <script> tag at the bottom of <body> — NO external .js files, NO src attributes on script tags
- Navbar background change on scroll
- Smooth IntersectionObserver fade-in for sections
- Mobile hamburger menu toggle
- Form submission feedback (show success message)

Return ONLY the raw HTML. No markdown. No explanations. No code fences.
Everything (HTML + CSS + JS) must be in ONE single .html file with no external dependencies except Google Fonts.
"""

    return prompt


def generate_website(prompt):

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role": "system",
                "content": "You generate modern production-ready websites."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.7,
        max_tokens=8000
    )

    html = response.choices[0].message.content

    html = html.replace("```html", "")
    html = html.replace("```", "")

    return html


if generate:

    if website_name == "":
        st.warning("Please enter a website name.")
        st.stop()

    prompt = build_prompt()

    with st.spinner("Generating Website with AI..."):

        html_output = generate_website(prompt)

    st.success("Website Generated Successfully!")

    st.subheader("Website Preview")

    st.components.v1.html(
        html_output,
        height=750,
        scrolling=True
    )

    st.subheader("Generated HTML Code")

    st.code(html_output, language="html")

    st.download_button(
        label="Download HTML File",
        data=html_output,
        file_name="index.html",
        mime="text/html",
    )