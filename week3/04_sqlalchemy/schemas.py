from pydantic import BaseModel, Field, ConfigDict


class GameCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, strict=True)
    # ConfigDict -> 設定整個Model ,str_strip_whitespace去除空白
    name: str = Field(min_length=1, max_length=100)
    hours: int = Field(ge=0, strict=True)
    # ge -> greater than and equal
    # strict = True 嚴格模式 只有輸入真正的整數可以符合


class GameResponse(GameCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)
    # 允許透過物件的屬性來讀取資料
    # 新版自動指定成True
