# pandas — read_csv groupby merge to_json filtering

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /pandas-dev/pandas
- Source: Context7 MCP

### merge as an INNER JOIN on a key column

Source: https://github.com/pandas-dev/pandas/blob/main/doc/source/getting_started/comparison/comparison_with_sql.rst

Combines two DataFrames on the shared "key" column; the comment explains that pandas merge performs an INNER JOIN by default, answering the "merge on how inner" part of the query.

```python
    # merge performs an INNER JOIN by default
    pd.merge(df1, df2, on="key")
```

--------------------------------

### Convert DataFrame to JSON string with to_json

Source: https://github.com/pandas-dev/pandas/blob/main/doc/source/user_guide/io.rst

Use `to_json` without a destination to return a JSON string. The default orient for a DataFrame is `columns`.

```python
dfj = pd.DataFrame(np.random.randn(5, 2), columns=list("AB"))
json = dfj.to_json()
json
```

--------------------------------

### Chain data selection with callable .loc[]

Source: https://github.com/pandas-dev/pandas/blob/main/doc/source/whatsnew/v0.18.1.rst

Chain groupby, sum, and .loc[] with a callable to filter rows without temporary variables. The callable receives the grouped DataFrame and returns a boolean mask.

```pycon
>>> bb = pd.read_csv('data/baseball.csv', index_col='id')
>>> (bb.groupby(['year', 'team'])
...    .sum()
...    .loc[lambda df: df.r > 100]
... )
           stint    g    ab    r    h  X2b  X3b  hr    rbi    sb   cs   bb  \
year team
2007 CIN       6  379   745  101  203   35    2  36  125.0  10.0  1.0  105
     DET       5  301  1062  162  283   54    4  37  144.0  24.0  7.0   97
     HOU       4  311   926  109  218   47    6  14   77.0  10.0  4.0   60
     LAN      11  413  1021  153  293   61    3  36  154.0   7.0  5.0  114
     NYN      13  622  1854  240  509  101    3  61  243.0  22.0  4.0  174
     SFN       5  482  1305  198  337   67    6  40  171.0  26.0  7.0  235
     TEX       2  198   729  115  200   40    4  28  115.0  21.0  4.0   73
     TOR       4  459  1408  187  378   96    2  58  223.0   4.0  2.0  190

              so   ibb   hbp    sh    sf  gidp
year team
2007 CIN   127.0  14.0   1.0   1.0  15.0  18.0
     DET   176.0   3.0  10.0   4.0   8.0  28.0
     HOU   212.0   3.0   9.0  16.0   6.0  17.0
     LAN   141.0   8.0   9.0   3.0   8.0  29.0
     NYN   310.0  24.0  23.0  18.0  15.0  48.0
     SFN   188.0  51.0   8.0  16.0   6.0  41.0
     TEX   140.0   4.0   5.0   2.0   8.0  16.0
     TOR   265.0  16.0  12.0   4.0  16.0  38.0
```

--------------------------------

### Round-trip DataFrame with orient='table'

Source: https://github.com/pandas-dev/pandas/blob/main/doc/source/user_guide/io.rst

Use orient='table' with to_json and read_json to preserve metadata such as dtypes and index names in a round-trippable manner.

```python
df = pd.DataFrame(
    {
        "foo": [1, 2, 3, 4],
        "bar": ["a", "b", "c", "d"],
        "baz": pd.date_range("2018-01-01", freq="D", periods=4),
        "qux": pd.Categorical(["a", "b", "c", "c"]),
    },
    index=pd.Index(range(4), name="idx"),
)
df
df.dtypes

df.to_json("test.json", orient="table")
new_df = pd.read_json("test.json", orient="table")
new_df
new_df.dtypes
```

--------------------------------

### Filtration > The `filter` method

Source: https://github.com/pandas-dev/pandas/blob/main/doc/source/user_guide/groupby.rst

The `filter` method takes a User-Defined Function (UDF) that, when applied to
an entire group, returns either `True` or `False`. The result of the `filter`
method is then the subset of groups for which the UDF returned `True`.
