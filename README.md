# Text Generation Model

This is a simple text generation model built using Hugging Face Transformers.

🔗 [View on Hugging Face](https://huggingface.co/ajeet04/text-generation-model)

## Usage

Install dependencies:

```bash
pip install transformers torch
```

Run in Python:

```python
from transformers import pipeline

generator = pipeline(
    "text-generation",
    model="ajeet04/text-generation-model"
)

print(generator("Artificial intelligence will"))
```
