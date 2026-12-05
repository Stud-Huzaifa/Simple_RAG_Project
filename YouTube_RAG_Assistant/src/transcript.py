"""Placeholder for fetching YouTube transcripts with youtube-transcript-api."""

from youtube_transcript_api import YouTubeTranscriptApi


def extract_transcript(video_id):

    api = YouTubeTranscriptApi()

    transcript = api.fetch(video_id)

    transcript_text = " ".join(
        snippet.text for snippet in transcript
    )

    return transcript_text
