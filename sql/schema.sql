DROP TABLE IF EXISTS orders; DROP TABLE IF EXISTS returns;
DROP TABLE IF EXISTS people; DROP TABLE IF EXISTS customer_analysis;

CREATE TABLE people (region TEXT PRIMARY KEY, regional_manager TEXT NOT NULL);
CREATE TABLE returns (order_id TEXT PRIMARY KEY, returned TEXT NOT NULL);
CREATE TABLE customer_analysis (
  customer_id TEXT PRIMARY KEY, customer_name TEXT, last_order TEXT, frequency INTEGER,
  monetary REAL, profit REAL, recency_days INTEGER, r_score INTEGER, f_score INTEGER,
  m_score INTEGER, segment_rfm TEXT);
CREATE TABLE orders (
  row_id INTEGER PRIMARY KEY, order_id TEXT NOT NULL, order_date TEXT, ship_date TEXT, ship_mode TEXT,
  customer_id TEXT REFERENCES customer_analysis(customer_id), customer_name TEXT, segment TEXT,
  country_region TEXT, city TEXT, state_province TEXT, postal_code TEXT,
  region TEXT REFERENCES people(region), product_id TEXT, category TEXT, sub_category TEXT,
  product_name TEXT, sales REAL, quantity INTEGER, discount REAL, profit REAL,
  possible_duplicate INTEGER, order_year INTEGER, order_month TEXT, days_to_ship INTEGER,
  discount_band TEXT, is_loss INTEGER, is_returned INTEGER);
CREATE INDEX idx_orders_order ON orders(order_id);
CREATE INDEX idx_orders_customer ON orders(customer_id);
