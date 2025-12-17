"""
高级示例：使用 LangChain + Ollama 构建复杂应用
包括：链式处理、上下文管理、输出解析等
"""

from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
import json

def parse_json_output(text):
    """尝试从文本中解析 JSON"""
    try:
        # 寻找 JSON 字符串
        start = text.find('{')
        end = text.rfind('}') + 1
        if start != -1 and end > start:
            json_str = text[start:end]
            return json.loads(json_str)
    except:
        pass
    return {"content": text}

def main():
    # 初始化 Ollama 模型
    llm = Ollama(
        model="mistral",
        base_url="http://127.0.0.1:11434"
    )
    
    print("=" * 60)
    print("LangChain + Ollama 高级示例")
    print("=" * 60)
    
    # 示例 1: 链式处理和上下文传递
    print("\n【示例 1：链式处理】")
    
    # 第一步：生成创意
    creativity_prompt = ChatPromptTemplate.from_template(
        "为一个 {product_type} 产品提供 3 个创意名称。\n"
        "只输出名称，用逗号分隔。"
    )
    
    # 第二步：为每个名称生成描述
    description_prompt = ChatPromptTemplate.from_template(
        "为产品名称 '{name}' 写一个简短的产品描述（不超过 50 词）"
    )
    
    chain1 = creativity_prompt | llm | StrOutputParser()
    chain2 = description_prompt | llm | StrOutputParser()
    
    # 执行链 1
    product_type = "智能手环"
    names = chain1.invoke({"product_type": product_type})
    print(f"生成的产品名称:\n{names}")
    
    # 为第一个名称生成描述
    first_name = names.split(',')[0].strip()
    description = chain2.invoke({"name": first_name})
    print(f"\n产品 '{first_name}' 的描述:\n{description}")
    
    # 示例 2: 条件处理和自定义处理函数
    print("\n" + "=" * 60)
    print("【示例 2：文本分类与处理】")
    
    classification_prompt = ChatPromptTemplate.from_template(
        "将以下内容分类为：正面、中立或负面\n"
        "内容：{content}\n"
        "只回复：正面、中立 或 负面"
    )
    
    def process_sentiment(sentiment):
        """根据情感添加自定义处理"""
        sentiments = {
            "正面": "😊 这是积极的反馈！",
            "负面": "😞 需要改进",
            "中立": "😐 中性观点"
        }
        return sentiments.get(sentiment.strip(), "未知情感")
    
    chain = (
        classification_prompt | 
        llm | 
        StrOutputParser() | 
        RunnableLambda(process_sentiment)
    )
    
    test_content = "这个产品质量很好，但价格有点贵"
    result = chain.invoke({"content": test_content})
    print(f"内容: {test_content}")
    print(f"分析结果: {result}")
    
    # 示例 3: 上下文和记忆模拟
    print("\n" + "=" * 60)
    print("【示例 3：带上下文的多步骤处理】")
    
    context = {
        "user_name": "小明",
        "user_level": "初级",
        "topic": "Python编程"
    }
    
    tutorial_prompt = ChatPromptTemplate.from_template(
        "为用户生成学习计划：\n"
        "用户名: {user_name}\n"
        "学习等级: {user_level}\n"
        "学习主题: {topic}\n"
        "生成一个包含 3 个步骤的学习计划。"
    )
    
    chain = tutorial_prompt | llm | StrOutputParser()
    learning_plan = chain.invoke(context)
    print(f"\n为 {context['user_name']} 的学习计划：\n{learning_plan}")

if __name__ == "__main__":
    main()
