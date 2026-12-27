# pandas — loc iloc apply pivot_table fillna drop_duplicates to_csv

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /pandas-dev/pandas
- Source: Context7 MCP

### Export a pandas DataFrame to CSV using to_csv

Source: https://github.com/pandas-dev/pandas/blob/main/doc/source/getting_started/comparison/comparison_with_sas.rst

The opposite of `read_csv` is `to_csv()`, which writes a DataFrame to a CSV file.

```python
tips.to_csv("tips2.csv")
```

--------------------------------

### Drop duplicates with drop_duplicates()

Source: https://github.com/pandas-dev/pandas/blob/main/doc/source/getting_started/comparison/comparison_with_spreadsheets.rst

Creates a DataFrame with class, student_count, and all_pass columns, then removes duplicate rows. The second call removes duplicates based on a subset of columns.

```python
df = pd.DataFrame(
    {
        "class": ["A", "A", "A", "B", "C", "D"],
        "student_count": [42, 35, 42, 50, 47, 45],
        "all_pass": ["Yes", "Yes", "Yes", "No", "No", "Yes"],
    }
)

df.drop_duplicates()

df.drop_duplicates(["class", "student_count"])
```

--------------------------------

### Identify and remove duplicate rows using duplicated and drop_duplicates

Source: https://github.com/pandas-dev/pandas/blob/main/doc/source/user_guide/indexing.rst

Use duplicated to get a boolean vector indicating duplicate rows, and drop_duplicates to remove them. The keep parameter controls which duplicates are marked or dropped: 'first' (default), 'last', or False (all).

```python
df2 = pd.DataFrame({'a': ['one', 'one', 'two', 'two', 'two', 'three', 'four'],
                    'b': ['x', 'y', 'x', 'y', 'x', 'x', 'x'],
                    'c': np.random.randn(7)})
df2
df2.duplicated('a')
df2.duplicated('a', keep='last')
df2.duplicated('a', keep=False)
df2.drop_duplicates('a')
df2.drop_duplicates('a', keep='last')
df2.drop_duplicates('a', keep=False)
```

--------------------------------

### drop_duplicates with keep keyword

Source: https://github.com/pandas-dev/pandas/blob/main/doc/source/whatsnew/v0.17.0.rst

drop_duplicates and duplicated now accept a keep keyword to target first, last, or all duplicates. The take_last keyword is deprecated.

```pycon
>>> s = pd.Series(['A', 'B', 'C', 'A', 'B', 'D'])
>>> s.drop_duplicates()
0    A
1    B
2    C
5    D
dtype: object
>>> s.drop_duplicates(keep='last')
2    C
3    A
4    B
5    D
dtype: object
>>> s.drop_duplicates(keep=False)
2    C
5    D
dtype: object
```

--------------------------------

### drop_duplicates: keep/subset defaults, inplace return value and deprecation

Source: https://github.com/pandas-dev/pandas/blob/main/pandas/core/frame.py

DataFrame.drop_duplicates signature and docstring in pandas/core/frame.py. Documents the defaults: subset=None (all columns are used to identify duplicates), keep='first' (with 'last' and False options), ignore_index default False. The Returns section states the inplace return-value contract (returns None if inplace=True, otherwise a new DataFrame), and the inplace parameter documents the version caveat: deprecated since 3.1.0 and to be removed in pandas 4.0 per PDEP-8.

```python
    def drop_duplicates(
        self,
        subset: Hashable | Iterable[Hashable] | None = None,
        *,
        keep: DropKeep = "first",
        inplace: bool | lib.NoDefault = lib.no_default,
        ignore_index: bool = False,
    ) -> DataFrame | None:
        """
        Return DataFrame with duplicate rows removed.

        Considering certain columns is optional. Indexes, including time indexes
        are ignored.

        Parameters
        ----------
        subset : column label or iterable of labels, optional
            Only consider certain columns for identifying duplicates, by
            default use all of the columns.
        keep : {'first', 'last', ``False``}, default 'first'
            Determines which duplicates (if any) to keep.

            - 'first' : Drop duplicates except for the first occurrence.
            - 'last' : Drop duplicates except for the last occurrence.
            - ``False`` : Drop all duplicates.

        inplace : bool, default ``False``
            Whether to modify the DataFrame rather than creating a new one.

            .. deprecated:: 3.1.0

                This keyword is deprecated and will be removed in pandas 4.0.
                See the `whatsnew note on PDEP-8
                <https://pandas.pydata.org/docs/dev/whatsnew/v3.1.0.html#deprecation-inplace>`__
                for more details.

        ignore_index : bool, default ``False``
            If ``True``, the resulting axis will be labeled 0, 1, …, n - 1.

        Returns
        -------
        DataFrame or None
            DataFrame with duplicates removed or None if ``inplace=True``.
```
