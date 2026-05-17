-- Anti-pattern: SELECT *
SELECT * FROM users WHERE email LIKE '%@gmail.com';

-- Anti-pattern: N+1 query
SELECT * FROM orders;
-- Then for each order: SELECT * FROM users WHERE id = ?;

-- Missing index usage
SELECT * FROM orders WHERE user_id = 123 AND status = 'pending';

-- Cartesian product
SELECT * FROM users, orders;
