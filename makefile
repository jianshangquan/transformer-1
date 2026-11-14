PYTHON ?= .venv/bin/python
export PYTHONPATH := gpt/src:transformer/src$(if $(PYTHONPATH),:$(PYTHONPATH),)

TEXT   ?= fast big bird song want
MSG    ?= 你是谁？

.PHONY: train predict gpt-data gpt-train chat chat-i

# Paper Transformer (encoder–decoder copy demo) — under transformer/
train:
	$(PYTHON) -m training

predict:
	$(PYTHON) -m training.predict "$(TEXT)"

# Mini GPT (decoder-only chat demo)
gpt-data:
	$(PYTHON) gpt/sample-dataset/generate_chat.py

gpt-train: gpt-data
	$(PYTHON) -m gpt

chat:
	$(PYTHON) -m gpt.chat "$(MSG)"

chat-i:
	$(PYTHON) -m gpt.chat
