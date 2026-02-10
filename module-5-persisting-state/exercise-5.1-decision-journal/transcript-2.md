# Session 2 Transcript Excerpt -- Database Design

**User:** Let's set up the database. I want to track orders, products, and customers.

**Claude:** Here's what I propose for the schema:

- `customers` table: id, name, email, phone, address, created_at
- `products` table: id, name, sku, price, stock_quantity, category
- `orders` table: id, customer_id (FK), status, total, created_at, updated_at
- `order_items` table: id, order_id (FK), product_id (FK), quantity, unit_price

**User:** Should order status be an enum or a separate table?

**Claude:** An enum in the code (Python Enum mapped to varchar) is simpler for 100 orders/day. A status table makes sense at 10,000+/day when you need status metadata. Let's use an enum: pending, confirmed, processing, shipped, delivered, cancelled.

**User:** What about soft deletes? I never want to actually delete an order.

**Claude:** Good call. We'll add `deleted_at` (nullable timestamp) to orders and customers. Products get an `is_active` boolean instead since they can be discontinued but shouldn't be soft-deleted (historical order items reference them).

**User:** One more thing -- should we store prices in cents (integers) or decimals?

**Claude:** Integers (cents). Floating point causes rounding errors with money. Store 1999 for $19.99. The API layer handles the conversion.
