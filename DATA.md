# Data Documentation — oracle-ai-hello

## Source
All data is 100% synthetic. No real financial data used.
Fictional company: GlobalManufacturing Corp

## Database
Oracle Autonomous Database 23ai (Always Free tier)
Table: ap_invoices (500 rows)

## Schema — ap_invoices

| Column       | Type         | Example           | Notes                    |
|--------------|--------------|-------------------|--------------------------|
| invoice_id   | VARCHAR2(20) | AP-2025-00001     | Primary key              |
| vendor_name  | VARCHAR2(100)| Acme Supplies     | 12 fictional suppliers   |
| invoice_date | DATE         | 15-JAN-2025       | Last 120 days            |
| due_date     | DATE         | 15-FEB-2025       | +30/45/60 days           |
| amount_usd   | NUMBER(12,2) | 45250.00          | $500 - $85,000           |
| status       | VARCHAR2(20) | UNPAID            | UNPAID/PAID/ON HOLD      |
| hold_reason  | VARCHAR2(50) | PRICE_VARIANCE    | Null for most invoices   |
| org_id       | VARCHAR2(20) | CORP_US           | US/EMEA/APAC             |
| po_number    | VARCHAR2(20) | PO-48291          | Random 5-digit PO        |

## Regenerating Data
```bash
python generate_fixtures.py
```

## Hold Reasons
| Reason          | Meaning                                  |
|-----------------|------------------------------------------|
| PRICE_VARIANCE  | Invoice amount differs from PO           |
| PO_MISMATCH     | Invoice references non-existent PO       |
| MISSING_RECEIPT | No goods receipt recorded against PO     |
