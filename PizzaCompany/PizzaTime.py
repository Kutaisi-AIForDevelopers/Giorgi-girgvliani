from openai import OpenAI
from pydantic import BaseModel, Field
from dotenv import load_dotenv
import json
import os


load_dotenv()
client = OpenAI()
with open("PizzaMenu.json", "r", encoding="utf-8") as f:
    obj = json.load(f)

pizza_menu = json.dumps(obj, ensure_ascii=False)




class press(BaseModel):
   customer: str = Field(description = "which customer is he/she number only")
   method: str = Field(description = "write here how costumer want to take teir order, only one word!")
   subtotal: float = Field(description = "customer order price, witohout dleivery!")
   delivery_fee: float = Field(description = "delivery Price only!")
   total: float = Field(description = "total price with full service!")


class collector(BaseModel):
    customer:list[press]


messages = []

messages.append({"role": "system", "content": pizza_menu})

instructions1 = f"""
1.you are working at pizz place, and you are talking with costumers.
2.you should ask questions, but not very long words, only say information.
3.you should ask if he/she would like anything more.
4.you should ask if he/she wants to finish order.
5.if customer says something like goodye or finish, return this"FinishST999P" only this.
{messages}
"""

while(True):
    ask= input()
    messages.append({"role": "user", "content": ask })
    
    response = client.responses.create(
        model="gpt-6-luna",
        input=messages,
        instructions = instructions1,
    )
    if(response.output_text == "FinishST999P"):
        break
    messages.append({"role" : "assistant", "content": response.output_text})
    print(response.output_text)
response = client.responses.parse(
    model="gpt-6-luna",
    input=messages,
    instructions=instructions1,
    text_format=collector,
)
    


product_data = response.output_parsed


file_path = "Bill.json" 

with open(file_path, "w", encoding="utf-8") as f:
    json.dump(product_data.model_dump(), f, ensure_ascii=False, indent=4)

print(f"ფაილი წარმატებით შეიქმნა: {file_path}")