function buildSlideContent(item) { // <-- NEW
    if (!sidesMode) return createMediaNode(item); // <-- NEW
    const wrap = document.createElement('div'); // <-- NEW
    wrap.style.cssText = 'display:flex;flex-direction:column;width:100%;height:100%;'; // <-- CHANGED
    for (let i = 0; i < 2; i++) { // <-- NEW
        const half = document.createElement('div'); // <-- NEW
        half.style.cssText = 'width:100%;height:50%;position:relative;overflow:hidden;'; // <-- CHANGED
        half.appendChild(createMediaNode(item)); // <-- NEW
        wrap.appendChild(half); // <-- NEW
    } // <-- NEW
    return wrap; // <-- NEW
} // <-- NEW


    function renderSlides(startIndex = 0) {
        const viewport = document.getElementById('sk-ad-viewport');
        if (!viewport || currentAdQueue.length === 0) return;
        
        viewport.innerHTML = '';
        adSlideElements = [];
        blipAsk = {}; // <-- NEW: new queue, forget old asks
        currentAdIndex = (startIndex < currentAdQueue.length) ? startIndex : 0;

        currentAdQueue.forEach((item, idx) => {
            const slide = document.createElement('div');
            slide.className = `sk-ad-slide ${idx === currentAdIndex ? 'active' : ''}`;
            slide.appendChild(buildSlideContent(item)); // <-- CHANGED
            viewport.appendChild(slide);
            adSlideElements.push(slide);
        });

        setupActiveSlide();
    }

    function updateSlidesSilently() {
        const viewport = document.getElementById('sk-ad-viewport');
        if (!viewport || currentAdQueue.length === 0) return;

        if (currentAdIndex >= currentAdQueue.length) {
            currentAdIndex = 0;
        }

        viewport.innerHTML = '';
        adSlideElements = [];

        currentAdQueue.forEach((item, idx) => {
            const slide = document.createElement('div');
            slide.className = `sk-ad-slide ${idx === currentAdIndex ? 'active' : ''}`;
            slide.appendChild(buildSlideContent(item)); // <-- CHANGED
            viewport.appendChild(slide);
            adSlideElements.push(slide);
        });
    }

    
function refreshDefaultSlidesForConnection() {
    currentAdQueue.forEach((item, idx) => {
        // Refresh every preview slide, not just generated default slots.
        if (!isPreviewItem(item) && !item.offlineUrl) return;

        const slide = adSlideElements[idx];
        if (!slide) return;

        slide.innerHTML = '';
        slide.appendChild(buildSlideContent(item)); // <-- CHANGED
    });
}


       function scheduleNextRotation() {
        clearTimeout(rotationTimer);
        const activeItem = currentAdQueue[currentAdIndex];
        const activeSlide = adSlideElements[currentAdIndex];

        if (!activeItem || !activeSlide) return;

        if (activeItem.type === 'video') {
            const video = activeSlide.querySelector('video');
            if (video) {
                video.currentTime = 0;
                video.onended = () => {
                    rotateAds();
                };
                video.onerror = () => { rotateAds(); }; // <-- NEW
                const maxMs = (isFinite(video.duration) && video.duration > 0) ? video.duration * 1000 + 5000 : 45000; // <-- NEW
                rotationTimer = setTimeout(rotateAds, maxMs); // <-- NEW
                video.play().catch(() => {
                    clearTimeout(rotationTimer); // <-- NEW
                    rotationTimer = setTimeout(rotateAds, displayInterval);
                });
                return;
            }
        }

        rotationTimer = setTimeout(rotateAds, displayInterval);
    }


let billboardInternetAvailable = null;

