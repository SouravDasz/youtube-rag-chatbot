from langchain_core.documents import Document

def seconds_to_timestamp(seconds):
    total_seconds = int(seconds or 0)
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    remaining_seconds = total_seconds % 60
    return f"{hours:02d}:{minutes:02d}:{remaining_seconds:02d}"

def create_time_chunk(transcript, chunk_seconds=20):
    """
    This function takes a transcript and merges small lines
    into bigger time-based chunks for RAG.
    """

    st_time = None
    current_chunk = []
    chunks = []


    for line in transcript:

        
        if st_time is None:
            st_time = line.get("starting", line.get("start", 0))


       
        current_chunk.append(line["text"])


        current_time = line.get("starting", line.get("start", 0))


        
        if current_time - st_time >= chunk_seconds:

            chunks.append({
                "start": seconds_to_timestamp(st_time),
                "text": " ".join(current_chunk)
            })


            
            current_chunk = []
            st_time = None


    # remaining text after loop
    if current_chunk:

        chunks.append({
            "start": seconds_to_timestamp(st_time),
            "text": " ".join(current_chunk)
        })


    return chunks


def create_document(chunks,video_id):
    """this function help to convert chunk list to langchain Document"""
    documents=[]

    for chunk in chunks:
        doc=Document(
            page_content=chunk["text"],
            metadata={
                "video_id": video_id,
                "start_time": chunk["start"]
            }

        )
        documents.append(doc)
    return documents