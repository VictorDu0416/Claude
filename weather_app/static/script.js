const weatherForm = document.getElementById('weatherForm');
const cityInput = document.getElementById('cityInput');
const errorMsg = document.getElementById('errorMsg');
const loadingMsg = document.getElementById('loadingMsg');
const weatherResult = document.getElementById('weatherResult');

weatherForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const city = cityInput.value.trim();
    if (!city) {
        errorMsg.textContent = 'Please enter a city name';
        return;
    }

    // Clear previous messages and show loading
    errorMsg.textContent = '';
    weatherResult.classList.add('hidden');
    loadingMsg.classList.remove('hidden');

    try {
        const response = await fetch('/api/weather', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ city: city })
        });

        const data = await response.json();

        if (!response.ok) {
            errorMsg.textContent = data.error || 'Failed to fetch weather';
            loadingMsg.classList.add('hidden');
            return;
        }

        // Display weather data
        document.getElementById('locationName').textContent = data.city;
        document.getElementById('locationCountry').textContent = data.country || 'Unknown';
        document.getElementById('temperature').textContent = Math.round(data.temperature) + '°C';
        document.getElementById('condition').textContent = data.condition;
        document.getElementById('weatherIcon').textContent = data.icon;
        document.getElementById('humidity').textContent = data.humidity + '%';
        document.getElementById('windSpeed').textContent = data.wind_speed.toFixed(1) + ' km/h';
        document.getElementById('coordinates').textContent = 
            data.latitude.toFixed(2) + ', ' + data.longitude.toFixed(2);

        loadingMsg.classList.add('hidden');
        weatherResult.classList.remove('hidden');
    } catch (error) {
        errorMsg.textContent = 'Network error: ' + error.message;
        loadingMsg.classList.add('hidden');
    }
});

// Allow Enter key to submit
cityInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        weatherForm.dispatchEvent(new Event('submit'));
    }
});