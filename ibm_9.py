# STEP: Pipeline: scaling -> polynomial transform -> linear regression
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('poly', PolynomialFeatures(degree=2, include_bias=False)),
    ('linreg', LinearRegression())
])
pipeline.fit(Xf_train, yf_train)
r2_pipeline = pipeline.score(Xf_test, yf_test)
print("Pipeline (Scaler + Poly(2) + LinearRegression) R^2:", r2_pipeline)
save_text(f"R^2 (pipeline poly2): {r2_pipeline}", os.path.join(OUT, "08_pipeline_poly2_r2.txt"))
# STEP: Ridge regression on original features (no poly) with alpha=0.1
ridge = Ridge(alpha=0.1, random_state=42)
scaler = StandardScaler()
# scale features using scaler fitted on training
Xf_train_scaled = scaler.fit_transform(Xf_train)
Xf_test_scaled = scaler.transform(Xf_test)
ridge.fit(Xf_train_scaled, yf_train)
r2_ridge = ridge.score(Xf_test_scaled, yf_test)
print("Ridge (alpha=0.1) R^2:", r2_ridge)
save_text(f"R^2 (ridge alpha=0.1): {r2_ridge}", os.path.join(OUT, "09_ridge_r2.txt"))
