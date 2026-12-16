"""Exercise 02: Create a small chat history class.

Scenario
--------
Before sending messages to an AI model, an application needs to keep the
conversation in order. Build a class that stores messages and provides a few
useful summaries.

Your task
---------
Implement the ``ChatHistory`` class below.

Requirements
------------
1. A new ``ChatHistory`` starts with an empty list of messages.
2. ``add_message(role, content)`` adds one message as a dictionary with
   ``role`` and ``content`` keys. Strip whitespace from the content first.
3. Only ``"user"`` and ``"assistant"`` are valid roles. Raise ``ValueError``
   for any other role.
4. If content is empty after stripping whitespace, raise ``ValueError``.
5. ``get_messages()`` returns the messages in the order they were added.
6. ``count_messages_by_role()`` returns a dictionary with counts for both
   ``"user"`` and ``"assistant"``, including a zero for either role if needed.

Example behavior
----------------
    history = ChatHistory()
    history.add_message("user", "  Hi!  ")
    history.add_message("assistant", "Hello!")
    history.get_messages()
    # [{"role": "user", "content": "Hi!"},
    #  {"role": "assistant", "content": "Hello!"}]

    history.count_messages_by_role()
    # {"user": 1, "assistant": 1}

Run your work with:

    uv run python exercises/02_chat_history.py
"""

import copy
class ChatHistory:
    def __init__(self):
        # TODO: initialize the list that will hold messages.
        self.history = []
        

    def add_message(self, role: str, content: str) -> None:
        # TODO: validate role and content, then save the cleaned message.
        message_history = {}
        if role not in ("user", "assistant"):
            raise ValueError("Invalid role")
            

        clean_content = content.strip()
        if not clean_content:
            raise ValueError("No content available")
        message_history.update({"role":role, "content":clean_content})
        self.history.append(message_history)

    def get_messages(self) -> list[dict]:
        # TODO: return messages in insertion order.
        return copy.deepcopy(self.history)
        

    def count_messages_by_role(self) -> dict:
        # TODO: count user and assistant messages.
        counts = {"user":0, "assistant":0}
        for msg in self.history:
            role = msg["role"]
            counts[role]+=1
        return counts


if __name__ == "__main__":
    history = ChatHistory()
    history.add_message("user", "  How many tokens are in this prompt?  ")
    history.add_message("assistant", "This simple exercise does not count tokens yet.")
    print(history.get_messages())
    print(history.count_messages_by_role())
