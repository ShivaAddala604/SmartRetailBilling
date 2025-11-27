# Data Flow Diagram (DFD)

## Level 0 DFD (Context Diagram)

```
+-------------------+     +---------------------+
|     Customer      |     | Smart Retail Billing |
|                   |     |     System          |
| - Name            |     |                     |
| - Phone           |     | - Bill Generation   |
| - Payment Mode    |     | - Tax Calculation   |
|                   |     | - Discount Calc     |
|                   |     | - Bill Storage      |
+-------------------+     | - Report Generation |
          |               +---------------------+
          |                         |
          |                         |
          v                         v
+-------------------+     +---------------------+
|     Bill Data     |     |   Saved Bills       |
|                   |     |                     |
| - Items           |     | - Text Files        |
| - Quantities      |     | - Date-based naming |
| - Totals          |     |                     |
| - Taxes           |     +---------------------+
| - Discounts       |
+-------------------+
```

## Level 1 DFD (Main Processes)

### Process 1: Customer Information Input
```
Customer Data --> [Process Customer Info] --> Validated Customer Data
```

### Process 2: Item Selection and Calculation
```
Item Quantities --> [Calculate Totals] --> Subtotal + Tax + Discount --> Final Total
```

### Process 3: Bill Generation
```
Customer Data + Calculated Totals --> [Generate Bill] --> Formatted Bill Text
```

### Process 4: Bill Storage
```
Formatted Bill --> [Save to File] --> Bills Directory
```

### Process 5: Bill Retrieval
```
Bill Number --> [Search Bills] --> Retrieved Bill Data
```

### Process 6: Daily Summary
```
Date --> [Process Bills] --> Summary Report (Total Bills + Revenue)
```

## Data Stores

### D1: Bills Directory
- Contains saved bill files
- File naming: YYYYMMDD_BILLNO.txt
- Stores complete bill text

## Data Flows

- Customer Information: Name, phone, payment mode
- Item Data: Product names, quantities, prices
- Calculation Results: Subtotals, taxes, discounts, final total
- Bill Content: Formatted text with all details
- Search Criteria: Bill number or date
- Summary Data: Bill count and total revenue

## External Entities

- Customer: Provides personal information and payment details
- Store Owner: Views reports and manages bills
- File System: Stores and retrieves bill data
