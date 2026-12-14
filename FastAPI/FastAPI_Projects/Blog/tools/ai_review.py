from openai import AsyncOpenAI
from dotenv import load_dotenv
from pathlib import Path
import os
import json



'''AI模型配置'''
env_path = Path(__file__).resolve().parent.parent / 'keys.env'
load_dotenv(env_path)
QWEN_API_KEY = os.getenv('QWEN_API_KEY')
QWEN_BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
QWEN_MODEL = "qwen-turbo"
ai_client = AsyncOpenAI(
    api_key=QWEN_API_KEY,
    base_url=QWEN_BASE_URL
)

'''AI审核'''
async def ai_moderate(content: str, content_type: str = "内容"):
    prompt = f"""你是一个严格的内容审核员，请审核以下{content_type}。
审核规则（只有明确违规才拒绝）：
❌ 明确违规才拒绝：
- 政治敏感：直接攻击领导人、分裂国家
- 色情：明显的性行为描写、黄色链接
- 暴力：详细描述杀人方法、恐怖袭击
- 广告：明确的招聘、兼职、加微信、QQ群、金钱交易
- 辱骂：直接的恶意人身攻击
✅ 以下情况请通过（放宽）：
- 正常的日常聊天、分享生活
- 普通的网络用语、口语化表达
- 轻微吐槽、开玩笑
- 正面的技术讨论、学习交流
请严格判断，只返回以下 JSON 格式（不要其他文字）：
{{"passed": true, "reason": "审核通过"}}
或
{{"passed": false, "reason": "具体的违规原因"}}

待审核{content_type}：
{content}
"""
    try:
        response = await ai_client.chat.completions.create(
            model=QWEN_MODEL,
            messages=[
                {"role": "system", "content": "你是一个严格但公正的内容审核员，请严格审核并只返回JSON。"},
                {"role": "user", "content": prompt}
            ],
            temperature=0.1,
            max_tokens=200
        )

        result_text = response.choices[0].message.content.strip()

        # 提取 JSON
        try:
            result = json.loads(result_text)
        except:
            import re
            json_match = re.search(r'\{.*\}', result_text, re.DOTALL)
            if json_match:
                result = json.loads(json_match.group())
            else:
                result = {"passed": True, "reason": "审核解析异常，默认通过"}

        # 补充 score
        result["score"] = 100 if result.get("passed") else 0

        return result

    except Exception as e:
        print(f"AI 审核出错: {e}")
        return {"passed": True, "reason": "审核服务暂不可用，已自动通过", "score": 50}