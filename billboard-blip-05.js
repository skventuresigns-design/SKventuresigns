async function loadPlaylist(isBackgroundUpdate = false) {
       try {
        // NEW: Keep a separate last-known-good playlist for each location.
        const playlistCacheKey = `skBillboardPlaylistBlipTest_${activeTown}`; // <-- CHANGED
        let data;
        let loadedFromCache = false;

        try {
                data = await fetchFirestorePlaylist(activeTown);

            // NEW: Cache only a valid object/array response after JSON parsing.
            if (!data || (typeof data !== 'object')) {
                throw new Error('Playlist response was not valid JSON data');
            }

            // A storage failure must not stop a valid online playlist from playing.
            try {
                localStorage.setItem(playlistCacheKey, JSON.stringify(data));
            } catch (storageError) {
                console.warn('Could not save offline playlist copy:', storageError);
            }
        } catch (networkError) {
            // NEW: Fall back to the last successful playlist if the network fails.
            const savedPlaylist = localStorage.getItem(playlistCacheKey);
            if (!savedPlaylist) throw networkError;

            data = JSON.parse(savedPlaylist);
            loadedFromCache = true;
            console.warn('Using saved offline playlist:', networkError);
        }

        const locSource = data.locations || data;

       reportingEnabled =
            data.locationSettings?.[activeTown]?.reportingEnabled === true;
                    // <-- NEW: counting hours from the sheet (empty = count 24/7)
        try {
            const rawHours = data.locationSettings?.[activeTown]?.hoursJson || '';
            countingHours = rawHours ? JSON.parse(rawHours) : null;
        } catch (e) {
            countingHours = null;
        }

        let freshQueue = [];

        if (locSource && Array.isArray(locSource[activeTown])) {
            freshQueue = locSource[activeTown];
        } else if (locSource && typeof locSource === 'object') {
            const availableKey = Object.keys(locSource).find(
                k => k.replace(/[^a-z0-9]/g, '') === activeTown.replace(/[^a-z0-9]/g, '') // <-- CHANGED: compare both sides the same way
            );

            if (availableKey) freshQueue = locSource[availableKey];
        } else if (Array.isArray(data)) {
            freshQueue = data;
        }

        // Get today's date using this billboard's local time zone.
        let todayStr = '';

        try {
            const nowTz = new Date(
                new Date().toLocaleString('en-US', {
                    timeZone: targetTimeZone
                })
            );

            todayStr =
                `${nowTz.getFullYear()}-` +
                `${String(nowTz.getMonth() + 1).padStart(2, '0')}-` +
                `${String(nowTz.getDate()).padStart(2, '0')}`;
        } catch (e) {
            const now = new Date();

            todayStr =
                `${now.getFullYear()}-` +
                `${String(now.getMonth() + 1).padStart(2, '0')}-` +
                `${String(now.getDate()).padStart(2, '0')}`;
        }

        // Select the currently valid ad for each position.
        const parsedQueue = [];

        for (let position = 1; position <= slotCount; position++) { // <-- CHANGED: was 20
            const candidates = freshQueue
                .filter(item => Number(item.position) === position)
                .filter(item => {
                    const start = String(item.activeDate || '').trim();
                    const end = String(item.expirationDate || '').trim();

                    const hasStarted = !start || start <= todayStr;
                    const hasNotExpired = !end || end >= todayStr;

                    return hasStarted && hasNotExpired;
                })
                // If records overlap, prefer the one with the latest start date.
                .sort((a, b) =>
                    String(b.activeDate || '').localeCompare(
                        String(a.activeDate || '')
                    )
                );

            if (candidates.length > 0) {
                const item = candidates[0];

                // A Blip row = 1 Blip slot. It has no image URL of its own.
                const isBlipRow = String(item.adType || '').trim().toLowerCase() === 'blip'; // <-- NEW
                if (isBlipRow) { // <-- NEW
                    parsedQueue.push({ // <-- NEW
                        position: position,
                        blipSlot: true,
                        url: './preview.html',
                        offlineUrl: './images/Wanted.png',
                        type: 'html',
                        name: 'Blip Slot'
                    });
                    continue; // <-- NEW
                } // <-- NEW

                const cleanUrl =
                    item.imageUrl || item.url || item.image || '';

                if (cleanUrl) {
                    parsedQueue.push({
                       position: position,
                       url: cleanUrl,
                       type: detectMediaType(cleanUrl),
                       name: item.advertiser || item.name || 'Direct Local Ad',
                        adId: item.adId || '',
                        contractId: item.contractId || ''
            });

                    continue;
                }
            }

            // No currently active ad for this position: show the default page.
            parsedQueue.push({
                position: position,
                url: './preview.html',
                offlineUrl: './images/Wanted.png',
                type: 'html',
                name: 'S&K Default Display'
            });
        }

       const queueChanged = JSON.stringify(parsedQueue) !== JSON.stringify(currentAdQueue); // <-- NEW

        registerBillboardMediaCache(parsedQueue); // <-- CHANGED

            if (!isBackgroundUpdate) {
            currentAdQueue = parsedQueue; // <-- CHANGED
            renderSlides(0);
            } else if (queueChanged) { // <-- NEW
            pendingQueue = parsedQueue; // <-- NEW (switches at the end of the loop)
            } else { // <-- NEW
            pendingQueue = null; // <-- NEW
            } // <-- NEW

    } catch (e) {
        console.warn('Playlist load error:', e);
    }
}
