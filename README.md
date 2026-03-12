# Text Generation Model

Simple text generation model built using Hugging Face.

## 🚀 Live Demo
https://huggingface.co/spaces/ajeet04/text-generation-demo

## 🤗 Hugging Face Model
https://huggingface.co/ajeet04/text-generation-model

## Example Usage

```python
from transformers import pipeline

generator = pipeline(
    "text-generation",
    model="ajeet04/text-generation-model"
)

print(generator("Artificial intelligence will"))
```

## Tech Stack
- Python
- Hugging Face Transformers
- PyTorch