import pandas as pd

# 1. Load dataset and remove exact duplicates
df = pd.read_csv('games_activity_combined (2.0).csv')
df_clean = df.drop_duplicates().copy()

print(f"Duplicates removed: {len(df) - len(df_clean)}")
print(f"Clean rows remaining: {len(df_clean)}")

# 2. Extract 'game' and 'activity_type' from 'game_activity_name'
df_clean['game'] = df_clean['game_activity_name'].str.extract(r'^(game \d+)')
df_clean['activity_type'] = df_clean['game_activity_name'].str.replace(r'^game \d+:\s*', '', regex=True)

# 3. Audit tracking anomalies (sessions > 24 hours / 86,400 seconds)
outliers = df_clean[df_clean['total_seconds'] > 86400]
print(f"Outlier records (>24h): {len(outliers)} across {outliers['user_id'].nunique()} users")

# 4. Summary by game title
game_summary = df_clean.groupby('game').agg(
    unique_users=('user_id', 'nunique'),
    sessions=('user_id', 'count'),
    total_hours=('total_seconds', lambda x: round(x.sum() / 3600, 1)),
    median_session_min=('total_seconds', lambda x: round(x.median() / 60, 1))
)
print("\n--- Summary by Game ---")
print(game_summary)

# 5. Summary by activity mode
activity_summary = df_clean.groupby('activity_type').agg(
    unique_users=('user_id', 'nunique'),
    total_hours=('total_seconds', lambda x: round(x.sum() / 3600, 1)),
    median_session_min=('total_seconds', lambda x: round(x.median() / 60, 1))
).sort_values('total_hours', ascending=False)
print("\n--- Summary by Activity Type ---")
print(activity_summary)

# 6. User-level segmentation (Device Model & Language)
user_metrics = df_clean.groupby('user_id').agg(
    language=('language', 'first'),
    older_device=('has_older_device_model', 'first'),
    total_hours=('total_seconds', lambda x: x.sum() / 3600),
    active_days=('activity_date', 'nunique')
)

print("\n--- By Older Device Model ---")
print(user_metrics.groupby('older_device').agg(
    users=('total_hours', 'count'),
    median_hours=('total_hours', lambda x: round(x.median(), 1)),
    median_active_days=('active_days', 'median')
))
