# optuna — create_study optimize trial suggest_float pruning

- Category: IDE_Data_Science_ML
- Library ID: /optuna/optuna
- Source: Context7 MCP

### Optimize scikit-learn hyperparameters with Optuna

Source: https://github.com/optuna/optuna/blob/master/README.md

Defines an objective function that suggests hyperparameters via trial.suggest_categorical, suggest_float, and suggest_int, then optimizes it with study.optimize for 100 trials. Uses the California housing dataset and mean squared error as the objective. Requires scikit-learn and Optuna.

```python
import optuna
import sklearn


# Define an objective function to be minimized.
def objective(trial):

    # Invoke suggest methods of a Trial object to generate hyperparameters.
    regressor_name = trial.suggest_categorical("regressor", ["SVR", "RandomForest"])
    if regressor_name == "SVR":
        svr_c = trial.suggest_float("svr_c", 1e-10, 1e10, log=True)
        regressor_obj = sklearn.svm.SVR(C=svr_c)
    else:
        rf_max_depth = trial.suggest_int("rf_max_depth", 2, 32)
        regressor_obj = sklearn.ensemble.RandomForestRegressor(max_depth=rf_max_depth)

    X, y = sklearn.datasets.fetch_california_housing(return_X_y=True)
    X_train, X_val, y_train, y_val = sklearn.model_selection.train_test_split(X, y, random_state=0)

    regressor_obj.fit(X_train, y_train)
    y_pred = regressor_obj.predict(X_val)

    error = sklearn.metrics.mean_squared_error(y_val, y_pred)

    return error  # An objective value linked with the Trial object.


study = optuna.create_study()  # Create a new study.
study.optimize(objective, n_trials=100)  # Invoke optimization of the objective function.
```

--------------------------------

### create_study

Source: https://github.com/optuna/optuna/blob/master/docs/source/reference/optuna.rst

Creates a new Optuna study. This function is aliased from optuna.study and is used to initiate a study for hyperparameter optimization.

```APIDOC
## create_study

### Description
Creates a new Optuna study. This function is aliased from optuna.study and is used to initiate a study for hyperparameter optimization.

### Method
Function call

### Endpoint
optuna.create_study
```

--------------------------------

### Creating and resuming a SQLite-backed study with load_if_exists=True, plus best params export

Source: https://github.com/optuna/optuna/blob/master/tutorial/20_recipes/001_rdb.py

Shows how to create a persistent study with SQLite storage ('sqlite:///example-study.db'), resume it after interruption using load_if_exists=True with the same study_name/storage, run more trials with optimize(n_trials=...), and export the best trial params/value. The same file also documents that when resuming with a sampler whose seed argument is set (e.g. TPESampler(seed=...)), the sampler state must be restored via pickle because storage does not persist sampler/pruner state.

```python
import logging
import sys

import optuna

# Add stream handler of stdout to show the messages
optuna.logging.get_logger("optuna").addHandler(logging.StreamHandler(sys.stdout))
study_name = "example-study"  # Unique identifier of the study.
storage_name = f"sqlite:///{study_name}.db"
study = optuna.create_study(study_name=study_name, storage=storage_name)
# ...
def objective(trial):
    x = trial.suggest_float("x", -10, 10)
    return (x - 2) ** 2


study.optimize(objective, n_trials=3)
# ...
study = optuna.create_study(study_name=study_name, storage=storage_name, load_if_exists=True)
study.optimize(objective, n_trials=3)
# ...
print("Best params: ", study.best_params)
print("Best value: ", study.best_value)
print("Best Trial: ", study.best_trial)
print("Trials: ", study.trials)
```

--------------------------------

### Study.tell docstring: pruning a running trial without values and valid arguments

Source: https://github.com/optuna/optuna/blob/master/optuna/study/study.py

The public ask-and-tell API documentation for Study.tell. The example shows that a RUNNING trial is marked PRUNED by calling study.tell(trial, state=TrialState.PRUNED) with no value argument. The Args section states the valid arguments: state must be None, COMPLETE, FAIL or PRUNED; values are required for COMPLETE and must be None for FAIL/PRUNED; and skip_if_finished controls whether telling an already-finished trial raises an exception or is skipped without error.

```python
        Example:

            .. testcode::

                import optuna
                from optuna.trial import TrialState

                # ...

                for _ in range(n_trials):
                    trial = study.ask()

                    lr = trial.suggest_float("lr", 1e-5, 1e-1, log=True)

                    # Iterative gradient descent objective function.
                    x = 3  # Initial value.
                    for step in range(128):
                        y = f(x)

                        trial.report(y, step=step)

                        if trial.should_prune():
                            # Finish the trial with the pruned state.
                            study.tell(trial, state=TrialState.PRUNED)
                            break

                        # ...

                    else:
                        # Finish the trial with the final value after all iterations.
                        study.tell(trial, y)

        Args:
            trial:
                A :class:`~optuna.trial.Trial` object or a trial number.
            values:
                Optional objective value or a sequence of such values in case the study is used
                for multi-objective optimization. Argument must be provided if ``state`` is
                :class:`~optuna.trial.TrialState.COMPLETE` and should be :obj:`None` if ``state``
                is :class:`~optuna.trial.TrialState.FAIL` or
                :class:`~optuna.trial.TrialState.PRUNED`.
            state:
                State to be reported. Must be :obj:`None`,
                :class:`~optuna.trial.TrialState.COMPLETE`,
                :class:`~optuna.trial.TrialState.FAIL` or
                :class:`~optuna.trial.TrialState.PRUNED`.
                If ``state`` is :obj:`None`,
                it will be updated to :class:`~optuna.trial.TrialState.COMPLETE`
                or :class:`~optuna.trial.TrialState.FAIL` depending on whether
                validation for ``values`` reported succeed or not.
            skip_if_finished:
                Flag to control whether exception should be raised when values for already
                finished trial are told. If :obj:`True`, tell is skipped without any error
                when the trial is already finished.
```

--------------------------------

### suggest_float with log and suggest_categorical with conditional parameters

Source: https://github.com/optuna/optuna/blob/master/tutorial/10_key_features/002_configurations.py

Shows a pythonic search space: suggest_float with log=True for logarithmic sampling (learning_rate, svc_c), suggest_categorical for categorical choices, and conditional parameters where a parameter is only suggested based on a categorical branch (if classifier_name == "SVC").

```python
def objective(trial):
    # Categorical parameter
    optimizer = trial.suggest_categorical("optimizer", ["MomentumSGD", "Adam"])

    # Integer parameter
    num_layers = trial.suggest_int("num_layers", 1, 3)

    # Integer parameter (log)
    num_channels = trial.suggest_int("num_channels", 32, 512, log=True)

    # Integer parameter (discretized)
    num_units = trial.suggest_int("num_units", 10, 100, step=5)

    # Floating point parameter
    dropout_rate = trial.suggest_float("dropout_rate", 0.0, 1.0)

    # Floating point parameter (log)
    learning_rate = trial.suggest_float("learning_rate", 1e-5, 1e-2, log=True)

    # Floating point parameter (discretized)
    drop_path_rate = trial.suggest_float("drop_path_rate", 0.0, 1.0, step=0.1)
# ...
def objective(trial):
    classifier_name = trial.suggest_categorical("classifier", ["SVC", "RandomForest"])
    if classifier_name == "SVC":
        svc_c = trial.suggest_float("svc_c", 1e-10, 1e10, log=True)
        classifier_obj = sklearn.svm.SVC(C=svc_c)
    else:
        rf_max_depth = trial.suggest_int("rf_max_depth", 2, 32, log=True)
        classifier_obj = sklearn.ensemble.RandomForestClassifier(max_depth=rf_max_depth)
```
