from pydantic import BaseModel, Field, ValidationError

class Game(BaseModel):
    name: str = Field(min_length = 1)
    price:int = Field(ge = 0)
    platform:str = "Switch"


zelda = Game(name="Zelda", price=7980)
print(zelda)
halo = Game(name="Halo", price="6800", platform="Xbox")
print(halo)
print(type(halo.price))

try:
    Game(name="Zelda", price="abc")
except ValidationError as e:
    print(e)

try:
    Game(name="Zelda", price=-100)
except ValidationError as e:
    print(e)

try:
    Game(name="", price=7980)
except ValidationError as e:
    print(e)

print(zelda.model_dump())

data = {"name": "Mario", "price": "6500"}
mario = Game.model_validate(data)
print(mario)