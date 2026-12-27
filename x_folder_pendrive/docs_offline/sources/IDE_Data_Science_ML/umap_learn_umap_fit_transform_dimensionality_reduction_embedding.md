# umap-learn — UMAP fit_transform dimensionality reduction embedding

- Category: IDE_Data_Science_ML
- Library ID: /websites/umap-learn_readthedocs_io_en
- Source: Context7 MCP

### fit_transform() (umap.umap_.UMAP method)

Source: https://umap-learn.readthedocs.io/en/latest/genindex.html

Fits the UMAP model to the data and returns the transformed embedding in one step. This is a convenience method for users.

```APIDOC
## fit_transform() (umap.umap_.UMAP method)

### Description
Fits the UMAP model to the data and returns the transformed embedding in one step. This is a convenience method for users.

### Method
fit_transform
```

--------------------------------

### Fit UMAP with n_neighbors=5 on Fashion MNIST

Source: https://umap-learn.readthedocs.io/en/latest/supervised.html

Instantiates a UMAP object with n_neighbors=5 to focus on local structure and calls fit_transform() on the data. By default UMAP reduces to two dimensions. The displayed output shows the computation took about 1 minute 45 seconds of user time and 1 minute 26 seconds of wall time for 70,000 data points in 784-dimensional space.

```python
%%time
embedding = umap.UMAP(n_neighbors=5).fit_transform(data)
```

```text
CPU times: user 1min 45s, sys: 7.22 s, total: 1min 52s
Wall time: 1min 26s
```

--------------------------------

### Fit UMAP reducer and get embedding shape

Source: https://umap-learn.readthedocs.io/en/latest/basic_usage.html

Trains the UMAP reducer on scaled penguin data using fit_transform, which calls fit and returns the transformed data as a numpy array. The output shows the embedding has 333 samples and 2 features, because UMAP reduces to 2D by default.

```python
embedding = reducer.fit_transform(scaled_penguin_data)
embedding.shape
```

```text
(333, 2)
```

--------------------------------

### UMAP fit_transform method

Source: https://umap-learn.readthedocs.io/en/latest/_modules/umap/umap_.html

Fits the model to X and returns the embedding or graph depending on transform_mode. If output_dens is set, returns a tuple with local radii. Handles dtype casting for floating input.

```python
    def fit_transform(self, X, y=None, ensure_all_finite=True, **kwargs):
        """Fit X into an embedded space and return that transformed
        output.

        Parameters
        ----------
        X : array, shape (n_samples, n_features) or (n_samples, n_samples)
            If the metric is 'precomputed' X must be a square distance
            matrix. Otherwise it contains a sample per row.

        y : array, shape (n_samples)
            A target array for supervised dimension reduction. How this is
            handled is determined by parameters UMAP was instantiated with.
            The relevant attributes are ``target_metric`` and
            ``target_metric_kwds``.

        ensure_all_finite : Whether to raise an error on np.inf, np.nan, pd.NA in array.
            The possibilities are: - True: Force all values of array to be finite.
                                   - False: accepts np.inf, np.nan, pd.NA in array.
                                   - 'allow-nan': accepts only np.nan and pd.NA values in array.
                                     Values cannot be infinite.

        **kwargs : Any additional keyword arguments are passed to _fit_embed_data.

        Returns
        -------
        X_new : array, shape (n_samples, n_components)
            Embedding of the training data in low-dimensional space.

        or a tuple (X_new, r_orig, r_emb) if ``output_dens`` flag is set,
        which additionally includes:

        r_orig: array, shape (n_samples)
            Local radii of data points in the original data space (log-transformed).

        r_emb: array, shape (n_samples)
            Local radii of data points in the embedding (log-transformed).
        """
        _input_dtype = getattr(X, "dtype", None)
        self.fit(X, y, ensure_all_finite, **kwargs)
        if self.transform_mode == "embedding":
            embedding = self.embedding_
            if _input_dtype is not None and np.issubdtype(_input_dtype, np.floating):
                embedding = embedding.astype(_input_dtype, copy=False)
            if self.output_dens:
                return embedding, self.rad_orig_, self.rad_emb_
            else:
                return embedding
        elif self.transform_mode == "graph":
            return self.graph_
        else:
            raise ValueError(
                "Unrecognized transform mode {}; should be one of 'embedding' or 'graph'".format(
                    self.transform_mode
                )
            )
```

--------------------------------

### Source code for umap.umap_

Source: https://umap-learn.readthedocs.io/en/latest/_modules/umap/umap_.html

    def fit_transform(self, X, y=None, ensure_all_finite=True, **kwargs):
        """Fit X into an embedded space and return that transformed
        output.

        Parameters
        ----------
        X : array, shape (n_samples, n_features) or (n_samples, n_samples)
            If the metric is 'precomputed' X must be a square distance
            matrix. Otherwise it contains a sample per row.

        y : array, shape (n_samples)
            A target array for supervised dimension reduction. How this is
            handled is determined by parameters UMAP was instantiated with.
            The relevant attributes are ``target_metric`` and
            ``target_metric_kwds``.

        ensure_all_finite : Whether to raise an error on np.inf, np.nan, pd.NA in array.
            The possibilities are: - True: Force all values of array to be finite.
                                   - False: accepts np.inf, np.nan, pd.NA in array.
                                   - 'allow-nan': accepts only np.nan and pd.NA values in array.
                                     Values cannot be infinite.

        **kwargs : Any additional keyword arguments are passed to _fit_embed_data.

        Returns
        -------
        X_new : array, shape (n_samples, n_components)
            Embedding of the training data in low-dimensional space.

        or a tuple (X_new, r_orig, r_emb) if ``output_dens`` flag is set,
        which additionally includes:

        r_orig: array, shape (n_samples)
            Local radii of data points in the original data space (log-transformed).

        r_emb: array, shape (n_samples)
            Local radii of data points in the embedding (log-transformed).
        """
        _input_dtype = getattr(X, "dtype", None)
        self.fit(X, y, ensure_all_finite, **kwargs)
        if self.transform_mode == "embedding":
            embedding = self.embedding_
            if _input_dtype is not None and np.issubdtype(_input_dtype, np.floating):
                embedding = embedding.astype(_input_dtype, copy=False)
            if self.output_dens:
                return embedding, self.rad_orig_, self.rad_emb_
            else:
                return embedding
        elif self.transform_mode == "graph":
            return self.graph_
        else:
            raise ValueError(
                "Unrecognized transform mode {}; should be one of 'embedding' or 'graph'".format(
                    self.transform_mode
                )
            )
