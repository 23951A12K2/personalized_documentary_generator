from transformers import pipeline

generator = pipeline("text-generation", model="gpt2")

def load_prompt_template():
    with open("templates/base_prompt.txt", "r", encoding="utf-8") as file:
        return file.read()

def build_prompt(name, profession, location, tone, scenario):
    template = load_prompt_template()
    return template.format(
        name=name,
        profession=profession,
        location=location,
        tone=tone,
        scenario=scenario
    )

def generate_script(name, profession, location, tone, scenario):
    prompt = build_prompt(name, profession, location, tone, scenario)

    output = generator(
        prompt,
        max_length=600,
        temperature=0.8,
        top_p=0.9,
        repetition_penalty=1.2,
        no_repeat_ngram_size=3,
        do_sample=True
    )

    return output[0]["generated_text"]
