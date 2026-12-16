"""Exercise 03: Build a prompt from retrieved context.

Scenario
--------
A retrieval augmented generation (RAG) app finds text snippets related to a
user's question. Before calling the model, it needs to combine the snippets
and question into one clear prompt.

Your task
---------
Implement ``build_rag_prompt``.

It receives a question string and a list of context strings. Return a prompt in
this exact layout:

    Answer the question using only the context below. If the context does not
    contain the answer, say you do not know.

    Context:
    <non-empty context snippets, joined with one newline>

    Question: <cleaned question>

Requirements
------------
1. Strip leading and trailing whitespace from the question and each context
   snippet.
2. Ignore context snippets that are empty after stripping.
3. If the cleaned question is empty, raise ``ValueError``.
4. If no non-empty snippets remain, raise ``ValueError``.
5. Preserve the order of the context snippets.

Example
-------
    build_rag_prompt("  What is uv?  ", [" Python package manager. ", ""])

should return:

    Answer the question using only the context below. If the context does not
    contain the answer, say you do not know.

    Context:
    Python package manager.

    Question: What is uv?

Run your work with:

    uv run python exercises/03_rag_prompt_builder.py
"""


def build_rag_prompt(question: str, context_chunks: list[str]) -> str:
    """Return a formatted RAG prompt from a question and context snippets."""
    # TODO: clean and validate the question and context, then build the prompt.
    pass


if __name__ == "__main__":
    prompt = build_rag_prompt(
        "  What is uv?  ",
        [" Python package manager. ", "It can manage project environments.", " "],
    )
    print(prompt)
