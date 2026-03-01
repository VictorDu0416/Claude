let display = document.getElementById('display');
let historyElement = document.getElementById('history');

function appendToDisplay(value) {
    if (display.value === '0' && value !== '.' && value !== 'sqrt(' && value !== 'sin(' && value !== 'cos(' && value !== 'tan(') {
        display.value = value;
    } else {
        display.value += value;
    }
    historyElement.textContent = '';
}

function clearDisplay() {
    display.value = '0';
    historyElement.textContent = '';
}

function deleteLast() {
    if (display.value.length > 1) {
        display.value = display.value.slice(0, -1);
    } else {
        display.value = '0';
    }
}

function toggleSign() {
    if (display.value && display.value !== '0') {
        if (display.value.startsWith('-')) {
            display.value = display.value.slice(1);
        } else {
            display.value = '-' + display.value;
        }
    }
}

async function calculate() {
    let expression = display.value;

    // Format expression for Python evaluation
    expression = expression.replace('÷', '/').replace('×', '*').replace('−', '-').replace(',', '.');

    try {
        const response = await fetch('/api/calc', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ expression: expression })
        });

        const data = await response.json();

        if (response.ok) {
            display.value = data.result;
            historyElement.textContent = `${data.expression} = ${data.result}`;
        } else {
            display.value = 'Error';
            historyElement.textContent = data.detail;
        }
    } catch (error) {
        display.value = 'Error';
        historyElement.textContent = 'Network error: ' + error.message;
    }
}

// Allow Enter key to calculate
document.addEventListener('keypress', function (event) {
    if (event.key === 'Enter') {
        calculate();
    }
});

// Allow backspace to delete
document.addEventListener('keydown', function (event) {
    if (event.key === 'Backspace') {
        event.preventDefault();
        deleteLast();
    }
});

// Handle number and operator input from keyboard
document.addEventListener('keydown', function (event) {
    const key = event.key;
    if (/^[0-9]$/.test(key)) {
        appendToDisplay(key);
    } else if (['+', '-', '*', '/'].includes(key)) {
        event.preventDefault();
        appendToDisplay(key === '/' ? '/' : key === '*' ? '*' : key);
    } else if (key === '.') {
        appendToDisplay('.');
    } else if (key === 'Escape') {
        clearDisplay();
    }
});