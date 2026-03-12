from transformers import AutoTokenizer, AutoModelForCausalLM

model_name = "gpt2"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)


# Push model to Hugging Face
model.push_to_hub("text-generation-model")
tokenizer.push_to_hub("text-generation-model")

print("Model uploaded to Hugging Face!")

print("Model saved locally.")