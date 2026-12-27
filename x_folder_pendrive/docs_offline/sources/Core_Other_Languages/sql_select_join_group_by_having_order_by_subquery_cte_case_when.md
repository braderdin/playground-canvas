# sql — select join group by having order by subquery cte case when

- Category: Core_Other_Languages
- Library ID: /microsoftdocs/sql-docs
- Source: Context7 MCP

### Use CASE in a HAVING clause to filter grouped rows

Source: https://github.com/microsoftdocs/sql-docs/blob/main/docs/t-sql/language-elements/case-transact-sql.md

Uses a CASE expression in a HAVING clause to restrict job titles to those held by salaried employees with a maximum pay rate greater than 40 dollars, or nonsalaried employees with a maximum pay rate greater than 15 dollars. Requires the AdventureWorks2022 database. Results are ordered by MaximumRate descending.

```sql
USE AdventureWorks2022;
GO

SELECT JobTitle,
    MAX(ph1.Rate) AS MaximumRate
FROM HumanResources.Employee AS e
INNER JOIN HumanResources.EmployeePayHistory AS ph1
    ON e.BusinessEntityID = ph1.BusinessEntityID
GROUP BY JobTitle
HAVING (
    MAX(CASE
            WHEN SalariedFlag = 1 THEN ph1.Rate
            ELSE NULL
        END) > 40.00
    OR MAX(CASE
            WHEN SalariedFlag = 0 THEN ph1.Rate
            ELSE NULL
        END) > 15.00
)
ORDER BY MaximumRate DESC;
GO
```

--------------------------------

### Subquery with GROUP BY and HAVING

Source: https://github.com/microsoftdocs/sql-docs/blob/main/docs/relational-databases/performance/subqueries.md

Finds products priced higher than the lowest-priced product in ProductSubcategoryID 14 using a subquery with GROUP BY and HAVING that returns a single value.

```sql
USE AdventureWorks2022;
GO
SELECT [Name]
FROM Production.Product
WHERE ListPrice >
    (SELECT MIN (ListPrice)
     FROM Production.Product
     GROUP BY ProductSubcategoryID
     HAVING ProductSubcategoryID = 14);
GO
```

--------------------------------

### Logical processing order of the SELECT statement

Source: https://github.com/microsoftdocs/sql-docs/blob/main/docs/t-sql/queries/select-transact-sql.md

Directly answers the 'correct logical processing' part of the question. The FROM clause (step 1, where derived tables live) is processed before JOIN (step 3) and WHERE filtering (step 4); window functions such as COUNT_BIG ... OVER are evaluated in the SELECT clause (step 8), and TOP is applied last (step 12). So a COUNT_BIG OVER computed inside a derived table runs before the outer joins/filtering, while TOP truncation happens after ORDER BY.

```markdown
The following steps show the logical processing order, or binding order, for a `SELECT` statement. This order determines when the objects defined in one step are made available to the clauses in subsequent steps. For example, if the query processor can bind to (access) the tables or views defined in the `FROM` clause, these objects and their columns are made available to all subsequent steps. Conversely, because the `SELECT` clause is step 8, any column aliases or derived columns defined in that clause can't be referenced by preceding clauses. However, they can be referenced by subsequent clauses such as the `ORDER BY` clause. The query processor determines the actual physical execution of the statement, and the order might vary from this list.

1. `FROM`
1. `ON`
1. `JOIN`
1. `WHERE`
1. `GROUP BY`
1. `WITH CUBE` or `WITH ROLLUP`
1. `HAVING`
1. `QUALIFY` (in Fabric Data Warehouse *only*)
1. `SELECT`
1. `DISTINCT`
1. `ORDER BY`
1. `TOP`
```

--------------------------------

### Specify a conditional order using CASE in ORDER BY

Source: https://github.com/microsoftdocs/sql-docs/blob/main/docs/t-sql/queries/select-order-by-clause-transact-sql.md

Uses a CASE expression in ORDER BY to conditionally determine sort order based on SalariedFlag. Employees with SalariedFlag=1 are sorted by BusinessEntityID descending; those with 0 are sorted ascending.

```sql
SELECT BusinessEntityID,
       SalariedFlag
FROM HumanResources.Employee
ORDER BY
    CASE SalariedFlag
        WHEN 1 THEN BusinessEntityID
    END DESC,
    CASE
        WHEN SalariedFlag = 0 THEN BusinessEntityID
    END;
```

--------------------------------

### Use CASE in an ORDER BY clause to sort by TerritoryName or CountryRegionName

Source: https://github.com/microsoftdocs/sql-docs/blob/main/docs/t-sql/language-elements/case-transact-sql.md

Use CASE in an ORDER BY clause to order results by TerritoryName when CountryRegionName is 'United States' and by CountryRegionName for all other rows. Requires the AdventureWorks2022 sample database.

```sql
SELECT BusinessEntityID,
    LastName,
    TerritoryName,
    CountryRegionName
FROM Sales.vSalesPerson
WHERE TerritoryName IS NOT NULL
ORDER BY CASE CountryRegionName
        WHEN 'United States' THEN TerritoryName
        ELSE CountryRegionName
        END;
GO
```
