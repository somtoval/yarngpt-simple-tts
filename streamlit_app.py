# import streamlit as st
# import requests
# import os
# import tempfile
# import base64
# import time
# from pathlib import Path

# # Page configuration
# st.set_page_config(
#     page_title="YarnGPT TTS Studio",
#     page_icon="🎤",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # Custom CSS for better UI
# st.markdown("""
# <style>
#     .main-header {
#         font-size: 2.5rem;
#         color: #FF4B4B;
#         text-align: center;
#         margin-bottom: 1rem;
#     }
#     .sub-header {
#         font-size: 1.2rem;
#         color: #666;
#         text-align: center;
#         margin-bottom: 2rem;
#     }
#     .success-box {
#         padding: 1rem;
#         border-radius: 0.5rem;
#         background-color: #d4edda;
#         border: 1px solid #c3e6cb;
#         margin: 1rem 0;
#     }
#     .error-box {
#         padding: 1rem;
#         border-radius: 0.5rem;
#         background-color: #f8d7da;
#         border: 1px solid #f5c6cb;
#         margin: 1rem 0;
#     }
#     .audio-player {
#         width: 100%;
#         margin: 1rem 0;
#     }
# </style>
# """, unsafe_allow_html=True)

# # Title
# st.markdown('<h1 class="main-header">🎤 YarnGPT Text-to-Speech Studio</h1>', unsafe_allow_html=True)
# st.markdown('<p class="sub-header">Convert text to natural-sounding audio with Nigerian voice options</p>', unsafe_allow_html=True)

# # API Configuration (use secrets in production!)
# API_KEY = st.secrets.get("YARN_GPT_API_KEY", os.getenv("YARN_GPT_API_KEY", "sk_live_ibFUm-E2WMbEWnRBpGVU99sNNts-przrIDvzCkY20Gs"))
# API_URL = "https://yarngpt.ai/api/v1/tts"

# # Sidebar for settings
# with st.sidebar:
#     st.header("⚙️ Settings")
    
#     # Voice selection
#     voice_options = {
#         "Idera": "Melodic, gentle",
#         "Emma": "Authoritative, deep",
#         "Zainab": "Soothing, gentle", 
#         "Osagie": "Smooth, calm",
#         "Wura": "Young, sweet",
#         "Jude": "Warm, confident",
#         "Chinenye": "Engaging, warm",
#         "Tayo": "Upbeat, energetic",
#         "Regina": "Mature, warm",
#         "Femi": "Rich, reassuring",
#         "Adaora": "Warm, Engaging",
#         "Umar": "Calm, smooth",
#         "Mary": "Energetic, youthful",
#         "Nonso": "Bold, resonant",
#         "Remi": "Melodious, warm",
#         "Adam": "Deep, Clear"
#     }
    
#     selected_voice = st.selectbox(
#         "🎵 Select Voice",
#         options=list(voice_options.keys()),
#         format_func=lambda x: f"{x} - {voice_options[x]}"
#     )
    
#     # Response format
#     response_format = st.selectbox(
#         "📁 Output Format",
#         options=["mp3", "wav"],
#         index=0
#     )
    
#     st.markdown("---")
    
#     # Example texts with proper diacritics
#     st.subheader("🇳🇬 Language Examples")
    
#     language_examples = {
#         "Yoruba": "Ólajide sọ pé ó yẹ kí ìjọba tètè dá sí àtúnṣe àwọn òòfísì náà kó tó pẹ́ ju kí ìjàmbá má baà wáyé sí àwọn tó ń ṣiṣẹ́ nínú rẹ̀.",
#         "Igbo": "Nke a bụ ihe atụ nke ederede Igbo nwere akara ụda olu ziri ezi.",
#         "Hausa": "Wannan misali ne na rubutun Hausa tare da alamomin sauti daidai.",
#         "English": "This is an example of English text for conversion."
#     }
    
#     selected_lang = st.selectbox("Try example:", list(language_examples.keys()))
    
#     if st.button("📝 Load Example"):
#         st.session_state.example_text = language_examples[selected_lang]
    
#     st.markdown("---")
#     st.subheader("🤖 Aisha Response Simulator")
    
#     aisha_responses = [
#         "Da alama za a yi amfani da wannan fasahar a nan gaba.",
#         "Ina ganin wannan zai iya zama mai amfani ga mutane da yawa.",
#         "Bari in taimaka maka da wannan aiki na gaba.",
#         "Na gode da tambayarka, zan yi ƙoƙarin ba da amsa mai kyau.",
#         "Wannan batu ne mai mahimmanci da ya kamata a yi la'akari da shi."
#     ]
    
#     if st.button("Generate Aisha Response"):
#         import random
#         st.session_state.example_text = random.choice(aisha_responses)
    
#     st.markdown("---")
#     st.caption(f"Voice selected: **{selected_voice}**")
#     st.caption(f"API Status: {'✅ Configured' if API_KEY else '❌ Not Configured'}")

# # Main content area
# col1, col2 = st.columns([2, 1])

# with col1:
#     # Text input
#     st.subheader("✍️ Enter Text")
    
#     text_input = st.text_area(
#         "Type or paste your text here:",
#         height=200,
#         placeholder="Enter the text you want to convert to speech...",
#         value=st.session_state.get("example_text", "")
#     )
    
#     # Character count
#     if text_input:
#         char_count = len(text_input)
#         st.caption(f"Characters: {char_count} (Max recommended: 5000)")
    
#     # Generate button
#     col1a, col1b, col1c = st.columns([1, 2, 1])
#     with col1b:
#         generate_btn = st.button(
#             "🎵 Generate Audio",
#             type="primary",
#             use_container_width=True,
#             disabled=not text_input.strip()
#         )

# with col2:
#     st.subheader("📋 Quick Templates")
    
#     templates = {
#         "Welcome Message": "Welcome to our platform. We're glad to have you here.",
#         "Customer Service": "Thank you for contacting us. How may I assist you today?",
#         "News Broadcast": "Breaking news: Important developments in the technology sector.",
#         "Educational": "Today we will learn about the importance of proper pronunciation.",
#         "Marketing": "Discover our new product that will revolutionize your daily routine."
#     }
    
#     for template_name, template_text in templates.items():
#         if st.button(f"📄 {template_name}", use_container_width=True):
#             st.session_state.example_text = template_text
#             st.rerun()

# # Processing section
# if generate_btn and text_input.strip():
#     with st.spinner("Generating audio... This may take a few moments"):
#         try:
#             start_time = time.time()
            
#             # Prepare the request
#             headers = {
#                 "Authorization": f"Bearer {API_KEY}",
#                 "Content-Type": "application/json"
#             }
            
#             payload = {
#                 "text": text_input,
#                 "voice": selected_voice,
#                 "response_format": response_format
#             }
            
#             # Make the API request
#             response = requests.post(
#                 API_URL,
#                 headers=headers,
#                 json=payload,
#                 timeout=(30, 120)
#             )
            
#             elapsed_time = time.time() - start_time
            
#             if response.status_code == 200:
#                 # Create a temporary file
#                 with tempfile.NamedTemporaryFile(
#                     mode='wb',
#                     suffix=f'.{response_format}',
#                     delete=False
#                 ) as tmp_file:
#                     tmp_file.write(response.content)
#                     tmp_file_path = tmp_file.name
                
#                 # Display success message
#                 st.markdown(f"""
#                 <div class="success-box">
#                     ✅ <b>Success!</b> Audio generated in {elapsed_time:.2f} seconds<br>
#                     📏 Size: {len(response.content):,} bytes<br>
#                     🎵 Voice: {selected_voice}
#                 </div>
#                 """, unsafe_allow_html=True)
                
#                 # Create columns for audio player and download
#                 col_a, col_b = st.columns([3, 1])
                
#                 with col_a:
#                     # Display audio player
#                     st.subheader("🎧 Listen to Audio")
                    
#                     # Convert audio to base64 for embedding
#                     audio_bytes = response.content
#                     audio_base64 = base64.b64encode(audio_bytes).decode()
                    
#                     audio_html = f"""
#                     <audio controls class="audio-player">
#                         <source src="data:audio/{response_format};base64,{audio_base64}" type="audio/{response_format}">
#                         Your browser does not support the audio element.
#                     </audio>
#                     """
#                     st.markdown(audio_html, unsafe_allow_html=True)
                
#                 with col_b:
#                     st.subheader("💾 Download")
#                     # Provide download button
#                     st.download_button(
#                         label="⬇️ Download Audio",
#                         data=response.content,
#                         file_name=f"tts_{selected_voice}_{int(time.time())}.{response_format}",
#                         mime=f"audio/{response_format}",
#                         use_container_width=True
#                     )
                
#                 # Clean up temp file
#                 try:
#                     os.remove(tmp_file_path)
#                 except:
#                     pass
                
#             else:
#                 st.markdown(f"""
#                 <div class="error-box">
#                     ❌ <b>Error {response.status_code}</b><br>
#                     {response.text[:200]}
#                 </div>
#                 """, unsafe_allow_html=True)
                
#         except requests.exceptions.Timeout:
#             st.markdown("""
#             <div class="error-box">
#                 ⏰ <b>Timeout Error</b><br>
#                 The TTS service took too long to respond. Try with shorter text.
#             </div>
#             """, unsafe_allow_html=True)
            
#         except Exception as e:
#             st.markdown(f"""
#             <div class="error-box">
#                 ❌ <b>Error</b><br>
#                 {str(e)}
#             </div>
#             """, unsafe_allow_html=True)

# # Footer
# st.markdown("---")
# col_f1, col_f2, col_f3 = st.columns(3)
# with col_f2:
#     st.caption("🎤 YarnGPT TTS Studio v1.0 | Deploy on [Streamlit Cloud](https://streamlit.io/cloud)")

# # Requirements file (save as requirements.txt)
# requirements = """
# streamlit>=1.28.0
# requests>=2.31.0
# """

# # How to deploy instructions
# with st.expander("🚀 Deployment Instructions"):
#     st.markdown("""
#     ### Deploying on Streamlit Community Cloud
    
#     1. **Create a GitHub repository** with these files:
#        - `app.py` (this file)
#        - `requirements.txt` (dependencies)
#        - `.streamlit/secrets.toml` (for API key)
    
#     2. **Create `requirements.txt`:**
#     ```txt
#     streamlit>=1.28.0
#     requests>=2.31.0
#     ```
    
#     3. **Create `.streamlit/secrets.toml`:**
#     ```toml
#     YARN_GPT_API_KEY = "sk_live_ibFUm-E2WMbEWnRBpGVU99sNNts-przrIDvzCkY20Gs"
#     ```
    
#     4. **Go to [share.streamlit.io](https://share.streamlit.io)** and deploy!
    
#     ### Local Development
#     ```bash
#     # Install dependencies
#     pip install streamlit requests
    
#     # Run locally
#     streamlit run app.py
    
#     # Or with environment variable
#     set YARN_GPT_API_KEY=your_key_here
#     streamlit run app.py
#     ```
#     """)

# # If running as script
# if __name__ == "__main__":
#     # This will run when executed directly
#     pass


import streamlit as st
import requests
import os
import tempfile
import base64
import time

# Page configuration
st.set_page_config(
    page_title="YarnGPT TTS Studio",
    page_icon="🎤",
    layout="wide"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .main-header { font-size: 2.5rem; color: #FF4B4B; text-align: center; }
    .audio-player { width: 100%; margin: 1rem 0; }
    .success-box { padding: 1rem; border-radius: 0.5rem; background-color: #d4edda; }
    .error-box { padding: 1rem; border-radius: 0.5rem; background-color: #f8d7da; }
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<h1 class="main-header">🎤 YarnGPT Text-to-Speech Studio</h1>', unsafe_allow_html=True)

# API Configuration - DIRECT API KEY (no secrets.toml needed for local)
API_KEY = "sk_live_ibFUm-E2WMbEWnRBpGVU99sNNts-przrIDvzCkY20Gs"  # Your actual API key
API_URL = "https://yarngpt.ai/api/v1/tts"

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    
    # Voice selection
    voice_options = {
        "Idera": "Melodic, gentle",
        "Emma": "Authoritative, deep",
        "Zainab": "Soothing, gentle", 
        "Osagie": "Smooth, calm",
        "Wura": "Young, sweet",
        "Jude": "Warm, confident",
        "Chinenye": "Engaging, warm",
        "Tayo": "Upbeat, energetic",
        "Regina": "Mature, warm",
        "Femi": "Rich, reassuring",
        "Adaora": "Warm, Engaging",
        "Umar": "Calm, smooth",
        "Mary": "Energetic, youthful",
        "Nonso": "Bold, resonant",
        "Remi": "Melodious, warm",
        "Adam": "Deep, Clear"
    }
    
    selected_voice = st.selectbox(
        "🎵 Select Voice",
        options=list(voice_options.keys()),
        format_func=lambda x: f"{x} - {voice_options[x]}"
    )
    
    # Language examples
    st.markdown("---")
    st.subheader("🇳🇬 Language Examples")
    
    language_examples = {
        "Yoruba": "Ólajide sọ pé ó yẹ kí ìjọba tètè dá sí àtúnṣe àwọn òòfísì náà kó tó pẹ́ ju kí ìjàmbá má baà wáyé sí àwọn tó ń ṣiṣẹ́ nínú rẹ̀.",
        "Igbo": "Nke a bụ ihe atụ nke ederede Igbo nwere akara ụda olu ziri ezi.",
        "Hausa": "Wannan misali ne na rubutun Hausa tare da alamomin sauti daidai.",
        "English": "Hello, how are you doing today?"
    }
    
    selected_lang = st.selectbox("Try example:", list(language_examples.keys()))
    
    if st.button("📝 Load Example", use_container_width=True):
        st.session_state.example_text = language_examples[selected_lang]
        st.rerun()

# Main content area
st.subheader("✍️ Enter Text")

# Initialize session state for example text
if "example_text" not in st.session_state:
    st.session_state.example_text = ""

text_input = st.text_area(
    "Type or paste your text here:",
    height=150,
    value=st.session_state.example_text,
    placeholder="Enter text to convert to speech..."
)

# Generate button
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    generate_btn = st.button(
        "🎵 Generate Audio",
        type="primary",
        use_container_width=True,
        disabled=not text_input.strip()
    )

# Process when button is clicked
if generate_btn and text_input.strip():
    with st.spinner("🔄 Generating audio... This may take a few seconds"):
        try:
            start_time = time.time()
            
            # Prepare request
            headers = {
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "text": text_input,
                "voice": selected_voice,
                "response_format": "mp3"
            }
            
            # Make API request
            response = requests.post(
                API_URL,
                headers=headers,
                json=payload,
                timeout=30
            )
            
            elapsed_time = time.time() - start_time
            
            if response.status_code == 200:
                # Success!
                st.success(f"✅ Audio generated in {elapsed_time:.1f} seconds!")
                
                # Create columns for audio player and download
                col_a, col_b = st.columns([2, 1])
                
                with col_a:
                    # Display audio player
                    st.subheader("🎧 Listen to Audio")
                    
                    # Convert audio to base64 for embedding
                    audio_bytes = response.content
                    audio_base64 = base64.b64encode(audio_bytes).decode()
                    
                    audio_html = f"""
                    <audio controls class="audio-player">
                        <source src="data:audio/mp3;base64,{audio_base64}" type="audio/mp3">
                        Your browser does not support audio.
                    </audio>
                    """
                    st.markdown(audio_html, unsafe_allow_html=True)
                
                with col_b:
                    st.subheader("💾 Download")
                    # Download button
                    st.download_button(
                        label="⬇️ Download MP3",
                        data=response.content,
                        file_name=f"tts_{selected_voice}_{int(time.time())}.mp3",
                        mime="audio/mp3",
                        use_container_width=True
                    )
                
                # Show stats
                st.info(f"📊 Stats: {len(text_input)} characters | {len(response.content):,} bytes | Voice: {selected_voice}")
                
            else:
                st.error(f"❌ Error {response.status_code}: {response.text[:100]}")
                
        except requests.exceptions.Timeout:
            st.error("⏰ Timeout! The service took too long. Try with shorter text.")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

# Quick templates section
st.markdown("---")
st.subheader("📋 Quick Templates")

templates_col1, templates_col2 = st.columns(2)

with templates_col1:
    if st.button("👋 Welcome Message", use_container_width=True):
        st.session_state.example_text = "Welcome to our platform. We're glad to have you here."
        st.rerun()
    
    if st.button("📰 News Broadcast", use_container_width=True):
        st.session_state.example_text = "Breaking news: Important developments in the technology sector announced today."
        st.rerun()

with templates_col2:
    if st.button("📞 Customer Service", use_container_width=True):
        st.session_state.example_text = "Thank you for contacting us. How may I assist you today?"
        st.rerun()
    
    if st.button("🎓 Educational", use_container_width=True):
        st.session_state.example_text = "Today we will learn about the importance of proper pronunciation in language learning."
        st.rerun()

# Footer
st.markdown("---")
st.caption("🎤 YarnGPT TTS Studio | Ready for deployment on Streamlit Cloud")

# Run instructions
with st.expander("🚀 How to Run"):
    st.markdown("""
    ### Quick Start (No secrets.toml needed)
    
    1. **Save this file as `app.py`**
    
    2. **Install requirements:**
    ```bash
    pip install streamlit requests
    ```
    
    3. **Run the app:**
    ```bash
    streamlit run app.py
    ```
    
    ### For Streamlit Cloud Deployment:
    
    1. **Create `requirements.txt`:**
    ```txt
    streamlit>=1.28.0
    requests>=2.31.0
    ```
    
    2. **Optional: Create `.streamlit/secrets.toml` (for cloud):**
    ```toml
    YARN_GPT_API_KEY = "sk_live_ibFUm-E2WMbEWnRBpGVU99sNNts-przrIDvzCkY20Gs"
    ```
    
    3. **Push to GitHub and deploy on [share.streamlit.io](https://share.streamlit.io)**
    """)