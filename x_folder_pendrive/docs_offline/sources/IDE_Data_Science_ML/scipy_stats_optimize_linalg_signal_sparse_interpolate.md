# scipy — stats optimize linalg signal sparse interpolate

- Category: IDE_Data_Science_ML
- Library ID: /scipy/scipy
- Source: Context7 MCP

### scipy.sparse improvements

Source: https://github.com/scipy/scipy/blob/main/doc/source/release/1.15.0-notes.rst

New functions `sparse.linalg.is_sptriangular` and
  `sparse.linalg.spbandwidth` mimic the existing dense tools
  `linalg.is_triangular` and `linalg.bandwidth`.

--------------------------------

### Compute gamma distribution stats with shape parameter

Source: https://github.com/scipy/scipy/blob/main/doc/source/tutorial/stats/probability_distributions.rst

Set the shape parameter to 1 to obtain the exponential distribution and compute mean and variance using `stats(moments="mv")`.

```pycon
>>> gamma(1, scale=2.).stats(moments="mv")
(array(2.0), array(4.0))
```

--------------------------------

### spbandwidth

Source: https://github.com/scipy/scipy/blob/main/doc/source/reference/sparse.linalg.rst

Find the bandwidth of a sparse matrix. This function computes the lower and upper bandwidth of a sparse matrix.

```APIDOC
## spbandwidth

### Description
Find the bandwidth of a sparse matrix.

### Method
N/A

### Endpoint
N/A

### Parameters
N/A

### Response
N/A
```

--------------------------------

### scipy.stats improvements

Source: https://github.com/scipy/scipy/blob/main/doc/source/release/1.2.0-notes.rst

scipy.stats.gaussian_kde now has the ability to deal with weighted samples,
and should have a modest improvement in performance

--------------------------------

### Compute distribution statistics using legacy stats method

Source: https://github.com/scipy/scipy/blob/main/doc/source/tutorial/stats/rv_infrastructure.md

Uses the legacy `stats` method to return mean, variance, skewness, and excess kurtosis.

```python
stats.weibull_min.stats(c, moments='mvsk')
```
