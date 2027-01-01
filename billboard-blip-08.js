function startBillboardConnectionMonitor() {
    async function checkConnection() {
        let isAvailable = false;

        try {
            // This is a normal fetch request, not a page navigation.
            // The service worker will let it reach the actual website.
            const response = await fetch(
                 window.location.pathname + '?connectionCheck=' + Date.now(), // <-- CHANGED
                {
                    method: 'GET',
                    cache: 'no-store'
                }
            );

            isAvailable = response.ok;
        } catch (error) {
            isAvailable = false;
        }

        if (isAvailable !== billboardInternetAvailable) {
            billboardInternetAvailable = isAvailable;

            console.log(
                isAvailable
                    ? 'Internet connection restored.'
                    : 'Internet connection unavailable. Using offline display.'
            );

            refreshDefaultSlidesForConnection();
        }
    }

    // React immediately to the browser's connection signals.
    window.addEventListener('offline', () => {
        if (billboardInternetAvailable !== false) {
            billboardInternetAvailable = false;
            console.log('Computer reports offline. Using offline display.');
            refreshDefaultSlidesForConnection();
        }
    });

    window.addEventListener('online', checkConnection);

    // Check now, then continue checking every 15 seconds.
    checkConnection();
    setInterval(checkConnection, 15000);
}



    // ===== BLIP (test page): ask for 1 flip, show it, report the play ===== // <-- NEW
    let blipAsk = {}; // queue index -> { state: 'asking' | 'ready' | 'none', flip } // <-- NEW

    function blipIsSlot(item) { // <-- NEW
        return !!(item && item.blipSlot);
    }

    async function blipRequestFlip(idx, startMs) { // <-- NEW
        if (blipAsk[idx]) return;
        blipAsk[idx] = { state: 'asking', flip: null };
        try {
            let askUrl = BLIP_BRIDGE + '?path=player/ask&site=' + encodeURIComponent(BLIP_SIGN_ID); // <-- NEW
            if (startMs) askUrl += '&start=' + encodeURIComponent(new Date(startMs).toISOString()); // <-- NEW: send the slot start time
            const res = await fetch(askUrl, { cache: 'no-store' }); // <-- CHANGED: use askUrl
            const data = await res.json();
            if (!data || data.ok !== true || !data.flip) {
                blipAsk[idx] = { state: 'none', flip: null };
                console.log('Blip: no flip for slot ' + (idx + 1) + ' (' + ((data && data.reason) || 'unknown') + ')');
                return;
            }
            const flip = data.flip;
            // Download the picture now, so it shows at once when the slot starts.
            await new Promise(resolve => {
                const pre = new Image();
                pre.onload = resolve;
                pre.onerror = resolve;
                pre.src = flip.url;
            });
            blipAsk[idx] = { state: 'ready', flip: flip };
            console.log('Blip: flip ready for slot ' + (idx + 1) + ': ' + flip.id);
        } catch (e) {
            blipAsk[idx] = { state: 'none', flip: null };
            console.warn('Blip ask failed:', e);
        }
    }

    function blipCheckUpcoming() { // <-- NEW
        const n = currentAdQueue.length;
        if (!n) return;
        const baseMs = Date.parse(lastRotationAt || '') || Date.now(); // <-- NEW: time the current slide started
        for (let k = 1; k <= 3; k++) {
            if (k * displayInterval > BLIP_LEAD_MS + 500) break;
            const idx = (currentAdIndex + k) % n;
            const item = currentAdQueue[idx];
            if (item && item.type === 'video') break; // play length is not known, so stop looking ahead
            if (blipIsSlot(item) && !blipAsk[idx]) blipRequestFlip(idx, baseMs + k * displayInterval); // <-- NEW: slot start time
        }
    }

