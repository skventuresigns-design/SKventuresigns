# How to use the Rental Agreement app

App link: **https://skventuresigns.com/rental-agreements/**

## What this app does

It keeps your Digital Sign Rental Agreement in one place. You fill in one form. The app:

- saves the agreement in a list, so you can see every renter at one time,
- uses the same standard agreement text every time,
- makes a PDF you can send to the renter,
- can put each saved agreement as a new row in a Google Sheet, in a tab for the event year.

## Open the app

### On a computer

Open https://skventuresigns.com/rental-agreements/ in your browser. Bookmark it.

### On a phone

1. Open the same address in Chrome (Android) or Safari (iPhone).
2. Add it to your home screen:
   - **iPhone Safari:** tap the Share icon → **Add to Home Screen**.
   - **Android Chrome:** tap the three dots → **Add to Home screen**.
3. The app then opens from an icon like any other app.

The list shows as cards on a phone. The form shows one field per line.

## Make one agreement

1. Tap **+ New**.
2. Check the **Agreement Number** and **Agreement Date**. The app fills both in for you. You can change them.
3. Type the **Event Name**.
4. Fill in the **Renter** section. Renter Name is required. Phone and email help you contact them later.
5. Fill in **1. Rental Details**. Pick the Event Start and Event End dates. The **Event Term (days)** fills in by itself.
6. Fill in **2. Financial Terms**. Enter the cost. The late fee date is the first day the late fee can start.
7. Fill in **3. Delivery & Removal**. Pick the delivery window and the pickup window.
8. Section **4** already has the standard text. Change it only if this renter is different.
9. Sections **5, 6 and 7** always use the standard wording.
10. Tap **Save Agreement**.

The agreement now shows in the **Agreements** list.

## Make the PDF

1. On a saved agreement, tap **Save & Print PDF** on the form, or tap **Preview / PDF** in the list.
2. The print window opens. In the printer list, choose **Save as PDF** (Chrome) or **Print to PDF**.
3. Pick the folder for this renter and save.
4. Send the PDF file to the renter by email or text.

Tip for a clean PDF: in the print window, open **More settings** and turn off **Headers and footers**. This removes the date and web address from the page edge.

You can print from a phone too. Chrome and Safari on phones have "Save as PDF" in the share or print menu.

## Know each button

| Button | What it does |
| --- | --- |
| **+ New** | Starts a new blank agreement. The standard text is filled in. |
| **Agreements** | Shows the list of all saved agreements. |
| **Help** | Opens the short help inside the app. |
| **On this device / Google Sheet connected** | Opens the Google Sheet sync settings. See below. |
| **Edit** | Opens the agreement in the form so you can change it. |
| **Preview / PDF** | Shows the finished agreement and opens the print window. |
| **Duplicate** | Makes a new copy with a new number and status Draft. Use this to start the next renter from an old agreement. |
| **Delete** | Removes the agreement. The app asks you first. |
| **Search box** | Finds an agreement by renter, event, number or status. |
| **Export CSV** | Downloads a list you can open in Excel or Google Sheets. |
| **Backup** | Downloads a file with all your agreements. Keep it safe. |
| **Restore** | Loads a Backup file back into the app. |

## Status: track each renter

- **Draft** — you are still working on it.
- **Sent** — you sent the PDF to the renter.
- **Signed** — the renter sent back a signed copy.
- **Completed** — signs are back and payment is done.
- **Cancelled** — the event was cancelled.

Change the status in the **Edit** form. Then you can see at one look who still needs a follow-up.

## Where the data is saved (read this)

The app is a web page. It does not have its own server. It saves in two places:

1. **In the browser on the device** (always). This copy works with no internet. This copy belongs to that one device and browser. A different phone or a cleared browser cannot see it.
2. **In your Google Sheet** (optional). If you connect a Google Sheet, each save also adds or updates a row in the sheet. When the app opens, it loads the list from the sheet. Then your phone and computer see the same list.

So:

- **With no Google Sheet:** agreements stay on the one device. Use **Backup** to keep a copy.
- **With a Google Sheet:** the sheet is your master list. You can open it in Google Drive at any time and see all renters.

The **On this device** label tells you which mode you are in.

## Connect a Google Sheet

Follow the steps in [GOOGLE-SHEET-SETUP.md](GOOGLE-SHEET-SETUP.md). It takes about five minutes, one time.

After you connect:

- The label at the top turns green and says **Google Sheet connected**.
- Each saved agreement goes to a new row in a tab named for the event year, for example **2027**. The tab is created by itself.
- An edit updates the same row.
- A delete removes the row.
- With no internet, the app saves on the device. The row shows "not synced". Open the Agreements page when you have internet again to sync.

## Where the app lives

The app is in the **SKventuresigns** GitHub repository, in the folder `rental-agreements`. GitHub Pages publishes it at https://skventuresigns.com/rental-agreements/.

If you change a file in that folder, the site updates in about one minute. Hard refresh the browser to see the change.

## Backup and restore

- Tap **Backup** after a busy day. It downloads `rental-agreements-backup-YYYY-MM-DD.json`. Keep it in Google Drive or another safe folder.
- To load it: tap **Restore** and pick the file. The app asks first. Agreements with the same ID are replaced. Other agreements stay.
- If you use the Google Sheet, the sheet itself is also a backup.

## Quick checklist for an event

1. Create the agreement. Check the dates and the cost.
2. Set status **Sent** after you send the PDF.
3. Set status **Signed** when the signed copy comes back.
4. Set status **Completed** after pickup and payment.
5. Tap **Backup** at the end of the day.
