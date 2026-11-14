PYTHON ?= .venv/bin/python
TEXT   ?= fast big bird song want
MSG    ?= hello

.PHONY: train predict gpt-data gpt-train chat

# Paper Transformer (encoder–decoder copy demo)
train:
	$(PYTHON) -m training

predict:
	$(PYTHON) -m training.predict "$(TEXT)"

# Mini GPT (decoder-only chat demo)
gpt-data:
	$(PYTHON) sample-dataset/generate_chat.py

gpt-train: gpt-data
	$(PYTHON) -m gpt

chat:
	$(PYTHON) -m gpt.chat "$(MSG)"

chat-i:
	$(PYTHON) -m gpt.chat
