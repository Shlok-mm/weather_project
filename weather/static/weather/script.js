document.addEventListener("DOMContentLoaded", function () {
    const drawer = document.getElementById('settings-drawer');
    const toggleBtn = document.getElementById('settings-btn');
    const unitToggle = document.getElementById('unit-toggle');
    const closeBtn = document.getElementById('close-drawer');

    if (toggleBtn) {
        toggleBtn.addEventListener('click', () => {
            drawer.classList.toggle('open');
        });
    }
    if (closeBtn) {
        closeBtn.addEventListener('click', () => {
            drawer.classList.remove('open');
        });
    }

    // On load, check for session unit
    const savedUnit = sessionStorage.getItem('unit');
    if (savedUnit === 'F') {
        unitToggle.checked = true;
        convertAllToFahrenheit();
    }

    if (unitToggle) {
        unitToggle.addEventListener('change', () => {
            if (unitToggle.checked) {
                convertAllToFahrenheit();
                sessionStorage.setItem('unit', 'F');
            } else {
                convertAllToCelsius();
                sessionStorage.setItem('unit', 'C');
            }
        });
    }

    function convertAllToFahrenheit() {
        // Forecast cards
        document.querySelectorAll('strong').forEach(el => {
            const match = el.innerText.match(/(-?\d+)\s*°C/);
            if (match) {
                const c = parseInt(match[1]);
                const f = Math.round((c * 9 / 5) + 32);
                el.innerText = `${f}°F`;
            }
        });

        // Main card
        const mainTemp = document.querySelector('.main-temp');
        if (mainTemp) {
            const c = parseFloat(mainTemp.dataset.temp);
            const f = Math.round((c * 9 / 5) + 32);
            mainTemp.textContent = `${f}°F`;
        }
    }

    function convertAllToCelsius() {
        // Forecast cards
        document.querySelectorAll('strong').forEach(el => {
            const match = el.innerText.match(/(-?\d+)\s*°F/);
            if (match) {
                const f = parseInt(match[1]);
                const c = Math.round((f - 32) * 5 / 9);
                el.innerText = `${c}°C`;
            }
        });

        // Main card
        const mainTemp = document.querySelector('.main-temp');
        if (mainTemp) {
            const c = parseFloat(mainTemp.dataset.temp);
            mainTemp.textContent = `${c}°C`;
        }
    }
});
