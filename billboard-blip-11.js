    function updateLocalTime() {
        const timeEl = document.getElementById('sk-time-val');
        const dateEl = document.getElementById('sk-date-val');
        if (!timeEl) return;
        
        let currentMin = new Date().getMinutes();

        try {
            const timeString = new Date().toLocaleTimeString('en-US', { timeZone: targetTimeZone, hour: '2-digit', minute:'2-digit', hour12: true });
            timeEl.innerText = timeString;

            if (dateEl) {
                const dateString = new Date().toLocaleDateString('en-US', { timeZone: targetTimeZone, weekday: 'short', month: 'short', day: 'numeric' });
                dateEl.innerText = dateString;
            }
            
            const tzDate = new Date(new Date().toLocaleString('en-US', { timeZone: targetTimeZone }));
            currentMin = tzDate.getMinutes();
        } catch (e) {
            timeEl.innerText = new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit', hour12: true});
            if (dateEl) {
                dateEl.innerText = new Date().toLocaleDateString([], {weekday: 'short', month: 'short', day: 'numeric'});
            }
        }

        let currentTenMin = Math.floor(currentMin / 10);

        if (currentTenMinTracker !== currentTenMin) {
            const isInitialLoad = (currentTenMinTracker === null);
            currentTenMinTracker = currentTenMin;
            
            if (isInitialLoad) {
                const logoGroup = document.querySelector('.sk-logo-group');
                const phoneDiv = document.querySelector('.sk-bottom-phone');
                const infoStack = document.querySelector('.sk-info-stack');
                
                if (logoGroup && phoneDiv && infoStack) {
                    const layouts = [
                        { logo: 1, phone: 2, info: 3 },
                        { logo: 2, phone: 3, info: 1 },
                        { logo: 3, phone: 1, info: 2 },
                        { logo: 3, phone: 2, info: 1 },
                        { logo: 2, phone: 1, info: 3 },
                        { logo: 1, phone: 3, info: 2 } 
                    ];
                    const currentLayout = layouts[currentTenMin % 6];
                    
                    function applyLayout(el, order) {
                        el.style.order = order;
                        if (order === 1) el.style.justifyContent = 'flex-start';
                        else if (order === 2) el.style.justifyContent = 'center';
                        else if (order === 3) el.style.justifyContent = 'flex-end';
                    }
                    applyLayout(logoGroup, currentLayout.logo);
                    applyLayout(phoneDiv, currentLayout.phone);
                    applyLayout(infoStack, currentLayout.info);
                }
            } else {
                updateTenMinSwap(currentTenMin);
            }
        }
    }

    function initBillboard() {
        startBillboardConnectionMonitor();

        if (typeof lucide !== 'undefined') lucide.createIcons();
        syncTimeTheme();
        fetchWeather();
        loadPlaylist(false);

        updateLocalTime();
        setInterval(updateLocalTime, 1000);
        setInterval(fetchWeather, 600000);
        setInterval(() => loadPlaylist(true), 300000);
        startProofOfPlaySender();
        startHeartbeat(); // <-- NEW
        setInterval(syncTimeTheme, 300000);

    }

    if (document.readyState === "complete" || document.readyState === "interactive") {
        initBillboard();
    } else {
        document.addEventListener("DOMContentLoaded", initBillboard);
    }
