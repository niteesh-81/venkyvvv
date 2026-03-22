import streamlit as st
import persistence as db
import os
import sys

# --- APP LOGIC ---
def main():
    # --- PAGE CONFIG ---
    st.set_page_config(page_title="venkyvvv", page_icon="🔐", layout="wide")

    # --- LOAD CSS ---
    def local_css(file_name):
        if os.path.exists(file_name):
            with open(file_name) as f:
                st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

    local_css("assets/style.css")

    # --- SESSION STATE ---
    if 'logged_in' not in st.session_state:
        st.session_state['logged_in'] = False
    if 'page' not in st.session_state:
        st.session_state['page'] = 'register'

    def register():
        st.title("📝 Create a New Account")
        with st.form("register_form"):
            new_user = st.text_input("Choose Username")
            new_pass = st.text_input("Choose Password", type="password")
            confirm_pass = st.text_input("Confirm Password", type="password")
            reg_submit = st.form_submit_button("Register")
            
            if reg_submit:
                if not new_user or not new_pass:
                    st.error("Please fill in all fields")
                elif new_pass != confirm_pass:
                    st.error("Passwords do not match")
                else:
                    success, message = db.register_user(new_user, new_pass)
                    if success:
                        st.success(message + "! You can now login.")
                        st.session_state['page'] = 'login'
                        st.rerun()
                    else:
                        st.error(message)
        
        if st.button("Already have an account? Login here"):
            st.session_state['page'] = 'login'
            st.rerun()

    def login():
        st.title("🔐 venkyvvv Login")
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submit = st.form_submit_button("Login")
            
            if submit:
                if db.authenticate_user(username, password):
                    st.session_state['logged_in'] = True
                    st.rerun()
                else:
                    st.error("Invalid Username or Password")
        
        if st.button("Don't have an account? Register here"):
            st.session_state['page'] = 'register'
            st.rerun()

    def logout():
        st.session_state['logged_in'] = False
        st.session_state['page'] = 'login'
        st.rerun()

    # --- MAIN APP ---
    if not st.session_state['logged_in']:
        if st.session_state['page'] == 'register':
            register()
        else:
            login()
    else:
        st.sidebar.button("Logout", on_click=logout)
        st.title("🎥 venkyvvv - My Media Library")
        
        # Sidebar for adding new media
        st.sidebar.header("➕ Add New Media")
        with st.sidebar.form("add_media_form", clear_on_submit=True):
            title = st.text_input("Title")
            url = st.text_input("URL (YouTube/Image Link)")
            category = st.selectbox("Category", ["Education", "Recipes", "Travel", "Personal", "Other"])
            media_type = st.radio("Media Type", ["Video", "Image"])
            add_btn = st.form_submit_button("Save to Vault")
            
            if add_btn:
                if title and url:
                    db.add_media(title, url, category, media_type)
                    st.success(f"{media_type} '{title}' saved!")
                else:
                    st.error("Please provide both Title and URL")

        # Search and Filter
        col1, col2 = st.columns([2, 1])
        with col1:
            search_query = st.text_input("🔍 Search Media", placeholder="Enter title...")
        with col2:
            filter_cat = st.multiselect("Filter by Category", ["Education", "Recipes", "Travel", "Personal", "Other"])

        # Load and Display Data
        data = db.load_data()
        
        if filter_cat:
            data = [item for item in data if item['category'] in filter_cat]
        if search_query:
            data = [item for item in data if search_query.lower() in item['title'].lower()]

        if not data:
            st.info("No media found. Use the sidebar to add your first video or image!")
        else:
            # Display in a grid
            cols = st.columns(3)
            for i, item in enumerate(data):
                with cols[i % 3]:
                    st.markdown(f"### {item['title']}")
                    st.caption(f"Category: {item['category']}")
                    
                    if item['type'] == "Video":
                        if "youtube.com" in item['url'] or "youtu.be" in item['url']:
                            st.video(item['url'])
                        else:
                            st.write(f"Link: [Watch Video]({item['url']})")
                    else:
                        st.image(item['url'], use_container_width=True)
                    
                    if st.button(f"Delete", key=f"del_{i}"):
                        db.delete_media(i)
                        st.rerun()
                    st.markdown("---")

if __name__ == "__main__":
    if st.runtime.exists():
        main()
    else:
        from streamlit.web import cli as stcli
        sys.argv = ["streamlit", "run", sys.argv[0], "--server.address", "0.0.0.0"]
        sys.exit(stcli.main())
