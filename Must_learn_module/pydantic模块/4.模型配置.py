from pydantic import BaseModel,ConfigDict

# 使用model_config可以为模型设置全局配置

class User(BaseModel):
    # 对模型进行配置
    model_config = ConfigDict(
        str_strip_whitespace=True,  # 自动去掉字符串首尾空格
        populate_by_name=True,      # 允许通过字段名或别名填充
        use_enum_values=True,       # 序列化枚举时使用值而不是枚举对象
        extra='forbid',             # 禁止传入未定义的字段
        frozen=True,                # 使模块不可变
    )


"""
str_strip_whitespace	字符串自动去空格
populate_by_name	字段名 / 别名都能传参
use_enum_values	枚举转值，接口更干净
extra='forbid'	禁止传多余字段（防错）
frozen=True	模型不可变（安全、防篡改）
"""