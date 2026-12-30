# Pages that need a redraw before use (scripts/scan_rebuilt.py, v2.254)

308 pages of the PDF-rebuilt decks are still the automatic rebuild: OCR text laid over picture
pieces and traced shapes. They are quarantined: "needs_redraw": true in Objects/store/index.json, so
matching (objstore.find) and held-out picks (pick_heldout.py) leave them out. If the user names one, redraw it
natively from the original page first (as v2.215-v2.252 did), then run the scan again to lift the mark.

- case20-baincraft: 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 19, 21, 22, 23, 24, 25, 27, 28, 29, 30, 31
- case20-doubleclick: 1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38
- case20-gym-brief: 1
- case20-tnt: 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17
- case20-vaccine: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14, 15, 16, 17
- case21-brief: 1
- case21-chillchili: 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 13, 14, 15, 16
- case21-starlight: 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20
- case21-truenorth: 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 13, 14, 16, 17, 18, 19, 20, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33
- case21-whyconsulting: 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20, 21
- case22-beaninnovator: 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18
- case22-brief: 1, 2
- case22-fusion: 1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16
- case22-iiva: 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 19, 20
- case22-shibaco: 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15
- case22-wxyz: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13
- case24-basil: 1, 2, 3, 4, 6, 8, 9, 11, 12, 13, 14
- case24-brief: 1
- case24-bstorm: 1, 3, 4, 6, 7, 9, 10, 12, 13, 14
- case24-cvcj: 1, 2, 5, 6, 7, 8, 9, 10, 11, 13, 15, 16, 17, 19, 21, 22
- case24-yess: 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24
