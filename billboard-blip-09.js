    function blipReportPlay(flip, startIso, duration) { // <-- NEW
        const body = JSON.stringify([{ id: flip.id, start: startIso, duration: duration }]);
        (async function () {
            for (let attempt = 1; attempt <= 3; attempt++) {
                try {
                    const res = await fetch(BLIP_BRIDGE + '?path=player/report&site=' + encodeURIComponent(BLIP_SIGN_ID), {
                        method: 'POST',
                        headers: { 'Content-Type': 'text/plain;charset=utf-8' },
                        body: body
                    });
                    const data = await res.json();
                    if (data && data.ok === true) {
                        console.log('Blip: play reported for ' + flip.id);
                        return;
                    }
                    console.warn('Blip: report not accepted (try ' + attempt + '):', data);
                } catch (e) {
                    console.warn('Blip: report failed (try ' + attempt + '):', e);
                }
                await new Promise(r => setTimeout(r, 2000));
            }
        })();
    }

    function playBlipSlot(idx, item) { // <-- NEW
        if (!blipIsSlot(item)) return;
        const st = blipAsk[idx];
        delete blipAsk[idx];
        const slide = adSlideElements[idx];

        const restorePreview = () => {
            if (!slide) return;
            slide.innerHTML = '';
            slide.appendChild(buildSlideContent(item));
        };

        const now = Date.now();
        if (!st || st.state !== 'ready' || !st.flip) {
            restorePreview();
            console.log('Blip slot ' + (idx + 1) + ': no flip, showing preview');
            return;
        }
        const flip = st.flip;
        const startMs = flip.start ? Date.parse(flip.start) : now;
        const expMs = flip.expiration ? Date.parse(flip.expiration) : Infinity;
        if (now > expMs || now < startMs - 2000) {
            restorePreview();
            console.log('Blip slot ' + (idx + 1) + ': flip ' + flip.id + ' expired or not due, showing preview');
            return;
        }
        if (slide) {
            slide.innerHTML = '';
            const img = document.createElement('img');
            img.src = flip.url;
            img.setAttribute('referrerpolicy', 'no-referrer');
            slide.appendChild(img);
        }
        const startedIso = new Date().toISOString();
        console.log('Blip: playing ' + flip.id + ' at ' + startedIso);
        blipReportPlay(flip, startedIso, Math.round(displayInterval / 1000));
    }

    function rotateAds() {
        clearTimeout(rotationTimer);

        if (adSlideElements.length === 0) return;

        // <-- NEW: if a new playlist is waiting and the loop is about to wrap, switch now
        if (pendingQueue && (currentAdIndex + 1) % adSlideElements.length === 0) { // <-- NEW
            currentAdQueue = pendingQueue; // <-- NEW
            pendingQueue = null; // <-- NEW
            renderSlides(0); // <-- NEW
            return; // <-- NEW
        } // <-- NEW

        if (adSlideElements[currentAdIndex]) {
            const prevVideo = adSlideElements[currentAdIndex].querySelector('video');
            if (prevVideo) prevVideo.onended = null;
            adSlideElements[currentAdIndex].classList.remove('active');
        }

        currentAdIndex = (currentAdIndex + 1) % adSlideElements.length;

        if (adSlideElements[currentAdIndex]) {
            adSlideElements[currentAdIndex].classList.add('active');
        }

        setupActiveSlide();
    }

    function setupActiveSlide() {
        const activeItem = currentAdQueue[currentAdIndex];
        if (activeItem) {
            lastRotationAt = new Date().toISOString(); // <-- NEW
            logAdImpression(activeItem);
            countPlayForProof(activeItem);
            playBlipSlot(currentAdIndex, activeItem); // <-- NEW
            blipCheckUpcoming(); // <-- NEW
            scheduleNextRotation();
        }
    }

