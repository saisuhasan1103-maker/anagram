import streamlit as st

def preprocess_string(s):
    return s.replace(" ", "").lower()

def is_anagram(str1, str2):
    return sorted(preprocess_string(str1)) == sorted(preprocess_string(str2))

st.set_page_config(page_title="Anagram Checker", page_icon="🔤")
st.title("🔤 Anagram Checker")
st.subheader("Are your words secretly twins? 🤔")

st.write("Enter two words or phrases below and find out if they’re anagrams!")
st.write("*(An anagram means both contain the same letters — just jumbled around.)*")

word1 = st.text_input("First word or phrase:")
word2 = st.text_input("Second word or phrase:")

if word1 and word2:
    st.divider()
    st.write("🔍 Checking...")
    if is_anagram(word1, word2):
        st.success(f"🎉 Yes! **'{word1}'** and **'{word2}'** are perfect anagrams! They share the same letters.")
    else:
        st.error(f"😕 Nope! **'{word1}'** and **'{word2}'** don’t use the same letters.")
elif word1 or word2:
    st.info("Please fill in both words before checking.")
else:
    st.info("Start by typing two words or phrases above.")

st.divider()
st.caption("✨ Built with love using Streamlit & Python 💙")
