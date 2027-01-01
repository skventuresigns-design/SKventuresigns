(function() {
    const urlParams = new URLSearchParams(window.location.search);
    const hasNoBanner = urlParams.get('nobanner') === 'true';
    const displayInterval = hasNoBanner ? 12000 : 10000;
    const slotCount = hasNoBanner ? 20 : 24; // <-- NEW: signs 20 slots, TVs 24 slots
    const sidesMode = urlParams.get('sides') === '2'; // <-- NEW

    // ===== BLIP TEST PAGE ===== // <-- NEW
    const BLIP_BRIDGE = 'https://script.google.com/macros/s/AKfycbzt-h5FxTCiRFeVV6yl0nKONr_9hqPMVIGj2D0EeNbXDPCV8AWoDO9u1F-h7OS5sb-Y/exec'; // <-- NEW
    const BLIP_SIGN_ID = 'mock-sign-1'; // <-- NEW: test sign on our mock
    const BLIP_LEAD_MS = 30000; // <-- NEW: ask 30 s before the slot starts
"; if (hasNoBanner) {
        document.documentElement.classList.add('nobanner-mode');
    }

    const LOCATION_COORDS = {
        'oliver':     { name: 'Oliver', lat: 39.490667, lon: -87.682008, hours: '24/7' },
        'altamont':   { name: 'Altamont', lat: 39.0606, lon: -88.7495, hours: '24/7' },
        'claycity':   { name: 'Clay City', lat: 38.6889, lon: -88.3556, hours: '24/7' },
        'xenia':      { name: 'Xenia', lat: 38.6387, lon: -88.6417, hours: '24/7' },
        'brownstown': { name: 'Brownstown', lat: 38.9953, lon: -88.9531, hours: '24/7' },
        'brownstown-west-10115': { name: 'Brownstown West', lat: 38.9953, lon: -88.9531, hours: '24/7' }, // <-- NEW: Brownstown West face
        'brownstown-east-10116': { name: 'Brownstown East', lat: 38.9953, lon: -88.9531, hours: '24/7' }, // <-- NEW: Brownstown East face
        'desoto':     { name: 'DeSoto', lat: 37.8184, lon: -89.2273, hours: '24/7' },
        'floratv':    { name: 'Flora TV', lat: 38.6687, lon: -88.4853, hours: '24/7' },
        'xeniatv':    { name: 'Xenia TV', lat: 38.6374, lon: -88.6374, hours: '24/7'
        }
    };

    function getTownFromUrl() {
        const raw = urlParams.get('town');
        return raw ? raw.toLowerCase().replace(/[^a-z0-9_-]/g, '') : 'oliver'; // <-- CHANGED: keep hyphens and underscores in the Location ID
    }

    const activeTown = getTownFromUrl();
