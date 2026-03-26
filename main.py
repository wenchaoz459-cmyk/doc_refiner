import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("SILICON_KEY"),
    base_url="https://api.siliconflow.cn/v1"
)

def process_doc():
    # 1. 读取文件
    with open("draft.txt", "r", encoding="utf-8") as f:
        draft = f.read()
    with open("style_guide.txt", "r", encoding="utf-8") as f:
        guide = f.read()

    # 2. 构造 Prompt (System + User 分离)
    messages = [
        {"role": "system", "content": f"你是一个文案专家。请参考以下标准进行润色：\n{guide}"},
        {"role": "user", "content": f"请润色这段内容：\n{draft}"}
    ]

    # 3. 调用 AI
    response = client.chat.completions.create(
        model="deepseek-ai/DeepSeek-V3",
        messages=messages
    )
    content = response.choices[0].message.content

    # 4. 自动保存结果 (工程化操作)
    if not os.path.exists("output"):
        os.makedirs("output")
    with open("output/refined_doc.txt", "w", encoding="utf-8") as f:
        f.write(content)
    print("✨ 润色完成！结果已保存至 output/refined_doc.txt")

if __name__ == "__main__":
    process_doc()