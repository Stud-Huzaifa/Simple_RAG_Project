"""Placeholder for the YouTube RAG assistant's user interface."""
import streamlit as st

from src.transcript import extract_transcript
from src.text_processing import split_transcript
from src.vectorstore import create_vectorstore
from src.rag_chain import create_rag_chain
import os
from dotenv import load_dotenv
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="YouTube AI Assistant",
    page_icon="??",
    layout="centered"
)


# Title
st.title("?? YouTube AI Assistant")
st.write("Chat with any YouTube video using AI.")


# YouTube URL input
youtube_url = st.text_input(
    "Enter YouTube Video URL"
)


# Process video button
if st.button("Process Video"):

    if youtube_url:

        try:
            # Extract video ID
            video_id = youtube_url.split("v=")[1].split("&")[0]

            with st.spinner("Extracting transcript..."):

                transcript = extract_transcript(video_id)

            with st.spinner("Splitting transcript..."):

                chunks = split_transcript(transcript)

            with st.spinner("Creating vector database..."):

                vectorstore = create_vectorstore(chunks)

            # Create RAG chain
            st.session_state.rag_chain = create_rag_chain(vectorstore)

            st.session_state.video_processed = True

            st.success("Video processed successfully!")

        except Exception as e:

            st.error(f"Error: {e}")

    else:

        st.warning("Please enter a YouTube URL.")


# Chat interface
if st.session_state.get("video_processed", False):

    st.subheader("Ask questions about your video")

    question = st.chat_input("Ask something about this video...")

    if question:

        with st.spinner("Generating answer..."):

            answer = st.session_state.rag_chain.invoke(question)

        st.write("**You:**")
        st.write(question)

        st.write("**AI Assistant:**")
        st.write(answer)
