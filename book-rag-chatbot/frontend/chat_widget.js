const BASE_URL = 'http://localhost:8000'; // Change to your backend

const messagesEl = document.getElementById('messages');
const questionEl = document.getElementById('question');
const sendBtn = document.getElementById('send');
const askSelBtn = document.getElementById('askSelected');

function addMessage(text, role='assistant'){
  const div = document.createElement('div');
  div.className = 'message ' + role;
  div.textContent = text;
  messagesEl.appendChild(div);
}

async function sendQuery(question, selectedText=null){
  addMessage(question, 'user');
  const payload = { question, selected_text: selectedText };
  const res = await fetch(`${BASE_URL}/query`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  });
  const data = await res.json();
  addMessage(data.answer, 'assistant');
}

sendBtn.addEventListener('click', () => {
  const q = questionEl.value;
  if (!q) return;
  sendQuery(q);
});

askSelBtn.addEventListener('click', () => {
  const selection = window.getSelection().toString();
  const q = questionEl.value || 'Please summarize the selection.';
  if (!selection) {
    alert('Please highlight text in the book to ask about it');
    return;
  }
  sendQuery(q, selection);
});

// optional: auto-scroll messages
const observer = new MutationObserver(() => messagesEl.scrollTop = messagesEl.scrollHeight);
observer.observe(messagesEl, {childList: true});
