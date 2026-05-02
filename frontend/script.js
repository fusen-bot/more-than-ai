function initAIChat() {
    const chatContainer = document.getElementById('chat-container');
    const chatMessages = document.getElementById('chat-messages');
    const userInput = document.getElementById('user-input');
    const sendButton = document.getElementById('send-message');

    sendButton.addEventListener('click', sendMessage);
    sendButton.addEventListener('click', sendMessage);
    userInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });

    function sendMessage() {
        const message = userInput.value.trim();
        if (message) {
            addMessage('user', message);
            
            fetch('/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ message: message }),
            })
            .then(response => response.json())
            .then(data => {
                console.log('API响应:', data); // 添加这行
                if (data.response) {
                    const formattedResponse = formatResponse(data.response);
                    addMessage('ai', formattedResponse);
                } else if (data.error) {
                    addMessage('error', '错误: ' + data.error);
                }
                // 确保聊天容器滚动到底部
                chatMessages.scrollTop = chatMessages.scrollHeight;
            })
            .catch(error => {
                console.error('API错误:', error);
                addMessage('error', '发生错误: ' + error.message);
            });
            
            userInput.value = ''; // 清空输入框
        }
    }

    function formatResponse(response) {
        return marked.parse(response);
    }

    function addMessage(type, content) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${type}`;
        
        let icon = '';
        if (type === 'user') {
            icon = '👤';
        } else if (type === 'ai') {
            icon = '🤖';
        }
        
        messageDiv.innerHTML = `
            <span class="message-icon">${icon}</span>
            <span class="message-content">${content}</span>
        `;
        
        chatMessages.appendChild(messageDiv);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }
}

document.addEventListener('DOMContentLoaded', initAIChat);

function getRecentConversations() {
    fetch('/get_recent_conversations')
        .then(response => response.json())
        .then(data => {
            if (data.conversations) {
                showDanmaku(data.conversations);
            }
        })
        .catch(error => console.error('获取历史会话失败:', error));
}

function showDanmaku(messages) {
    const danmakuContainer = document.createElement('div');
    danmakuContainer.className = 'danmaku-container';
    document.body.appendChild(danmakuContainer);

    messages.forEach((msg, index) => {
        setTimeout(() => {
            const danmaku = document.createElement('div');
            danmaku.className = 'danmaku';
            danmaku.textContent = msg.content.substring(0, 20) + '...';  // 显示前20个字符
            danmaku.style.top = `${Math.random() * 80}%`;
            danmakuContainer.appendChild(danmaku);

            setTimeout(() => danmaku.remove(), 5000);  // 5秒后移除弹幕
        }, index * 500);  // 每0.5秒显示一条弹幕
    });

    setTimeout(() => danmakuContainer.remove(), messages.length * 500 + 5000);
}
