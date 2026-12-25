from azure.search.documents.models import VectorizedQuery
from maash.helper.config import get_settings
from maash.schemas.rag import SourceItem
from maash.services.azure_clients import get_chat_client, get_embedding_client, get_search_client


def get_embedding(text: str) -> list[float]:
    settings = get_settings()
    response = get_embedding_client().embeddings.create(
        model=settings.AZURE_OPENAI_EMBEDDING_DEPLOYMENT,
        input=text,
    )
    return response.data[0].embedding


def hybrid_search(query: str, top_k: int = 8) -> list[dict]:
    settings = get_settings()
    vector_queries = []

    if settings.AZURE_OPENAI_EMBEDDING_DEPLOYMENT:
        vector_queries.append(
            VectorizedQuery(
                vector=get_embedding(query),
                k_nearest_neighbors=top_k,
                fields="text_vector",
            )
        )

    search_kwargs = {
        "search_text": query,
        "vector_queries": vector_queries,
        "top": top_k,
        "select": ["chunk_id", "parent_id", "chunk", "title"],
    }

    if settings.SEMANTIC_CONFIG_NAME:
        search_kwargs["query_type"] = "semantic"
        search_kwargs["semantic_configuration_name"] = settings.SEMANTIC_CONFIG_NAME

    return list(get_search_client().search(**search_kwargs))


def generate_rag_answer(query: str, docs: list[dict]) -> tuple[str, list[SourceItem]]:
    settings = get_settings()
    seen_chunks = set()
    context_parts = []
    sources: list[SourceItem] = []

    for idx, doc in enumerate(docs, start=1):
        chunk = (doc.get("chunk") or "").strip()
        if not chunk or chunk in seen_chunks:
            continue
        seen_chunks.add(chunk)

        title = doc.get("title") or doc.get("chunk_id") or f"Document-{idx}"
        score = doc.get("@search.reranker_score") or doc.get("@search.score")

        context_parts.append(f"[Source {idx}: {title}]\n{chunk}")
        sources.append(
            SourceItem(
                title=title,
                url=doc.get("metadata_storage_path"),
                score=score,
            )
        )

    if not context_parts:
        return "I don't know based on the provided data.", []

    context = "\n\n---\n\n".join(context_parts)
    prompt = f"""
Answer the question using ONLY the provided sources.
- Combine relevant details across sources if needed.
- Cite sources inline like [Source 1].
- Only say "I don't know based on the provided data." if the sources genuinely do not contain the answer.

Sources:
{context}

Question:
{query}
""".strip()

    response = get_chat_client().chat.completions.create(
        model=settings.AZURE_OPENAI_DEPLOYMENT,
        messages=[
            {
                "role": "system",
                "content": "You are a precise RAG assistant grounded strictly in the provided sources.",
            },
            {"role": "user", "content": prompt},
        ],
        temperature=0.0,
    )

    return response.choices[0].message.content or "", sources