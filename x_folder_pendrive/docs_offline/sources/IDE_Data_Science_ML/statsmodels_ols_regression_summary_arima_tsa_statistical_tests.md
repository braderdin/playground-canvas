# statsmodels — ols regression summary arima tsa statistical tests

- Category: IDE_Data_Science_ML
- Library ID: /websites/statsmodels_stable
- Source: Context7 MCP

### OLS regression results summary

Source: https://www.statsmodels.org/stable/examples/notebooks/generated/regression_diagnostics.html

Output of the fitted OLS model summary, showing coefficients, standard errors, and diagnostic statistics.

```text
                            OLS Regression Results
==============================================================================
Dep. Variable:                Lottery   R-squared:                       0.348
Model:                            OLS   Adj. R-squared:                  0.333
Method:                 Least Squares   F-statistic:                     22.20
Date:                Thu, 27 Aug 2026   Prob (F-statistic):           1.90e-08
Time:                        07:05:53   Log-Likelihood:                -379.82
No. Observations:                  86   AIC:                             765.6
Df Residuals:                      83   BIC:                             773.0
Df Model:                           2
Covariance Type:            nonrobust
===================================================================================
                      coef    std err          t      P>|t|      [0.025      0.975]
-----------------------------------------------------------------------------------
Intercept         246.4341     35.233      6.995      0.000     176.358     316.510
Literacy           -0.4889      0.128     -3.832      0.000      -0.743      -0.235
np.log(Pop1831)   -31.3114      5.977     -5.239      0.000     -43.199     -19.424
==============================================================================
Omnibus:                        3.713   Durbin-Watson:                   2.019
Prob(Omnibus):                  0.156   Jarque-Bera (JB):                3.394
Skew:                          -0.487   Prob(JB):                        0.183
Kurtosis:                       3.003   Cond. No.                         702.
==============================================================================

Notes:
[1] Standard Errors assume that the covariance matrix of the errors is correctly specified.
```

--------------------------------

### Fit OLS model and print summary

Source: https://www.statsmodels.org/stable/gettingstarted.html

Describes the model with sm.OLS, fits it with mod.fit(), and prints the summary. The output shows the OLS Regression Results table with coefficients, R-squared, and other statistics.

```python
In [13]: mod = sm.OLS(y, X)    # Describe model

In [14]: res = mod.fit()       # Fit model

In [15]: print(res.summary())   # Summarize model
```

```text
                            OLS Regression Results                            
==============================================================================
Dep. Variable:                Lottery   R-squared:                       0.338
Model:                            OLS   Adj. R-squared:                  0.287
Method:                 Least Squares   F-statistic:                     6.636
Date:                Thu, 27 Aug 2026   Prob (F-statistic):           1.07e-05
Time:                        07:07:34   Log-Likelihood:                -375.30
No. Observations:                  85   AIC:                             764.6
Df Residuals:                      78   BIC:                             781.7
Df Model:                           6                                         
Covariance Type:            nonrobust                                         
===============================================================================
                  coef    std err          t      P>|t|      [0.025      0.975]
-------------------------------------------------------------------------------
Intercept      38.6517      9.456      4.087      0.000      19.826      57.478
Region[T.E]   -15.4278      9.727     -1.586      0.117     -34.793       3.938
Region[T.N]   -10.0170      9.260     -1.082      0.283     -28.453       8.419
Region[T.S]    -4.5483      7.279     -0.625      0.534     -19.039       9.943
Region[T.W]   -10.0913      7.196     -1.402      0.165     -24.418       4.235
Literacy       -0.1858      0.210     -0.886      0.378      -0.603       0.232
Wealth          0.4515      0.103      4.390      0.000       0.247       0.656
==============================================================================
Omnibus:                        3.049   Durbin-Watson:                   1.785
Prob(Omnibus):                  0.218   Jarque-Bera (JB):                2.694
Skew:                          -0.340   Prob(JB):                        0.260
Kurtosis:                       2.454   Cond. No.                         371.
==============================================================================

Notes:
[1] Standard Errors assume that the covariance matrix of the errors is correctly specified.
```

--------------------------------

### Regression Diagnostics and Specification Tests > Autocorrelation Tests

Source: https://www.statsmodels.org/stable/diagnostic.html

This group of test whether the regression residuals are not autocorrelated. They assume that observations are ordered by time.

`durbin_watson`

- Durbin-Watson test for no autocorrelation of residuals

- printed with summary()

`acorr_ljungbox`

- Ljung-Box test for no autocorrelation of residuals

- also returns Box-Pierce statistic

`acorr_breusch_godfrey`

- Breusch-Pagan test for no autocorrelation of residuals

missing

- ?

--------------------------------

### Print OLS regression summary

Source: https://www.statsmodels.org/stable/examples/notebooks/generated/interactions_anova.html

Prints the full OLS regression summary for the fitted ANOVA model. The summary includes coefficients, R-squared (0.618), and diagnostics such as Durbin-Watson and Omnibus tests.

```python
print(rehab_lm.summary())
```

```text
                            OLS Regression Results
==============================================================================
Dep. Variable:                   Time   R-squared:                       0.618
Model:                            OLS   Adj. R-squared:                  0.581
Method:                 Least Squares   F-statistic:                     16.96
Date:                Thu, 27 Aug 2026   Prob (F-statistic):           4.13e-05
Time:                        06:58:11   Log-Likelihood:                -68.286
No. Observations:                  24   AIC:                             142.6
Df Residuals:                      21   BIC:                             146.1
Df Model:                           2
Covariance Type:            nonrobust
===================================================================================
                      coef    std err          t      P>|t|      [0.025      0.975]
-----------------------------------------------------------------------------------
Intercept          38.0000      1.574     24.149      0.000      34.728      41.272
C(Fitness)[T.2]    -6.0000      2.111     -2.842      0.010     -10.390      -1.610
C(Fitness)[T.3]   -14.0000      2.404     -5.824      0.000     -18.999      -9.001
==============================================================================
Omnibus:                        0.163   Durbin-Watson:                   2.209
Prob(Omnibus):                  0.922   Jarque-Bera (JB):                0.211
Skew:                          -0.163   Prob(JB):                        0.900
Kurtosis:                       2.675   Cond. No.                         3.80
==============================================================================

Notes:
[1] Standard Errors assume that the covariance matrix of the errors is correctly specified.
```

--------------------------------

### Generate data and fit OLS regression with statsmodels

Source: https://www.statsmodels.org/stable/

Creates artificial data with two regressors plus a constant, fits an OLS model using statsmodels.api.OLS, and prints the summary. The output shows the regression results table with coefficients, R-squared, and diagnostic statistics.

```python
In [7]: import numpy as np

In [8]: import statsmodels.api as sm

# Generate artificial data (2 regressors + constant)
In [9]: nobs = 100

In [10]: X = np.random.random((nobs, 2))

In [11]: X = sm.add_constant(X)

In [12]: beta = [1, .1, .5]

In [13]: e = np.random.random(nobs)

In [14]: y = np.dot(X, beta) + e

# Fit regression model
In [15]: results = sm.OLS(y, X).fit()

# Inspect the results
In [16]: print(results.summary())
```

```text
                            OLS Regression Results                            
==============================================================================
Dep. Variable:                      y   R-squared:                       0.229
Model:                            OLS   Adj. R-squared:                  0.213
Method:                 Least Squares   F-statistic:                     14.42
Date:                Thu, 27 Aug 2026   Prob (F-statistic):           3.29e-06
Time:                        07:07:36   Log-Likelihood:                -20.457
No. Observations:                 100   AIC:                             46.91
Df Residuals:                      97   BIC:                             54.73
Df Model:                           2                                         
Covariance Type:            nonrobust                                         
==============================================================================
                 coef    std err          t      P>|t|      [0.025      0.975]
------------------------------------------------------------------------------
const          1.6190      0.080     20.301      0.000       1.461       1.777
x1            -0.1157      0.106     -1.093      0.277      -0.326       0.094
x2             0.5065      0.097      5.197      0.000       0.313       0.700
==============================================================================
Omnibus:                       37.062   Durbin-Watson:                   2.409
Prob(Omnibus):                  0.000   Jarque-Bera (JB):                6.511
Skew:                          -0.139   Prob(JB):                       0.0386
Kurtosis:                       1.781   Cond. No.                         5.32
==============================================================================

Notes:
[1] Standard Errors assume that the covariance matrix of the errors is correctly specified.
```
