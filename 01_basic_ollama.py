"""
基础示例：使用 LangChain + Ollama 进行简单对话
"""

from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

def main():
    # 初始化 Ollama 模型
    llm = Ollama(
        model="mistral",
        base_url="http://127.0.0.1:11434"
    )
    
    print("=" * 60)
    print("LangChain + Ollama 基础示例")
    print("=" * 60)
    
    # 方式 1: 直接调用模型
    print("\n【方式 1：直接调用模型】")
    response = llm.invoke("请用一句话介绍自己")
    print(f"模型回复: {response}")
    
    # 方式 2: 使用提示模板和链
    print("\n【方式 2：使用提示模板】")
    prompt = ChatPromptTemplate.from_template(
        "用 {style} 风格写一个关于 {topic} 的短段落，不超过 100 个词。"
    )
    
    # 创建链: 提示模板 -> 模型 -> 输出解析器
    chain = prompt | llm | StrOutputParser()
    
    result = chain.invoke({
        "style": "幽默诙谐",
        "topic": "人工智能"
    })
    print(f"生成内容:\n{result}")
    
    # 方式 3: 多轮对话
    print("\n【方式 3：多轮对话】")
    conversation_prompt = ChatPromptTemplate.from_messages([
        ("system", "你是一个友好的助手，会用中文回答问题。"),
        ("user", "{input}")
    ])
    
    conversation_chain = conversation_prompt | llm | StrOutputParser()
    
    questions = [
        "你好，今天怎么样？",
        "请推荐一个编程语言",
        "谢谢你的建议！"
    ]
    
    for question in questions:
        print(f"\n用户: {question}")
        answer = conversation_chain.invoke({"input": question})
        print(f"助手: {answer}")

if __name__ == "__main__":
    main()
