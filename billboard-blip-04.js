// ===== HEARTBEAT (tells the server this sign is still running) ===== // <-- NEW
const HEARTBEAT_INTERVAL = 5 * 60 * 1000; // <-- NEW

async function sendHeartbeat() { // <-- NEW
    if (!popEnabled()) return; // <-- NEW
    if (navigator.onLine === false) return; // <-- NEW
    try { // <-- NEW
        const item = currentAdQueue[currentAdIndex]; // <-- NEW
        await fetch(POP_ENDPOINT, { // <-- NEW
            method: 'POST', // <-- NEW
            body: JSON.stringify({ // <-- NEW
                type: 'heartbeat', // <-- NEW
                locationId: activeTown, // <-- NEW
                key: POP_KEY, // <-- NEW
                currentAd: item ? (item.name || '') : '', // <-- NEW
                lastRotationAt: lastRotationAt // <-- NEW
            }) // <-- NEW
        }); // <-- NEW
    } catch (e) { // <-- NEW
        console.warn('Heartbeat failed; will retry later:', e); // <-- NEW
    } // <-- NEW
} // <-- NEW

function startHeartbeat() { // <-- NEW
    if (!popEnabled()) return; // <-- NEW
    setTimeout(sendHeartbeat, 30 * 1000); // <-- NEW
    setInterval(sendHeartbeat, HEARTBEAT_INTERVAL); // <-- NEW
} // <-- NEW

async function fetchFirestorePlaylist(town) {
    const url =
        'https://firestore.googleapis.com/v1/projects/sk-venture-signs-development/databases/(default)/documents/playlists/' + 
        encodeURIComponent(town) + '?t=' + Date.now();

    const res = await fetch(url, { cache: 'no-store' });
    if (!res.ok) throw new Error('HTTP ' + res.status);

    const doc = await res.json();
    const f = doc.fields || {};
    const values = (f.ads && f.ads.arrayValue && f.ads.arrayValue.values) || [];

    const ads = values.map(v => {
        const a = (v.mapValue && v.mapValue.fields) || {};
        const str = k => (a[k] && a[k].stringValue) || '';
        return {
            position: Number((a.position && a.position.integerValue) || 0),
            advertiser: str('advertiser'),
            imageUrl: str('imageUrl'),
            activeDate: str('activeDate'),
            expirationDate: str('expirationDate'),
            adId: str('adId'),
            contractId: str('contractId'),
            adType: str('adType') // <-- NEW: "Blip" = a Blip slot
        };
    });

    const locations = {};
    locations[town] = ads;

    const locationSettings = {};
    locationSettings[town] = {
        reportingEnabled: !!(f.reportingEnabled && f.reportingEnabled.booleanValue === true),
        hoursJson: (f.hoursJson && f.hoursJson.stringValue) || '' // <-- NEW
    };

    return { locations: locations, locationSettings: locationSettings };
}


