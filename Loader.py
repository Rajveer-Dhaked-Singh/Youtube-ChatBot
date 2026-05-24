from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled
import streamlit as st

# ++++++++++++++++ Fetch the transcript of the YouTube video+++++++++++
@st.cache_data
def load_transcript(video_id):
    try:
       api= YouTubeTranscriptApi()
       transcript_list = api.fetch(video_id)
       transcript = " ".join(chunk.text for chunk in transcript_list) 
       return transcript 
    except TranscriptsDisabled:
        print("transcript is disabled on this video")
    
    return None
  
    