 



function isPreviewItem(item) {
    if (!item || !item.url) return false;

    try {
        const url = new URL(item.url, window.location.href);
        return url.pathname.toLowerCase().endsWith('/preview.html');
    } catch (error) {
        return false;
    }
}

function createMediaNode(item) {

    // All preview.html slides use the same online/offline display.
    if (isPreviewItem(item) || item.offlineUrl) {
        const container = document.createElement('div');
        container.style.width = '100%';
        container.style.height = '100%';

        let fallbackShown = false;

        const showFallback = () => {
            if (fallbackShown) return;
            fallbackShown = true;

            container.innerHTML = '';

            const fallbackImage = document.createElement('img');
            fallbackImage.src = './images/ad-background.png';
            fallbackImage.alt = 'S&K offline background';
            fallbackImage.style.width = '100%';
            fallbackImage.style.height = '100%';
            fallbackImage.style.objectFit = 'fill';
            fallbackImage.style.display = 'block';

            container.appendChild(fallbackImage);
        };

        // If the monitor already knows the internet is unavailable,
        // show the cached background immediately.
        if (billboardInternetAvailable === false) {
            showFallback();
            return container;
        }

        const htmlUrl = new URL(item.url, window.location.href);

        if (htmlUrl.pathname.toLowerCase().endsWith('/preview.html')) {
            htmlUrl.searchParams.set('location', activeTown);
        }

        const controller = new AbortController();
        const timeout = setTimeout(() => controller.abort(), 4000);

        fetch(htmlUrl.toString(), {
            signal: controller.signal,
            cache: 'no-store'
        })
        .then(response => {
            if (!response.ok) {
                throw new Error('Preview unavailable: ' + response.status);
            }

            clearTimeout(timeout);

            if (billboardInternetAvailable === false) {
                showFallback();
                return;
            }

            const obj = document.createElement('object');
            obj.data = htmlUrl.toString();
            obj.type = 'text/html';
            obj.style.width = '100%';
            obj.style.height = '100%';

            obj.onerror = showFallback;

            container.innerHTML = '';
            container.appendChild(obj);
        })
        .catch(error => {
            clearTimeout(timeout);
            console.warn('Preview unavailable; showing offline background:', error);
            showFallback();
        });

        return container;
    }

    if (item.type === 'video') {
        const video = document.createElement('video');
        video.src = item.url;
        video.autoplay = true;
        video.muted = true;
        video.loop = false;
        video.playsInline = true;
        video.setAttribute('playsinline', '');
        video.setAttribute('webkit-playsinline', '');
        video.setAttribute('referrerpolicy', 'no-referrer');
        return video;

    } else if (item.type === 'html') {
        const obj = document.createElement('object');
        const htmlUrl = new URL(item.url, window.location.href);

        if (htmlUrl.pathname.toLowerCase().endsWith('/preview.html')) {
            htmlUrl.searchParams.set('location', activeTown);
        }

        obj.data = htmlUrl.toString();
        obj.type = 'text/html';
        return obj;

    } else {
        const img = document.createElement('img');
        img.src = item.url;
        img.setAttribute('referrerpolicy', 'no-referrer');
        return img;
    }
}

