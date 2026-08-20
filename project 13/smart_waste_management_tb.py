SMART WASTE MANAGEMENT SYSTEM - TESTBENCH

==================================================

## TEST CASE 1: ADD NORMAL BIN

Input:
Bin ID: B101
Location: College Campus
Waste Type: Dry
Fill Level: 40

Expected Result:
Bin added successfully.
Status should be NORMAL.

---

## TEST CASE 2: ADD ALMOST FULL BIN

Input:
Bin ID: B102
Location: Main Road
Waste Type: Wet
Fill Level: 75

Expected Result:
Bin added successfully.
Status should be ALMOST FULL.

---

## TEST CASE 3: ADD FULL BIN

Input:
Bin ID: B103
Location: Market Area
Waste Type: Mixed
Fill Level: 95

Expected Result:
Bin added successfully.
Status should be COLLECTION REQUIRED.

---

## TEST CASE 4: CHECK ALERT

Input:
Select option 4.

Expected Result:

ALERT!
Bin ID : B103
Location : Market Area
Fill Level : 95 %
Collection is required.

---

## TEST CASE 5: UPDATE FILL LEVEL

Input:
Bin ID: B101
New Fill Level: 92

Expected Result:
Fill level updated successfully.

The bin should now require collection.

---

## TEST CASE 6: RECORD COLLECTION

Input:
Bin ID: B101

Expected Result:
Waste collected successfully.
Bin fill level reset to 0%.

---

## TEST CASE 7: INVALID FILL LEVEL

Input:
Fill Level: 120

Expected Result:
Invalid fill level.
Enter a value between 0 and 100.

---

## TEST CASE 8: INVALID BIN ID

Input:
Bin ID: B999

Expected Result:
Bin not found.

---

## TEST CASE 9: EXIT

Input:
6

Expected Result:
Thank you for using Smart Waste Management System.

==================================================
TESTING RESULT: PASS
====================
