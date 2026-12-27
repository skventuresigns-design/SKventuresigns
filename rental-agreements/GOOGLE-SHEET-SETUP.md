# Connect a Google Sheet

When the app is connected, every saved agreement is added as a new row in your Google Sheet. The app also loads the rows back, so your phone and computer see the same list.

You only do this setup one time.

## Step 1: Make the Google Sheet

1. Go to [sheet.new](https://sheet.new) or open Google Drive and create a blank spreadsheet.
2. Give it a name, for example **S&K Rental Agreements**.
3. You do not need to add column titles or make year tabs. The script does both.

## Step 2: Add the script

1. In the sheet, click **Extensions → Apps Script**.
2. Delete the sample code in the editor.
3. Open the file [google-sheet/Code.gs](google-sheet/Code.gs) from the app folder and copy all of it. Paste it into the editor.
4. Click the **Save** icon (or Ctrl+S). Name the project **S&K Rental Agreements**.

## Step 3: Deploy the script

1. Click **Deploy → New deployment**.
2. Click the gear icon next to "Select type" and choose **Web app**.
3. Fill in:
   - **Description:** Rental agreement sync
   - **Execute as:** Me
   - **Who has access:** Anyone
4. Click **Deploy**.
5. Click **Authorize access**. Choose your Google account. On the warning page, click **Advanced → Go to S&K Rental Agreements (unsafe)** and then **Allow**. This is normal for your own script.
6. Copy the **Web App URL**. It ends with `/exec`.

Keep this URL private. Anyone with the URL can add rows to this sheet.

## Step 4: Connect the app

1. Open the app on your phone or computer: https://skventuresigns.com/rental-agreements/
2. Tap the **On this device** button at the top.
3. Paste the Web App URL.
4. Tap **Save & Connect**.
5. The button should change to **Google Sheet connected** with a green dot.
6. Make one test agreement and tap **Save Agreement**. A new row should show in a year tab of your sheet.

## How year tabs work

- Each agreement goes into one tab per **event year**. The tab is named with only the year: `2026`, `2027`, `2028`.
- The year comes from the **Event Start** date of the agreement. If that is empty, the Agreement Date year is used.
- A year tab is made by itself the first time you save an agreement for that year. You do not make it by hand.
- A new year tab gets the column titles in row 1 and stays in plain text, so dates stay as typed.
- The app reads all year tabs. The list shows every year together, with the year in the Agreement Number (`S&K-2027-001`).
- If you change an agreement to a different event year later, the row stays in the tab where it was first saved. It does not move to the new year tab.
- A blank default tab named "Sheet1" can stay. You can hide or delete it. The script does not use it.
- An older tab named `Agreements` (from the first version of the script) is still read and updated. You can move its rows to a year tab and then delete it.

## Good to know

- The first row of each year tab holds the column titles. Keep the column order as it is.
- Each agreement is one row. If you edit an agreement in the app and save again, the same row is updated. It does not make a second row.
- If you delete an agreement in the app, the row is removed from its year tab.
- If you change the code in Apps Script, run **Deploy → Manage deployments → Edit → New version → Deploy**.
- If the phone has no internet at the event site, the app still saves on the phone. The list shows "not synced". When the phone has internet again, open the **Agreements** page and the app pushes those agreements to the sheet.
- The URL is saved in the browser on each device. On a new phone or computer, paste the same URL again.
