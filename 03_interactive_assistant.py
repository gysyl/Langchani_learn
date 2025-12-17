"""
实战示例：构建一个简单的 AI 助手
展示如何在实际项目中使用 LangChain + Ollama
"""

from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

class SimpleAssistant:
    """简单的 AI 助手类"""
    
    def __init__(self, model_name="mistral", base_url="http://127.0.0.1:11434"):
        """初始化助手"""
        self.llm = Ollama(
            model=model_name,
            base_url=base_url
        )
        self.system_prompt = (
            "你是一个有帮助的AI助手。"
            "你会用中文回答用户的问题，"
            "回答简洁、准确和有用。"
        )
        self.conversation_history = []
    
    def process(self, user_input: str) -> str:
        """处理用户输入并返回回复"""
        # 添加到对话历史（简单实现）
        self.conversation_history.append(f"用户: {user_input}")
        
        # 构建提示
        prompt = ChatPromptTemplate.from_messages([
            ("system", self.system_prompt),
            ("user", user_input)
        ])
        
        # 创建链
        chain = prompt | self.llm | StrOutputParser()
        
        # 获取回复
        response = chain.invoke({})
        
        # 保存回复到历史
        self.conversation_history.append(f"助手: {response}")
        
        return response
    
    def get_history(self) -> str:
        """获取对话历史"""
        return "\n".join(self.conversation_history)
    
    def clear_history(self):
        """清除对话历史"""
        self.conversation_history = []

def main():
    print("=" * 60)
    print("LangChain + Ollama - 简单 AI 助手")
    print("=" * 60)
    print("输入 'quit' 或 'exit' 退出，'history' 查看历史，'clear' 清除历史")
    print()
    
    # 创建助手
    assistant = SimpleAssistant()
    
    # 交互式对话
    while True:
        try:
            user_input = input("你: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ['quit', 'exit']:
                print("再见！")
                break
            
            if user_input.lower() == 'history':
                print("\n【对话历史】")
                print(assistant.get_history())
                print()
                continue
            
            if user_input.lower() == 'clear':
                assistant.clear_history()
                print("对话历史已清除\n")
                continue
            
            # 处理用户输入
            print("\n助手正在思考...\n")
            response = assistant.process(user_input)
            print(f"助手: {response}\n")
            
        except KeyboardInterrupt:
            print("\n\n程序已中断，再见！")
            break
        except Exception as e:
            print(f"\n出错: {e}\n")

if __name__ == "__main__":
    main()
