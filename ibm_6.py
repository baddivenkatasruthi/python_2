# STEP: Boxplot comparing price outliers for waterfront vs no waterfront
# Column assumed 'waterfront' (0/1) and 'price'
if "waterfront" not in df.columns or "price" not in df.columns:
    raise KeyError("Dataset must contain 'waterfront' and 'price' columns.")

plt.figure(figsize=(8,6))
sns.boxplot(x='waterfront', y='price', data=df)
plt.title('Price distribution: waterfront (1) vs no waterfront (0)')
plt.xlabel('waterfront')
plt.ylabel('price')
plt.tight_layout()
plt.savefig(os.path.join(OUT, "04_boxplot_waterfront_price.png"), dpi=200)
plt.show()
plt.close()
# Save code screenshot by uploading this figure; the figure file above is ready for submission.
