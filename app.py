import streamlit as st
from api_calling import note_generator, audio_generator, quiz_generator
from PIL import Image

st.title("Note Summary and Quiz Generator")
st.markdown("Upload upto 3 images to generate note Summary and Quizzes.")
st.divider()


#Side bar

with st.sidebar:
    st.header("Controls")
    images = st.file_uploader(
        "Upload the photos of your note.",
        type=['jpg','jpeg','png'],
        accept_multiple_files=True
    )
    # Images
    if images:
        if len(images) > 3:
            st.error("Please, upload at max 3 images.")
        else:
            st.subheader("Uploaded images.")
            col = st.columns(len(images))
            for i, img in enumerate(images):
                with col[i]:
                    st.image(img) 
    else:
        st.write("No image found.")

    #Difficulties

    difficulties = st.selectbox(
        "Select dificulty for your quiz.",
        ("Easy","Medium","Hard"),
        index=None
    )

    if difficulties:
        st.markdown(difficulties)
    else:
        st.error("You must select a difficulty.")

    pressed = st.button(
        "Pressed to initiate AI",
        type="primary"
    )


if pressed:
    if not images:
        st.error("You have to upload at least 1 image")
    if not difficulties:
        st.error("You must select a difficulty.")

   #Make pill image
    pill_images =[]
    for img in images:
        pill_images.append(Image.open(img))


    #Note section
    with st.container(border=True):
        st.subheader("Your Note")
        with st.spinner("AI is writing a note for you....."):
          note = note_generator(pill_images)
          st.markdown(note)

    #Audio section
    with st.container(border=True):
        st.subheader("Audio transcription")
        with st.spinner("AI is generating audio for You....."):
           note = note.replace("#","")
           note = note.replace("*","")
           note = note.replace("`","")
           note = note.replace("-","")
           note = note.replace("_","")
           note_audio = audio_generator(note)
           st.audio(note_audio)


    #Quize Section.
    with st.container(border=True):
        st.subheader(f"Quiz {difficulties} difficulty")
        with st.spinner("AI is writing three quizzes for You......"):
            quizzes = quiz_generator(pill_images, difficulties)
            st.markdown(quizzes)

    

