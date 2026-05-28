const chatBox = document.getElementById('chatBox');
const questionInput = document.getElementById('questionInput');
const sendButton = document.getElementById('sendButton');
const statusText = document.getElementById('statusText');

function addMessage(text, role) {
  const div = document.createElement('div');
  div.className = `message ${role}`;
  const bubble = document.createElement('div');
  bubble.className = 'bubble';
  bubble.textContent = text;
  div.appendChild(bubble);
  chatBox.appendChild(div);
  chatBox.scrollTop = chatBox.scrollHeight;
}

async function sendQuestion() {
  const question = questionInput.value.trim();
  if (!question) return;

  addMessage(question, 'user');
  questionInput.value = '';
  questionInput.disabled = true;
  sendButton.disabled = true;
  statusText.textContent = 'Thinking...';

  try {
    const response = await fetch('/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: question })
    });

    if (!response.ok) {
      throw new Error('Server returned ' + response.status);
    }

    const data = await response.json();
    addMessage(data.reply || 'No reply received.', 'bot');
    statusText.textContent = 'Ready.';
  } catch (error) {
    addMessage('Error: ' + error.message, 'bot');
    statusText.textContent = 'Request failed.';
  } finally {
    questionInput.disabled = false;
    sendButton.disabled = false;
    questionInput.focus();
  }
}

sendButton.addEventListener('click', sendQuestion);
questionInput.addEventListener('keydown', (event) => {
  if (event.key === 'Enter') {
    event.preventDefault();
    sendQuestion();
  }
});

questionInput.focus();
