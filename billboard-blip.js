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

    if (hasNoBanner) {
        document.documentElement.classList.add('nobanner-mode');
    }
