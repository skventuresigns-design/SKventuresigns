    function logAdImpression(adItem) {
        if (typeof gtag !== 'function' || !adItem) return;
        if (!isLocationOpen()) return;
        if (urlParams.get('test') === 'true' || urlParams.get('preview') === 'true') return;
        if (!reportingEnabled) return;

        gtag('event', 'billboard_ad_play', {
            'event_category': 'Digital Billboard Impressions',
            'ad_name': adItem.name || 'Direct Ad',
            'advertiser': adItem.name || 'Direct Ad',
            'location': activeTown,
            'duration': Math.round(displayInterval / 1000)
        });
    }

    window.handleInteraction = function() {
        const backBtn = document.getElementById('ghost-back-btn');
        const fsBtn = document.getElementById('fullscreen-toggle-btn');
        if (backBtn) backBtn.classList.add('active');
        if (fsBtn) fsBtn.classList.add('active');
        
        clearTimeout(interactionTimer);
        interactionTimer = setTimeout(() => { 
            if (backBtn) backBtn.classList.remove('active'); 
            if (fsBtn) fsBtn.classList.remove('active'); 
        }, 3000);
    };

    window.toggleFullScreen = function() {
        const root = document.documentElement;
        if (!document.fullscreenElement && !document.webkitFullscreenElement && !document.mozFullScreenElement && !document.msFullscreenElement) { 
            if (root.requestFullscreen) root.requestFullscreen();
            else if (root.webkitRequestFullscreen) root.webkitRequestFullscreen();
            else if (root.msRequestFullscreen) root.msRequestFullscreen();
        } else { 
            if (document.exitFullscreen) document.exitFullscreen();
            else if (document.webkitExitFullscreen) document.webkitExitFullscreen();
            else if (document.msExitFullscreen) document.msExitFullscreen();
        }
    };

    function syncTimeTheme() {
        const root = document.getElementById('sk-billboard-root-container');
        if (!root) return;
        let isNightTime = (isNightTimeSolar !== null) ? isNightTimeSolar : (new Date().getHours() < 6 || new Date().getHours() >= 19);
        if (isNightTime) {
            root.classList.add('dark-mode');
            root.classList.remove('light-mode');
        } else {
            root.classList.add('light-mode');
            root.classList.remove('dark-mode');
        }
    }

    function detectMediaType(url) {
        const cleanUrl = (url || '').split('?')[0].trim().toLowerCase();
        if (cleanUrl.match(/\.(mp4|webm|ogg|mov)$/)) return 'video';
        if (cleanUrl.match(/\.(html|htm)$/)) return 'html';
        return 'image';
    }


// Register the test media cache and send it this location's image ads.

async function registerBillboardMediaCache(queue) {
    if (!('serviceWorker' in navigator)) {
        console.warn('Service workers are not supported.');
        return;
    }

    try {
        const registration = await navigator.serviceWorker.register(
            './billboard-media-cache-sw.js'
        );

        await navigator.serviceWorker.ready;

        const imageUrls = [...new Set([
            './images/ad-background.png',
            ...(queue || []).flatMap(item => {
                if (!item) return [];

                const urls = [];

                if (item.type === 'image' && item.url) {
                    urls.push(item.url);
                }

                if (item.offlineUrl) {
                    urls.push(item.offlineUrl);
                }

                return urls;
            })
        ].map(url => new URL(url, window.location.href).href))];

        const worker = registration.active;

        if (worker && imageUrls.length) {
            worker.postMessage({
                type: 'PRECACHE_BILLBOARD_IMAGES',
                urls: imageUrls
            });

            console.log(
                `Requested offline caching for ${imageUrls.length} billboard images.`
            );
        }
    } catch (error) {
        console.warn('Billboard media cache registration failed:', error);
    }
}

// ===== PROOF OF PLAY (hourly counts) =====
