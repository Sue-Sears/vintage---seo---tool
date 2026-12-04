kpython


import streamlit as st
from openai import OpenAI

# Page setup
st.set_page_config(page_title="Vintage E-Commerce SEO Generator", page_icon="🧥", layout="centered")

st.title("🧥 Vintage E-Commerce SEO Generator")
st.write("Turn quick item notes into high-converting listings for Etsy, Depop, eBay, and Poshmark.")

# Initialize OpenAI client using Streamlit Secrets
if "OPENAI_API_KEY" not in st.secrets:
    st.error("Missing API Key! Add OPENAI_API_KEY to your Streamlit App Secrets.")
    st.stop()

client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

# User Inputs
with st.form("listing_form"):
    item_name = st.text_input("Item Name & Brand", placeholder="e.g., 1990s Carhartt Detroit Jacket J01")
    era = st.selectbox("Era / Decade", ["1950s or earlier", "1960s", "1970s", "1980s", "1990s", "Y2K (2000s)", "Modern Vintage"])
    platform = st.selectbox("Target Marketplace", ["Etsy", "Depop", "eBay", "Poshmark", "Shopify / General"])
    condition = st.text_input("Condition & Flaws", placeholder="e.g., Distressed fade, minor cuff wear, broken-in canvas")
    details = st.text_area("Key Details, Materials & Measurements", placeholder="e.g., 100% cotton duck canvas, blanket lined, made in USA, Pit-to-pit: 24 in, Length: 26 in")
    
    submitted = st.form_submit_button("Generate SEO Listing ✨")

# Generate Output
if submitted:
    if not item_name or not details:
        st.warning("Please enter at least the Item Name and Key Details.")
    else:
        with st.spinner("Crafting your vintage listing..."):
            prompt = f"""
            You are an expert vintage clothing and collectibles copywriter specializing in {platform} SEO.
            Write a high-converting product listing for the following item:
            - Item: {item_name}
            - Era: {era}
            - Condition: {condition}
            - Details & Measurements: {details}

            Provide the output in three clear sections:
            1. **SEO-Optimized Title** (Tailored to {platform} character limits and high-intent buyer search terms)
            2. **Product Description** (Engaging storytelling highlighting the era/aesthetic, followed by clean bullet points for condition, fabric/material, and measurements)
            3. **13 High-Traffic SEO Tags** (Comma-separated keywords and long-tail phrases buyers actually search)
            """
            try:
                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "system", "content": "You are an expert e-commerce SEO copywriter for vintage sellers."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.7
                )
                result = response.choices[0].message.content
                st.success("Listing generated!")
                st.markdown(result)
            except Exception as e:
         
                st.error(f"Error generating listing: {e}")
                
