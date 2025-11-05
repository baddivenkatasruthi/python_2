# STEP: value_counts for a column named 'floors' (or check similar column)
# Count number of houses per unique floors value, convert to dataframe with to_frame()
if "floors" not in df.columns:
    raise KeyError("'floors' column not found in dataframe. Please verify dataset has 'floors' column.")

vc = df['floors'].value_counts().sort_index()
vc_df = vc.to_frame(name="count").reset_index().rename(columns={'index':'floors'})
print(vc_df)
# Save image + text
save_df_image(vc_df, os.path.join(OUT, "03_value_counts_floors.png"), figsize=(6, 0.8*len(vc_df)))
save_text(vc_df.to_string(index=False), os.path.join(OUT, "03_value_counts_floors.txt"))
