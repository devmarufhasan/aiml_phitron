import streamlit as st

st.write("Hello")
st.title("My Picxio AI")
st.title("Input your Information", anchor=False)
st.divider()

name = st.text_input("Enter your name")

st.write("Your name is :", name)
st.divider()

age = st.number_input("Enter your age:", value=None)
st.write("Your age is: ", age)

pressed = st.button("Enter to confirm", type="primary")
if pressed:
    st.write("Your name and age is :", name, age)

st.divider()

selected = st.selectbox(
    "Choose your Profession",
    ("Student", "Employee", "Businessman"),
    index=None,
    accept_new_options=True,
)
st.write("You selected: ", selected)

st.divider()

images = st.file_uploader(
    "Enter your image", type=["jpg", "jpeg", "png"], accept_multiple_files=True
)

if images:
    col = st.columns(len(images))
    for i, image in enumerate(images):
        col[i].image(image)
        with col[i]:
            st.image(image)
st.divider()
st.image("./images/IMG_1451.JPG")
st.divider()
st.audio("./images/audio.mp3")
st.divider()
st.video("./images/video.mp4")

st.error("Something went wrong")
