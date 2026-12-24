# Advertiser Checklist — S&K Digital Billboard

Adding and removing advertisers in the billboard sheet · Development copy · November 22, 2026

## Adding an advertiser

1. Upload the image to the website's images folder on GitHub. New artwork needs a new file name, because the file name is how the ad is recognized.
2. Insert a row above the Bottom Row on each tab where the ad will run. Copy the formulas from the row above into columns C and J (Ctrl+D).
3. Fill in Position, Name, URL (`./images/filename`), Status `active`, and the Active and Expiration dates if it is scheduled. Set Ad Type to `Paid Advertiser`.
4. Leave Ad ID, Contract ID, and Contract Status blank. The script fills them in.
5. Run Preview (`runWorkbookBatchPreview`). A new advertiser shows NEW IMAGE AD and NEW CONTRACT lines. A returning advertiser shows ASSIGN lines. Anything under REVIEW must be fixed before going on.
6. Run Apply (`runWorkbookBatchApply`). Check that the pop-up numbers match what Preview showed, then click Yes. A new advertiser starts as NOT AUTHORIZED.
7. Approve when ready: click a cell in the advertiser's row, choose **Billboard Sync → Approve / Revoke Advertiser**, and click Yes. One approval covers every location.
8. Save the playlist: **Billboard Sync → Save Playlists to Firestore**. The sign updates within about 5 minutes.

## Same advertiser at another location

Repeat steps 2 to 8 on that location's tab, using the same name and the same image file. It reuses the advertiser's existing contract. The name must be spelled exactly the same on every row.

## Removing an advertiser

1. Delete the row, set Status to `inactive`, or let it expire on its date.
2. Save the playlist (**Billboard Sync → Save Playlists to Firestore**). The ad leaves the sign within about 5 minutes.
3. Leave Firestore alone. The records are what proof of play and reports use.
4. Revoke approval last, after the advertiser's final report, if you want a clean status.

## Rules that protect the system

- Never type or paste Ad IDs or Contract IDs. If you copy an existing row to start a new advertiser, clear columns K and L first.
- Only insert rows above the Bottom Row. Never edit the Bottom Row or anything below it.
- Always Preview before Apply, and only apply when you understand every line.
- Any REVIEW line means stop and fix the row first.
- Ad Type must be set (`Paid Advertiser`, `S&K House Ad`, `Filler`, or `Blip`). Filler and House rows get no contract and no proof of play.
- Contracts are matched by advertiser name, so spelling must match exactly.

## How long changes take

The save to Firestore is instant. Each sign checks for a new playlist about every 5 minutes, so changes appear within about 5 minutes of saving. A sign that was offline catches up within 5 minutes of getting its connection back.
