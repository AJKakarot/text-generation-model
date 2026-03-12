from transformers import AutoTokenizer, AutoModelForCausalLM

model_path = "./model"

tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForCausalLM.from_pretrained(model_path)

while True:
    text = input("Enter prompt: ")

    inputs = tokenizer(text, return_tensors="pt")

    outputs = model.generate(
        **inputs,
        max_new_tokens=50
    )

    result = tokenizer.decode(outputs[0], skip_special_tokens=True)

    print("AI:", result)