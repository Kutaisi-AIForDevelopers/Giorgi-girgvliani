from openai import OpenAI
from pydantic import BaseModel, Field
from dotenv import load_dotenv
import json
import os


load_dotenv()
client = OpenAI()
with open("dulingoreview.json", "r", encoding="utf-8") as f:
    obj = json.load(f)

user_prompt = json.dumps(obj, ensure_ascii=False)




class press(BaseModel):
    id : str = Field(description = "write here id from")
    text : str = Field(description = "write here how can you help him/her, only 10 words")
    source_url: str = Field(description = "write here link from")


class colector(BaseModel):
    customer:list[press]


response = client.responses.parse(
    model="gpt-6-luna",
    input=user_prompt,
    text_format=colector,
)


product_data = response.output_parsed


file_path = "product_output.json"  # შეგიძლიათ მიუთითოთ სრული გზა, მაგ: "data/product.json"

with open(file_path, "w", encoding="utf-8") as f:
    json.dump(product_data.model_dump(), f, ensure_ascii=False, indent=4)

print(f"ფაილი წარმატებით შეიქმნა: {file_path}")