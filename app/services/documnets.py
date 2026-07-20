import pickle
import os

def get_documents(video_id:str):

    path = f"app/documents/{video_id}.pkl"

    if not os.path.exists(path):
        raise Exception(
            "Video is not processed yet"
        )

    with open(path,"rb") as f:
        documents = pickle.load(f)

    return documents