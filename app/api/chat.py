from fastapi import APIRouter,Request,Depends
from app.schemas.chat import URL_schema
from app.services.transcript import get_video_id,get_transcript
from app.services.transcript_split import create_time_chunk,create_document
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_classic.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever
from langchain_classic.retrievers import ContextualCompressionRetriever
from langchain_community.cross_encoders import HuggingFaceCrossEncoder
from langchain_classic.retrievers.document_compressors import CrossEncoderReranker
from app.services.llm import get_llm
from app.services.prompt import prompt
from app.schemas.chat import ChatRequest
from app.schemas.llm_answer_schema import AnswerSchema
from app.services.documnets import get_documents
from app.utils.template import template
from app.services.dependencies import get_current_user
import os
import shutil
import pickle
router=APIRouter()

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
cross_encoder = HuggingFaceCrossEncoder(
    model_name="cross-encoder/ms-marco-MiniLM-L-6-v2"
)


def get_processed_video_ids():
    documents_dir = "app/documents"
    if not os.path.exists(documents_dir):
        return []

    items = []
    for file_name in os.listdir(documents_dir):
        if not file_name.endswith(".pkl"):
            continue

        video_id = os.path.splitext(file_name)[0]
        file_path = os.path.join(documents_dir, file_name)
        items.append((os.path.getmtime(file_path), video_id))

    items.sort(reverse=True)
    return [video_id for _, video_id in items]


def clear_history_storage():
    documents_dir = "app/documents"
    db_dir = "app/db"

    if os.path.exists(documents_dir):
        for file_name in os.listdir(documents_dir):
            file_path = os.path.join(documents_dir, file_name)
            if os.path.isfile(file_path):
                os.remove(file_path)

    if os.path.exists(db_dir):
        shutil.rmtree(db_dir)

    os.makedirs(documents_dir, exist_ok=True)
    os.makedirs(db_dir, exist_ok=True)


@router.post("/video/process")
def process_video(url_schema: URL_schema,user=Depends(get_current_user)):

    video_id = get_video_id(url_schema.url)

    transcript = get_transcript(id=video_id)

    time_chunk = create_time_chunk(
        transcript=transcript
    )

    documents = create_document(
        chunks=time_chunk,video_id=video_id
    )

    # Save documents for BM25 retrieval later
    os.makedirs("app/documents", exist_ok=True)

    with open(
        f"app/documents/{video_id}.pkl",
        "wb"
    ) as f:
        pickle.dump(documents, f)
    Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        persist_directory="app/db",
        collection_name=video_id
    )

    return {
        "message":"Video processed successfully",
        "video_id":video_id
    }

@router.get("/processing/{video_id}")
def processing_page(
    request: Request,
    video_id: str,
    user=Depends(get_current_user)
):

    return template.TemplateResponse(
        request=request,name="processing.html",context={
            "video_id":video_id
        }
    )

@router.get("/chat/{video_id}")
def chat_page(
    request: Request,
    video_id: str,user=Depends(get_current_user)
):

    return template.TemplateResponse(
        request=request,
        name="chat.html",
        context={
            "video_id": video_id,
            "video_ids": get_processed_video_ids()
        }
    )

@router.post("/chat/{video_id}")
def chat_start(
    video_id:str,
    request:ChatRequest
):

    question=request.question


    vector_store=Chroma(
        collection_name=video_id,
        embedding_function=embeddings,
        persist_directory="app/db"
    )


    semantic_retriever = vector_store.as_retriever(
        search_kwargs={"k":5}
    )


    # You need documents for BM25
    documents = get_documents(video_id)


    bm25_retriever = BM25Retriever.from_documents(
        documents
    )

    bm25_retriever.k=5


    hybrid_retriever = EnsembleRetriever(
        retrievers=[
            semantic_retriever,
            bm25_retriever
        ],
        weights=[
            0.7,
            0.3
        ]
    )


    reranker = CrossEncoderReranker(
        model=cross_encoder,
        top_n=3
    )


    final_retriever = ContextualCompressionRetriever(
        base_retriever=hybrid_retriever,
        base_compressor=reranker
    )


    docs = final_retriever.invoke(
        question
    )

    fallback_start_time = None
    if docs:
        fallback_start_time = docs[0].metadata.get("start_time")


    context="\n\n".join(
        f"""
        Start Time: {doc.metadata.get('start_time')}
        {doc.page_content}
        """
        for doc in docs
    )


    llm = get_llm()

    model=llm.with_structured_output(
        AnswerSchema
    )

    chain=prompt | model


    response=chain.invoke(
        {
            "context":context,
            "question":question
        }
    )

    start_time = getattr(response, "start_time", None) or fallback_start_time or ""


    return {
        "answer": response.answer,
        "start_time": start_time
    }

@router.delete("/video/{video_id}")
def delete_video(video_id:str):

    # Delete pickle documents
    file_path = f"app/documents/{video_id}.pkl"

    if os.path.exists(file_path):
        os.remove(file_path)


    # Delete Chroma collection
    vector_store = Chroma(
        collection_name=video_id,
        embedding_function=embeddings,
        persist_directory="app/db"
    )

    vector_store.delete_collection()


    return {
        "message":"Video deleted successfully"
    }


@router.delete("/history")
def delete_history():
    clear_history_storage()
    return {
        "message": "History deleted successfully"
    }