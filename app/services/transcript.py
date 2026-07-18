from youtube_transcript_api import YouTubeTranscriptApi
from deep_translator import GoogleTranslator
from urllib.parse import urlparse, parse_qs

def get_video_id(url):
    parsed = urlparse(url)

    # Standard URL
    if parsed.hostname in ("www.youtube.com", "youtube.com"):
        if parsed.path == "/watch":
            return parse_qs(parsed.query)["v"][0]

        # Shorts
        if parsed.path.startswith("/shorts/"):
            return parsed.path.split("/")[2]

        # Embed
        if parsed.path.startswith("/embed/"):
            return parsed.path.split("/")[2]

    # Short URL
    if parsed.hostname == "youtu.be":
        return parsed.path.lstrip("/")

    return None

def get_transcript(id:str):
    """this function is use for geting transcript from the youtube video in english"""

    api=YouTubeTranscriptApi()
    transcript_list=api.list(id)
    english_available = any(
    t.language_code == "en"
    for t in transcript_list
    )

    final_transcript=[]
    if english_available:
        transcript=api.fetch(video_id=id,languages=["en"])
        for line in transcript:
            final_transcript.append({
                "starting": line.start,
                "text": line.text
            })
    else:
        transcript = next(
            iter(transcript_list)
        ).fetch()
        translator = GoogleTranslator(
            source="auto",
            target="en"
        )
        for line in transcript:

            translated = translator.translate(
                line.text
            )


            final_transcript.append({
                "start": line.start,
                "text": translated
            })


    return final_transcript

"https://youtu.be/rBa3QxQgrFw?si=BAFx_Oyq9slyDas8"

print(get_transcript(id="rBa3QxQgrFw"))