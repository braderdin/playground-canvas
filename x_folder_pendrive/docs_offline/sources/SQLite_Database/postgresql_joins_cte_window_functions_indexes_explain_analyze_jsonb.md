# postgresql — joins cte window functions indexes explain analyze jsonb

- Category: SQLite_Database
- Library ID: /websites/postgresql
- Source: Context7 MCP

### Create default GIN index on jsonb column

Source: https://www.postgresql.org/docs/current/datatype-json.html

Creates a GIN index using the default operator class for jsonb, which supports key-exists operators ?, ?|, ?&, containment operator @>, and jsonpath match operators @? and @@.

```sql
CREATE INDEX idxgin ON api USING GIN (jdoc);
```

--------------------------------

### EXPLAIN ANALYZE with Rows Removed by Filter

Source: https://www.postgresql.org/docs/current/using-explain.html

Shows the number of rows removed by a filter condition. The "Rows Removed" line only appears when at least one scanned row, or potential join pair in the case of a join node, is rejected by the filter condition.

```sql
EXPLAIN ANALYZE SELECT * FROM tenk1 WHERE ten < 7;

                                               QUERY PLAN
-------------------------------------------------------------------​--------------------------------------
 Seq Scan on tenk1  (cost=0.00..470.00 rows=7000 width=244) (actual time=0.030..1.995 rows=7000.00 loops=1)
   Filter: (ten < 7)
   Rows Removed by Filter: 3000
   Buffers: shared hit=345
 Planning Time: 0.102 ms
 Execution Time: 2.145 ms
```

--------------------------------

### EXPLAIN merge join plan

Source: https://www.postgresql.org/docs/current/using-explain.html

Use this to see a merge join plan, which requires sorted input on the join keys. The example shows index scans providing the sorted order.

```sql
EXPLAIN SELECT *
FROM tenk1 t1, onek t2
WHERE t1.unique1 < 100 AND t1.unique2 = t2.unique2;

                                        QUERY PLAN
-------------------------------------------------------------------​-----------------------
 Merge Join  (cost=0.56..233.49 rows=10 width=488)
   Merge Cond: (t1.unique2 = t2.unique2)
   ->  Index Scan using tenk1_unique2 on tenk1 t1  (cost=0.29..643.28 rows=100 width=244)
         Filter: (unique1 < 100)
   ->  Index Scan using onek_unique2 on onek t2  (cost=0.28..166.28 rows=1000 width=244)
```

--------------------------------

### EXPLAIN nested-loop join with WHERE clause

Source: https://www.postgresql.org/docs/current/using-explain.html

Use EXPLAIN to see the query plan for a join with a WHERE clause on the outer table. The plan shows a nested-loop join with a bitmap heap scan on tenk1 and an index scan on tenk2.

```sql
EXPLAIN SELECT *
FROM tenk1 t1, tenk2 t2
WHERE t1.unique1 < 10 AND t1.unique2 = t2.unique2;

                                      QUERY PLAN
-------------------------------------------------------------------​-------------------
 Nested Loop  (cost=4.65..118.50 rows=10 width=488)
   ->  Bitmap Heap Scan on tenk1 t1  (cost=4.36..39.38 rows=10 width=244)
         Recheck Cond: (unique1 < 10)
         ->  Bitmap Index Scan on tenk1_unique1  (cost=0.00..4.36 rows=10 width=0)
               Index Cond: (unique1 < 10)
   ->  Index Scan using tenk2_unique2 on tenk2 t2  (cost=0.29..7.90 rows=1 width=244)
         Index Cond: (unique2 = t1.unique2)
```

--------------------------------

### 14.1.2. EXPLAIN ANALYZE

Source: https://www.postgresql.org/docs/current/using-explain.html

These counts can be particularly valuable for filter conditions applied at join nodes. The “Rows Removed” line only appears when at least one scanned row, or potential join pair in the case of a join node, is rejected by the filter condition.
