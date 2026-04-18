import streamlit as st
from api_calling import note_generator, audio_transcription, quiz_generator
from PIL import Image

#title
st.title("Note Summary and Quiz Generator")
st.markdown("Upload upto 3 images to generate note summary and quizzes")
st.divider()

#sidebar

with st.sidebar:
    st.header("Controls")
    images = st.file_uploader(
        "Upload your image",
        type=['jpg','jpeg','png'],
        accept_multiple_files=True
    )

    pil_images = []

    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)

    

    #image
    if images:
        if len(images)>3:
            st.error("Upload at max 3 images")
        else:
            st.subheader("Uploaded images")
            col = st.columns(len(images))

            for i,img in enumerate(images):
                with col[i]:
                    st.image(img)

    #difficulty
    selected_option = st.selectbox(
        "Enter the difficulty of your quiz",
        ('Easy','Medium','Hard'),
        index=None
    )

    pressed = st.button("Click the button to initiate AI",type="primary")


if pressed:
    if not images:
        st.error("You have to choose at least one image")
    if not selected_option:
        st.error("You have to choose difficulty")
    
    if images and selected_option:
        #Note
        with st.container(border=True):
            st.subheader("Your Note")
            #This will be replaced by gemini API           
            
            with st.spinner("AI is working for you.."):
                notes = note_generator(pil_images)
                st.markdown(notes)

        #Audio
        with st.container(border=True):
            st.subheader("Audio Transcription")
            #This will be replaced by gemini API
            with st.spinner("AI is working for you.."):
                #clearing the markdown
                notes = notes.replace("#","")
                notes = notes.replace("*","")
                notes = notes.replace("-","")
                audios = audio_transcription(notes)
                st.audio(audios)

        #Quiz
        with st.container(border=True):
            st.subheader(f"Quiz ({selected_option}) level")
            #This will be replaced by gemini API
            with st.spinner("AI is working for you.."):
                quiz = quiz_generator(pil_images,selected_option)
                st.markdown(quiz)


            