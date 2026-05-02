from flask import Flask, request, jsonify, send_from_directory
import os
from spark_chat_interactive import SparkChatBot
import logging
import sys

# 配置日志
logging.basicConfig(filename='chat_log.log', level=logging.INFO, 
                    format='%(asctime)s - %(levelname)s - %(message)s')

# 添加控制台处理器
console_handler = logging.StreamHandler(sys.stdout)
console_handler.setLevel(logging.INFO)
console_formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
console_handler.setFormatter(console_formatter)
logging.getLogger('').addHandler(console_handler)

app = Flask(__name__, static_folder='../frontend')
spark_chatbot = SparkChatBot()

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    if path != 'favicon.ico':
        return send_from_directory(app.static_folder, path)
    else:
        return '', 204

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get('message')
    if not user_input:
        logging.error("缺少消息内容")
        print("错误: 缺少消息内容", file=sys.stderr)
        return jsonify({"error": "缺少消息内容"}), 400
    
    logging.info(f"用户输入: {user_input}")
    print(f"用户输入: {user_input}", file=sys.stdout)
    
    try:
        response = spark_chatbot.chat(user_input)
        logging.info(f"API响应: {response}")
        print(f"API响应: {response}", file=sys.stdout)
        return jsonify({"response": response}), 200
    except Exception as e:
        error_message = str(e)
        logging.error(f"发生错误: {error_message}")
        print(f"错误: {error_message}", file=sys.stderr)
        return jsonify({"error": error_message}), 500

@app.route('/save_conversation', methods=['POST'])
def save_conversation():
    try:
        filename = spark_chatbot.save_conversation()
        return jsonify({"message": f"对话已保存到 {filename}"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/load_conversation', methods=['POST'])
def load_conversation():
    filename = request.json.get('filename')
    if not filename:
        return jsonify({"error": "缺少文件名"}), 400
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            conversation = f.read()
        return jsonify({"conversation": conversation}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/get_recent_conversations', methods=['GET'])
def get_recent_conversations():
    try:
        recent_messages = spark_chatbot.get_recent_messages(10)  # 获取最近10条消息
        return jsonify({"conversations": recent_messages}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5007)
