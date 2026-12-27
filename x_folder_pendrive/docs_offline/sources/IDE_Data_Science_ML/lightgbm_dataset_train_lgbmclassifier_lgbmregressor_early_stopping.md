# lightgbm — Dataset train LGBMClassifier LGBMRegressor early stopping

- Category: IDE_Data_Science_ML
- Library ID: /lightgbm-org/lightgbm
- Source: Context7 MCP

### How fit() wires callbacks, eval data, and eval metrics into training, and populates best_iteration_

Source: https://github.com/lightgbm-org/lightgbm/blob/main/python-package/lightgbm/sklearn.py

Inside fit(), the validation sets built from eval_set are passed as valid_sets, callable eval_metric entries as feval, and user callbacks (e.g. early_stopping()) are copied and passed to lightgbm.train() along with record_evaluation. After training, self._best_iteration (which backs the best_iteration_ property) is taken from Booster.best_iteration, which is only populated when the early_stopping() callback was used.

```python
        evals_result: _EvalResultDict = {}
        callbacks.append(record_evaluation(evals_result))

        self._Booster = train(
            params=params,
            train_set=train_set,
            num_boost_round=self.n_estimators,
            valid_sets=valid_sets,
            valid_names=eval_names,
            feval=eval_metrics_callable,  # type: ignore[arg-type]
            init_model=init_model,
            callbacks=callbacks,
        )

        # ...
        self._evals_result = evals_result
        self._best_iteration = self._Booster.best_iteration
        self._best_score = self._Booster.best_score
```

--------------------------------

### fit() signature with sample_weight, eval_set, eval_metric, and callbacks

Source: https://github.com/lightgbm-org/lightgbm/blob/main/python-package/lightgbm/sklearn.py

The scikit-learn fit() interface inherited by LGBMRegressor (from LGBMModel). sample_weight weights the training samples, eval_set (or the newer eval_X/eval_y) provides validation sets, eval_metric selects the evaluation metric(s), and callbacks accepts e.g. early_stopping(); all of these are optional keyword arguments of fit().

```python
    def fit(
        self,
        X: _LGBM_ScikitMatrixLike,
        y: _LGBM_LabelType,
        sample_weight: Optional[_LGBM_WeightType] = None,
        init_score: Optional[_LGBM_InitScoreType] = None,
        group: Optional[_LGBM_GroupType] = None,
        eval_set: Optional[List[_LGBM_ScikitValidSet]] = None,
        eval_names: Optional[List[str]] = None,
        eval_sample_weight: Optional[List[_LGBM_WeightType]] = None,
        eval_class_weight: Optional[List[float]] = None,
        eval_init_score: Optional[List[_LGBM_InitScoreType]] = None,
        eval_group: Optional[List[_LGBM_GroupType]] = None,
        eval_metric: Optional[_LGBM_ScikitEvalMetricType] = None,
        feature_name: _LGBM_FeatureNameConfiguration = "auto",
        categorical_feature: _LGBM_CategoricalFeatureConfiguration = "auto",
        callbacks: Optional[List[Callable]] = None,
        init_model: Optional[Union[str, Path, Booster, "LGBMModel"]] = None,
        *,
        eval_X: Optional[Union[_LGBM_ScikitMatrixLike, Tuple[_LGBM_ScikitMatrixLike]]] = None,
        eval_y: Optional[Union[_LGBM_LabelType, Tuple[_LGBM_LabelType]]] = None,
    ) -> "LGBMModel":
```

--------------------------------

### Early Stopping

Source: https://github.com/lightgbm-org/lightgbm/blob/main/docs/Python-Intro.rst

If you have a validation set, you can use early stopping to find the optimal number of boosting rounds.
Early stopping requires at least one set in `valid_sets`. If there is more than one, it will use all of them except the training data:

```python
bst = lgb.train(param, train_data, num_round, valid_sets=valid_sets, callbacks=[lgb.early_stopping(stopping_rounds=5)])
bst.save_model('model.txt', num_iteration=bst.best_iteration)
```

The model will train until the validation score stops improving.
Validation score needs to improve at least every `stopping_rounds` to continue training.

The index of iteration that has the best performance will be saved in the `best_iteration` field if early stopping logic is enabled by setting `early_stopping` callback.
Note that `train()` will return a model from the best iteration.

This works with both metrics to minimize (L2, log loss, etc.) and to maximize (NDCG, AUC, etc.).
Note that if you specify more than one evaluation metric, all of them will be used for early stopping.
However, you can change this behavior and make LightGBM check only the first metric for early stopping by passing `first_metric_only=True` in `early_stopping` callback constructor.

--------------------------------

### LGBMClassifier.fit builds the gradient boosting (multiclass) model from the training set

Source: https://github.com/lightgbm-org/lightgbm/blob/main/python-package/lightgbm/sklearn.py

The fit method of LGBMClassifier trains the classifier on features X and labels y, accepting optional eval_set for validation, eval_metric, callbacks (e.g. early_stopping), and categorical_feature. It returns the fitted LGBMClassifier itself, so it can be chained with predict_proba.

```python
    def fit(  # type: ignore[override]
        self,
        X: _LGBM_ScikitMatrixLike,
        y: _LGBM_LabelType,
        sample_weight: Optional[_LGBM_WeightType] = None,
        init_score: Optional[_LGBM_InitScoreType] = None,
        eval_set: Optional[List[_LGBM_ScikitValidSet]] = None,
        eval_names: Optional[List[str]] = None,
        eval_sample_weight: Optional[List[_LGBM_WeightType]] = None,
        eval_class_weight: Optional[List[float]] = None,
        eval_init_score: Optional[List[_LGBM_InitScoreType]] = None,
        eval_metric: Optional[_LGBM_ScikitEvalMetricType] = None,
        feature_name: _LGBM_FeatureNameConfiguration = "auto",
        categorical_feature: _LGBM_CategoricalFeatureConfiguration = "auto",
        callbacks: Optional[List[Callable]] = None,
        init_model: Optional[Union[str, Path, Booster, LGBMModel]] = None,
        *,
        eval_X: Optional[Union[_LGBM_ScikitMatrixLike, Tuple[_LGBM_ScikitMatrixLike]]] = None,
        eval_y: Optional[Union[_LGBM_LabelType, Tuple[_LGBM_LabelType]]] = None,
    ) -> "LGBMClassifier":
```

--------------------------------

### lgb.train

Source: https://github.com/lightgbm-org/lightgbm/blob/main/R-package/man/lgb.train.Rd

Trains a LightGBM model using the provided parameters, data, and validation sets. Returns a trained lgb.Booster object.

```APIDOC
## lgb.train

### Description
Low-level R interface to train a LightGBM model. Unlike `lightgbm`, this function is focused on performance (e.g. speed, memory efficiency). It is also less likely to have breaking API changes in new releases than `lightgbm`.

### Usage
```r
lgb.train(
  params = list(),
  data,
  nrounds = 100L,
  valids = list(),
  obj = NULL,
  eval = NULL,
  verbose = 1L,
  record = TRUE,
  eval_freq = 1L,
  init_model = NULL,
  early_stopping_rounds = NULL,
  callbacks = list(),
  reset_data = FALSE,
  serializable = TRUE
)
```

### Parameters

- **params** (list) - Optional. A list of parameters. See the "Parameters" section of the documentation for a list of parameters and valid values.
- **data** (lgb.Dataset) - Required. A `lgb.Dataset` object, used for training. Some functions, such as `lgb.cv`, may allow you to pass other types of data like `matrix` and then separately supply `label` as a keyword argument.
- **nrounds** (integer) - Optional. Number of training rounds. Default: 100L.
- **valids** (list) - Optional. A list of `lgb.Dataset` objects, used for validation.
- **obj** (character/function) - Optional. Objective function, can be character or custom objective function. Examples include `regression`, `regression_l1`, `huber`, `binary`, `lambdarank`, `multiclass`, `multiclass`.
- **eval** (character/function/list) - Optional. Evaluation function(s). Can be a character vector, function, or list with a mixture of strings and functions. See the "metric" section of the documentation for valid metrics. Custom functions should accept `preds` and `dtrain` and return a named list with `name`, `value`, and `higher_better`.
- **verbose** (integer) - Optional. Verbosity for output. If <= 0 and `valids` has been provided, also disables printing of evaluation during training. Default: 1L.
- **record** (logical) - Optional. TRUE will record iteration message to `booster$record_evals`. Default: TRUE.
- **eval_freq** (integer) - Optional. Evaluation output frequency, only effective when verbose > 0 and `valids` has been provided. Default: 1L.
- **init_model** (character/lgb.Booster) - Optional. Path of model file or `lgb.Booster` object, will continue training from this model.
- **early_stopping_rounds** (integer) - Optional. Activates early stopping. When non-null, training stops if evaluation of any metric on any validation set fails to improve for `early_stopping_rounds` consecutive boosting rounds. If training stops early, the returned model will have attribute `best_iter` set to the iteration number of the best iteration.
- **callbacks** (list) - Optional. List of callback functions that are applied at each iteration.
- **reset_data** (logical) - Optional. Setting to TRUE (not the default) will transform the booster model into a predictor model which frees up memory and the original datasets. Default: FALSE.
- **serializable** (logical) - Optional. Whether to make the resulting objects serializable through functions such as `save` or `saveRDS` (see section "Model serialization"). Default: TRUE.

### Return Value
A trained booster model `lgb.Booster`.

### Early Stopping
"early stopping" refers to stopping the training process if the model's performance on a given validation set does not improve for several consecutive iterations.
```
