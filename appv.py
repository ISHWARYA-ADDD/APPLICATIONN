import streamlit as st
from cryptography.fernet import Fernet

st.title("🔒 Simple Text Encryption App")

# Generate a key
key = Fernet.generate_key()
cipher = Fernet(key)

# Input text
text = st.text_area("Enter text to encrypt:")

# Encrypt button
if st.button("Encrypt"):
    if text:
        encrypted_text = cipher.encrypt(text.encode()).decode()
        st.success("Encrypted text:")
        st.code(encrypted_text)
        st.info(f"Encryption key (save this to decrypt later): {key.decode()}")
    else:
        st.warning("Please enter some text to encrypt!")

# Decrypt section
st.subheader("Decrypt text")
decrypt_text = st.text_area("Enter encrypted text:")
decrypt_key = st.text_input("Enter the encryption key:")

if st.button("Decrypt"):
    if decrypt_text and decrypt_key:
        try:
            decrypt_cipher = Fernet(decrypt_key.encode())
            decrypted_text = decrypt_cipher.decrypt(decrypt_text.encode()).decode()
            st.success("Decrypted text:")
            st.code(decrypted_text)
        except:
            st.error("Invalid encrypted text or key!")
    else:
        st.warning("Enter both encrypted text and key to decrypt.")
