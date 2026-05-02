import os
from datetime import datetime
from sparkai.llm.llm import ChatSparkLLM
from sparkai.core.messages import ChatMessage
import json

from dotenv import load_dotenv

load_dotenv()


class SparkChatBot:
    def __init__(self):
        self.SPARKAI_URL = os.getenv('SPARKAI_URL', 'wss://spark-api.xf-yun.com/v3.5/chat')
        self.SPARKAI_APP_ID = os.getenv('SPARKAI_APP_ID')
        self.SPARKAI_API_SECRET = os.getenv('SPARKAI_API_SECRET')
        self.SPARKAI_API_KEY = os.getenv('SPARKAI_API_KEY')
        self.SPARKAI_DOMAIN = os.getenv('SPARKAI_DOMAIN', 'generalv3.5')

        if not all([self.SPARKAI_APP_ID, self.SPARKAI_API_SECRET, self.SPARKAI_API_KEY]):
            raise ValueError("Missing Spark API credentials. Please configure .env file.")
        
        # 初始化对话历史
        self.conversation_history = []
        
        # 初始化客户端
        self.spark = ChatSparkLLM(
            spark_api_url=self.SPARKAI_URL,
            spark_app_id=self.SPARKAI_APP_ID,
            spark_api_key=self.SPARKAI_API_KEY,
            spark_api_secret=self.SPARKAI_API_SECRET,
            spark_llm_domain=self.SPARKAI_DOMAIN,
            streaming=True
        )
        
        self.songs = self.load_songs()
    
    def add_to_history(self, role, content):
        self.conversation_history.append(ChatMessage(role=role, content=content))
    
    def save_conversation(self):
        if not os.path.exists('chat_logs'):
            os.makedirs('chat_logs')
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'chat_logs/conversation_{timestamp}.txt'
        
        with open(filename, 'w', encoding='utf-8') as f:
            for msg in self.conversation_history:
                f.write(f"{msg.role}: {msg.content}\n")
        
        return filename
    
    def clear_history(self):
        self.conversation_history = []
        print("\n对话历史已清空!")
    
    def chat(self, user_input):
        self.add_to_history("user", user_input)
        
        try:
            response_chunks = []
            for chunk in self.spark.generate(
                [self.conversation_history],
                streaming=True
            ):
                if isinstance(chunk, tuple) and chunk[0] == 'generations':
                    content = chunk[1][0][0].text
                    response_chunks.append(content)
            
            full_response = ''.join(response_chunks)
            self.add_to_history("assistant", full_response)
            return full_response
        except Exception as e:
            return f"错误: {str(e)}"

    def get_recent_messages(self, count):
        return self.conversation_history[-count:]

    def load_songs(self):
        with open('backend/data/songs.json', 'r', encoding='utf-8') as f:
            return json.load(f)

# 主函数用于测试
def main():
    chatbot = SparkChatBot()
    while True:
        user_input = input("您: ")
        if user_input.lower() in ['退出', 'exit']:
            break
        response = chatbot.chat(user_input)
        print(f"AI: {response}")

if __name__ == "__main__":
    main()

