// Config
const API_URL = '/api/rates/stocks';
const CHAT_API_URL = '/api/chat';
const UPDATE_INTERVAL = 3000;

// Currency Formatters
const formatters = new Proxy({}, {
    get: function(target, name) {
        if (!target[name]) {
            try {
                target[name] = new Intl.NumberFormat('en-US', { style: 'currency', currency: name, maximumSignificantDigits: 8 });
            } catch (e) {
                target[name] = new Intl.NumberFormat('en-US'); // Fallback
            }
        }
        return target[name];
    }
});

const fullNames = {
    USD: "US Dollar", EUR: "Euro", GBP: "British Pound", JPY: "Japanese Yen",
    CAD: "Canadian Dollar", AUD: "Australian Dollar", CHF: "Swiss Franc",
    CNH: "Chinese Yuan", INR: "Indian Rupee", PKR: "Pakistani Rupee",
    AED: "UAE Dirham", SAR: "Saudi Riyal", QAR: "Qatari Riyal", ZAR: "South African Rand",
    BRL: "Brazilian Real", RUB: "Russian Ruble", TRY: "Turkish Lira", MXN: "Mexican Peso",
    SGD: "Singapore Dollar", NZD: "New Zealand Dollar", HKD: "Hong Kong Dollar", KRW: "South Korean Won",
    SEK: "Swedish Krona", NOK: "Norwegian Krone", DKK: "Danish Krone", MYR: "Malaysian Ringgit",
    THB: "Thai Baht", IDR: "Indonesian Rupiah", PHP: "Philippine Peso", VND: "Vietnamese Dong",
    EGP: "Egyptian Pound", NGN: "Nigerian Naira", KES: "Kenyan Shilling", ARS: "Argentine Peso",
    CLP: "Chilean Peso", COP: "Colombian Peso", PEN: "Peruvian Sol", PLN: "Polish Zloty",
    HUF: "Hungarian Forint", CZK: "Czech Koruna", ILS: "Israeli New Shekel", KWD: "Kuwaiti Dinar",
    BHD: "Bahraini Dinar", OMR: "Omani Rial", JOD: "Jordanian Dinar", LBP: "Lebanese Pound",
    BDT: "Bangladeshi Taka", LKR: "Sri Lankan Rupee", NPR: "Nepalese Rupee", AFN: "Afghan Afghani"
};

let previousRates = {};
const ratesContainer = document.getElementById('rates-container');

// --- Rates Logic ---
async function fetchRates() {
    try {
        const response = await fetch(API_URL);
        if (!response.ok) throw new Error('Network ok was not true');
        const data = await response.json();
        updateUI(data.rates);
    } catch (error) {
        console.error("Error fetching rates:", error);
    }
}

function updateUI(rates) {
    if (Object.keys(previousRates).length === 0) {
        ratesContainer.innerHTML = '';
        rates.forEach(rate => {
            const card = createCard(rate);
            ratesContainer.appendChild(card);
            previousRates[rate.currency] = rate;
        });
        return;
    }

    rates.forEach(rate => {
        const prev = previousRates[rate.currency];
        if (prev && prev.price !== rate.price) {
            updateCard(rate, prev);
            previousRates[rate.currency] = rate;
        }
    });
}

function createCard(rate) {
    const formatter = formatters[rate.currency] || new Intl.NumberFormat('en-US');
    const formattedPrice = formatter.format(rate.price);
    const fullName = fullNames[rate.currency] || rate.currency;
    
    const div = document.createElement('div');
    div.className = 'rate-card';
    div.id = `card-${rate.currency}`;
    
    div.innerHTML = `
        <div class="card-header">
            <div class="currency-info">
                <div class="currency-flag">${rate.currency.slice(0, 2)}</div>
                <div>
                    <div class="currency-name">${rate.currency}</div>
                    <div class="currency-fullname">${fullName}</div>
                </div>
            </div>
        </div>
        <div class="price-container">
            <div class="price" id="price-${rate.currency}">${formattedPrice}</div>
        </div>
        <div class="change-indicator change-up" id="change-${rate.currency}">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <polyline points="23 6 13.5 15.5 8.5 10.5 1 18"></polyline>
                <polyline points="17 6 23 6 23 12"></polyline>
            </svg>
            <span>+0.00%</span>
        </div>
    `;
    return div;
}

function updateCard(newRate, oldRate) {
    const card = document.getElementById(`card-${newRate.currency}`);
    const priceEl = document.getElementById(`price-${newRate.currency}`);
    const changeEl = document.getElementById(`change-${newRate.currency}`);
    
    if (!card || !priceEl || !changeEl) return;

    const formatter = formatters[newRate.currency] || new Intl.NumberFormat('en-US');
    priceEl.innerText = formatter.format(newRate.price);
    
    const diff = newRate.price - oldRate.price;
    const isUp = diff >= 0;
    const percentChange = ((Math.abs(diff) / oldRate.price) * 100).toFixed(4);
    
    card.classList.remove('flash-up', 'flash-down');
    void card.offsetWidth; // Trigger reflow
    card.classList.add(isUp ? 'flash-up' : 'flash-down');
    
    changeEl.className = `change-indicator ${isUp ? 'change-up' : 'change-down'}`;
    changeEl.innerHTML = `
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            ${isUp 
                ? '<polyline points="23 6 13.5 15.5 8.5 10.5 1 18"></polyline><polyline points="17 6 23 6 23 12"></polyline>' 
                : '<polyline points="23 18 13.5 8.5 8.5 13.5 1 6"></polyline><polyline points="17 18 23 18 23 12"></polyline>'
            }
        </svg>
        <span>${isUp ? '+' : '-'}${percentChange}%</span>
    `;
}

// Initial fetch and start interval
fetchRates();
setInterval(fetchRates, UPDATE_INTERVAL);


// --- Chatbot Logic ---
const chatToggle = document.getElementById('chat-toggle');
const chatWindow = document.getElementById('chat-window');
const chatClose = document.getElementById('chat-close');
const chatInput = document.getElementById('chat-input');
const chatSend = document.getElementById('chat-send');
const chatMessages = document.getElementById('chat-messages');

chatToggle.addEventListener('click', () => {
    chatWindow.classList.toggle('hidden');
    if (!chatWindow.classList.contains('hidden')) chatInput.focus();
});

chatClose.addEventListener('click', () => {
    chatWindow.classList.add('hidden');
});

function appendMessage(text, sender) {
    const div = document.createElement('div');
    div.className = `message ${sender}-message`;
    div.innerText = text;
    chatMessages.appendChild(div);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

async function sendMessage() {
    const text = chatInput.value.trim();
    if (!text) return;

    // Add user message
    appendMessage(text, 'user');
    chatInput.value = '';

    // Simulate typing indicator
    const typingId = 'typing-' + Date.now();
    const typingDiv = document.createElement('div');
    typingDiv.className = 'message ai-message';
    typingDiv.id = typingId;
    typingDiv.innerText = 'typing...';
    chatMessages.appendChild(typingDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;

    try {
        const response = await fetch(CHAT_API_URL, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: text, domain: 'stocks' })
        });
        const data = await response.json();
        
        // Remove typing and add real response
        document.getElementById(typingId).remove();
        appendMessage(data.reply, 'ai');
    } catch (error) {
        console.error("Chat error:", error);
        document.getElementById(typingId).remove();
        appendMessage("Sorry, I am having trouble connecting to my central servers right now.", 'ai');
    }
}

chatSend.addEventListener('click', sendMessage);
chatInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') sendMessage();
});
