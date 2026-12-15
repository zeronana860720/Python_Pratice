from pydantic import BaseModel, Field,ConfigDict


class GameCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    # ConfigDict -> 設定整個Model ,str_strip_whitespace去除空白
    name: str = Field(min_length=1)
    hours: int = Field(ge=0)
    # ge -> greater than and equal

class GameResponse(GameCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)
    # 允許透過物件的屬性來讀取資料
    # 新版自動指定成True