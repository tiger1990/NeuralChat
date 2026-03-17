// State
let messages = [];
let isLoading = false;

// DOM
const welcomeScreen = document.getElementById('welcomeScreen');
const messagesContainer = document.getElementById('messagesContainer');
const loadingIndicator = document.getElementById('loadingIndicator');
const messagesEnd = document.getElementById('messagesEnd');
const clearBtn = document.getElementById('clearBtn');
const chatForm = document.getElementById('chatForm');
const messageInput = document.getElementById('messageInput');
const modelSelect = document.getElementById('modelSelect');
const sendButton = document.getElementById('sendButton');
const sendIcon = document.getElementById('sendIcon');
const loadingSpinner = document.getElementById('loadingSpinner');
const mobileMenuBtn = document.getElementById('mobileMenuBtn');
const sidebarOverlay = document.getElementById('sidebarOverlay');
const sidebar = document.querySelector('.sidebar');
const sidebarModelName = document.getElementById('sidebarModelName');
const newChatBtn = document.getElementById('newChatBtn');

document.addEventListener('DOMContentLoaded', () => {
    setupEventListeners();
    updateSendButton();
});

function setupEventListeners() {
    chatForm.addEventListener('submit', handleSubmit);
    clearBtn.addEventListener('click', clearChat);
    newChatBtn.addEventListener('click', clearChat);
    messageInput.addEventListener('input', handleInputChange);
    messageInput.addEventListener('keydown', handleKeyDown);
    modelSelect.addEventListener('change', () => {
        sidebarModelName.textContent = modelSelect.options[modelSelect.selectedIndex].text;
    });
    mobileMenuBtn.addEventListener('click', toggleSidebar);
    sidebarOverlay.addEventListener('click', closeSidebar);
}

function toggleSidebar() {
    sidebar.classList.toggle('open');
    sidebarOverlay.classList.toggle('open');
}
function closeSidebar() {
    sidebar.classList.remove('open');
    sidebarOverlay.classList.remove('open');
}

function useChip(el) {
    messageInput.value = el.textContent;
    autoResizeTextarea();
    updateSendButton();
    messageInput.focus();
}
window.useChip = useChip;

function handleSubmit(e) {
    e.preventDefault();
    const content = messageInput.value.trim();
    const model = modelSelect.value;
    if (!content || isLoading) return;
    sendMessage(content, model);
}

function handleKeyDown(e) {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        handleSubmit(e);
    }
}

function handleInputChange() {
    autoResizeTextarea();
    updateSendButton();
}

function autoResizeTextarea() {
    messageInput.style.height = 'auto';
    messageInput.style.height = Math.min(messageInput.scrollHeight, 160) + 'px';
}

function updateSendButton() {
    sendButton.disabled = !messageInput.value.trim() || isLoading;
}

async function sendMessage(content, model) {
    messages.push({ id: Date.now().toString(), content, type: 'user', timestamp: new Date() });
    renderMessage(messages[messages.length - 1]);

    messageInput.value = '';
    messageInput.style.height = 'auto';
    hideWelcome();
    clearBtn.style.display = 'flex';
    setLoading(true);

    try {
        const res = await fetch('/generate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: content, model })
        });
        const data = await res.json();

        const aiMsg = {
            id: (Date.now() + 1).toString(),
            content: data.error ? `Error: ${data.error}` : data.response,
            type: 'ai',
            model: modelSelect.options[modelSelect.selectedIndex].text,
            duration: data.duration,
            timestamp: new Date()
        };
        messages.push(aiMsg);
        renderMessage(aiMsg);
    } catch (err) {
        const errMsg = {
            id: (Date.now() + 1).toString(),
            content: `Error: ${err.message}`,
            type: 'ai',
            model: modelSelect.options[modelSelect.selectedIndex].text,
            timestamp: new Date()
        };
        messages.push(errMsg);
        renderMessage(errMsg);
    } finally {
        setLoading(false);
    }
}

function renderMessage(msg) {
    const row = document.createElement('div');
    row.className = `message-row ${msg.type}`;

    const d = msg.timestamp;
    const day = String(d.getDate()).padStart(2, '0');
    const month = String(d.getMonth() + 1).padStart(2, '0');
    const year = d.getFullYear();
    const hours = String(d.getHours()).padStart(2, '0');
    const mins = String(d.getMinutes()).padStart(2, '0');
    const time = `${day}/${month}/${year}, ${hours}:${mins}`;

    const avatarHtml = msg.type === 'user'
        ? `<div class="user-avatar-sm"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg></div>`
        : `<div class="ai-avatar-sm"><svg width="12" height="12" viewBox="0 0 24 24" fill="none"><path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></div>`;

    const modelBadge = msg.model ? `<span class="meta-model">${msg.model}</span>` : '';
    const duration = msg.duration ? `<span>${msg.duration.toFixed(2)}s</span>` : '';

    row.innerHTML = `
        <div class="message-group">
            <div class="message-meta">
                ${avatarHtml}
                <span class="meta-name">${msg.type === 'user' ? 'You' : 'Neural'}</span>
                ${modelBadge}
            </div>
            <div class="message-bubble">${escapeHtml(msg.content)}</div>
            <div class="message-stats">
                <span>${time}</span>
                ${duration}
            </div>
        </div>
    `;

    messagesContainer.appendChild(row);
    scrollToBottom();
}

function escapeHtml(text) {
    return text
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
}

function setLoading(loading) {
    isLoading = loading;
    updateSendButton();
    messageInput.disabled = loading;
    loadingIndicator.style.display = loading ? 'flex' : 'none';
    sendIcon.style.display = loading ? 'none' : 'block';
    loadingSpinner.style.display = loading ? 'block' : 'none';
    if (loading) scrollToBottom();
}

function hideWelcome() {
    welcomeScreen.style.display = 'none';
}

function clearChat() {
    messages = [];
    messagesContainer.innerHTML = '';
    welcomeScreen.style.display = 'flex';
    clearBtn.style.display = 'none';
    setLoading(false);
    updateSendButton();
    closeSidebar();
}

function scrollToBottom() {
    messagesEnd?.scrollIntoView({ behavior: 'smooth' });
}