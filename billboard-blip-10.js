    async function fetchWeather() {
        try {
            const url = `https://api.open-meteo.com/v1/forecast?latitude=${activeLocation.lat}&longitude=${activeLocation.lon}&current=temperature_2m,apparent_temperature,is_day&temperature_unit=fahrenheit&timezone=auto`;
            const res = await fetch(url);
            const data = await res.json();
            if (data.timezone) targetTimeZone = data.timezone;
            if (data.current && data.current.is_day !== undefined) isNightTimeSolar = (data.current.is_day === 0);
            
            const tempVal = Math.round(data.current.temperature_2m);
            updateWeatherUI(tempVal);
            syncTimeTheme();
        } catch(e) {}
    }

    function updateWeatherUI(temp) {
        const tempDisplay = document.getElementById('sk-temp-val');
        if (tempDisplay) {
            tempDisplay.innerText = `${temp}°`;
            let tempColor = "#ffffff";
            if (temp <= 32) tempColor = "#00f2ff"; 
            else if (temp <= 50) tempColor = "#0ea5e9"; 
            else if (temp <= 75) tempColor = "#FAC429"; 
            else if (temp <= 90) tempColor = "#f97316"; 
            else tempColor = "#ef4444"; 
            tempDisplay.style.color = tempColor;
        }
    }

    function updateTenMinSwap(tenMinBlock) {
        const logoGroup = document.querySelector('.sk-logo-group');
        const phoneDiv = document.querySelector('.sk-bottom-phone');
        const infoStack = document.querySelector('.sk-info-stack');
        
        if (!logoGroup || !phoneDiv || !infoStack) return;

        logoGroup.style.opacity = '0';
        phoneDiv.style.opacity = '0';
        infoStack.style.opacity = '0';
        
        setTimeout(() => {
            const layouts = [
                { logo: 1, phone: 2, info: 3 },
                { logo: 2, phone: 3, info: 1 },
                { logo: 1, phone: 3, info: 2 },
                { logo: 3, phone: 2, info: 1 },
                { logo: 2, phone: 1, info: 3 },
                { logo: 1, phone: 3, info: 2 }
            ];
            
            const currentLayout = layouts[tenMinBlock % 6];
            
            function applyLayout(el, order) {
                el.style.order = order;
                if (order === 1) el.style.justifyContent = 'flex-start';
                else if (order === 2) el.style.justifyContent = 'center';
                else if (order === 3) el.style.justifyContent = 'flex-end';
            }

            applyLayout(logoGroup, currentLayout.logo);
            applyLayout(phoneDiv, currentLayout.phone);
            applyLayout(infoStack, currentLayout.info);

            logoGroup.style.opacity = '1';
            phoneDiv.style.opacity = '1';
            infoStack.style.opacity = '1';
        }, 500);
    }

