/**
 * S & K Venture Signs — Rental Agreement Google Sheet bridge.
 *
 * Paste this whole file into the Apps Script editor of your Google Sheet:
 *   Extensions -> Apps Script -> delete the sample code -> paste -> Save.
 * Then: Deploy -> New deployment -> Web app
 *   Execute as: Me
 *   Who has access: Anyone
 * Copy the Web App URL (ends with /exec) and paste it into the app's
 * "Google Sheet sync" dialog.
 */

var SHEET_NAME = 'Agreements';

// Column order in the sheet. Do not rename these.
var COLUMNS = [
  'id',
  'agreementNo', 'agreementDate', 'eventName', 'status',
  'renterName', 'renterContact', 'renterPhone', 'renterEmail', 'renterAddress',
  'rentalSite', 'equipment', 'termStart', 'termEnd', 'contentDeadline', 'permits',
  'rentalCost', 'payment', 'paymentMethods', 'gracePeriod', 'lateFeePercent', 'lateFeeDate',
  'deliveryStart', 'deliveryEnd', 'pickupStart', 'pickupEnd',
  'power', 'condition', 'contentClause', 'repairs',
  'createdAt', 'updatedAt'
];

function getSheet_() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sheet = ss.getSheetByName(SHEET_NAME);
  if (!sheet) {
    sheet = ss.insertSheet(SHEET_NAME);
  }
  if (sheet.getLastRow() === 0) {
    // Force plain text so dates like 2026-07-17 stay as typed.
    sheet.getRange(1, 1, sheet.getMaxRows(), sheet.getMaxColumns()).setNumberFormat('@');
    sheet.getRange(1, 1, 1, COLUMNS.length).setValues([COLUMNS]).setFontWeight('bold');
    sheet.setFrozenRows(1);
  }
  return sheet;
}

function readAll_() {
  var sheet = getSheet_();
  var values = sheet.getDataRange().getValues();
  if (values.length < 2) return [];
  var header = values[0];
  var index = {};
  for (var c = 0; c < header.length; c++) {
    index[String(header[c]).trim()] = c;
  }
  var result = [];
  for (var r = 1; r < values.length; r++) {
    var row = values[r];
    var item = {};
    var hasId = false;
    for (var k = 0; k < COLUMNS.length; k++) {
      var name = COLUMNS[k];
      var pos = index[name];
      var val = pos === undefined ? '' : row[pos];
      item[name] = val === null || val === undefined ? '' : String(val);
      if (name === 'id' && item[name]) hasId = true;
    }
    if (hasId) result.push(item);
  }
  return result;
}

function findRow_(sheet, id) {
  if (!id) return -1;
  var lastRow = sheet.getLastRow();
  if (lastRow < 2) return -1;
  var ids = sheet.getRange(2, 1, lastRow - 1, 1).getValues();
  for (var i = 0; i < ids.length; i++) {
    if (String(ids[i][0]) === String(id)) return i + 2;
  }
  return -1;
}

function upsert_(agreement) {
  if (!agreement || !agreement.id) throw new Error('Missing agreement id');
  var lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    var sheet = getSheet_();
    var rowNum = findRow_(sheet, agreement.id);
    var now = new Date().toISOString();
    var createdAt = agreement.createdAt || now;
    if (rowNum > 0) {
      var existing = sheet.getRange(rowNum, 1, 1, COLUMNS.length).getValues()[0];
      var createdPos = COLUMNS.indexOf('createdAt');
      if (createdPos >= 0 && existing[createdPos]) createdAt = String(existing[createdPos]);
    }
    agreement.createdAt = createdAt;
    agreement.updatedAt = now;
    var row = COLUMNS.map(function (name) {
      var v = agreement[name];
      return v === null || v === undefined ? '' : String(v);
    });
    if (rowNum > 0) {
      sheet.getRange(rowNum, 1, 1, COLUMNS.length).setNumberFormat('@').setValues([row]);
    } else {
      sheet.appendRow(row);
      var newRow = sheet.getLastRow();
      sheet.getRange(newRow, 1, 1, COLUMNS.length).setNumberFormat('@');
    }
  } finally {
    lock.releaseLock();
  }
}

function delete_(id) {
  if (!id) throw new Error('Missing agreement id');
  var lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    var sheet = getSheet_();
    var rowNum = findRow_(sheet, id);
    if (rowNum > 0) sheet.deleteRow(rowNum);
  } finally {
    lock.releaseLock();
  }
}

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}

function doGet(e) {
  try {
    var action = (e && e.parameter && e.parameter.action) || 'list';
    if (action === 'ping') return json_({ ok: true });
    if (action === 'list') return json_({ ok: true, agreements: readAll_() });
    return json_({ ok: false, error: 'Unknown action: ' + action });
  } catch (err) {
    return json_({ ok: false, error: String(err) });
  }
}

function doPost(e) {
  try {
    var body = {};
    if (e && e.postData && e.postData.contents) {
      body = JSON.parse(e.postData.contents);
    }
    var action = body.action || '';
    if (action === 'save') {
      upsert_(body.agreement || {});
    } else if (action === 'delete') {
      delete_(body.id || '');
    } else {
      return json_({ ok: false, error: 'Unknown action: ' + action });
    }
    return json_({ ok: true, agreements: readAll_() });
  } catch (err) {
    return json_({ ok: false, error: String(err) });
  }
}
