import streamlit as st

st.set_page_config(layout="wide")

#title
st.title("✍️AI Blog Generator ")

st.subheader("Now you can generate a blog post using AI created by Rana Jay")


# side bar for input

with st.sidebar:
    st.title("Give your input blog details")
    st.subheader("Enter detailes of your blog here.")
    
    blog_name = st.text_input(
        label="Blog Name",
        placeholder="write your Blog name here."
    )

    keywords= st.text_area(
        label="Keywords (Comma Saperated Value)",
        placeholder="one,two,three"
    )

    no_of_words = st.slider(
        label="Number or Words",
        min_value=100,
        max_value=1000,
        step=100
    )

    no_of_images = st.number_input(
        label="Number of Images",
        min_value=1,
        max_value=3
    )

    submit_button = st.button(
        label="Generate Blog"
    )

if submit_button:
    st.image(
        image="a.jpg"
    )
    st.write("Hello world")