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

# Mini GPT (decoder-only chat demo) — modules in gpt/src/
gpt-data:
	$(PYTHON) gpt/sample-dataset/generate_chat.py

gpt-train: gpt-data
	$(PYTHON) -m train

chat:
	$(PYTHON) -m chat "$(MSG)"

chat-i:
	$(PYTHON) -m chat
