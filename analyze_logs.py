# analyze_logs.py
import pandas as pd

INPUT = "task_logs.csv"
OUTPUT_SUMMARY = "summary_report.txt"
TIME_PER_USER_CSV = "time_per_user.csv"
TIME_PER_TASK_CSV = "time_per_task.csv"

def safe_parse_ts(s):
    try:
        return pd.to_datetime(s)
    except Exception:
        return pd.NaT

def main():
    print("Reading", INPUT)
    df = pd.read_csv(INPUT)

    # Parse and clean
    df['start_parsed'] = df['start'].apply(safe_parse_ts)
    df['duration_min'] = pd.to_numeric(df['duration_min'], errors='coerce')

    # Mark invalid rows
    df['valid'] = True
    df.loc[df['duration_min'].isna(), 'valid'] = False
    df.loc[df['start_parsed'].isna(), 'valid'] = False
    df.loc[df['duration_min'] < 0, 'valid'] = False

    invalid_rows = df[~df['valid']].copy()
    valid_df = df[df['valid']].copy()

    # Aggregations
    time_per_user = valid_df.groupby('user', as_index=False)['duration_min'].sum().sort_values('duration_min', ascending=False)
    time_per_task = valid_df.groupby('task_type', as_index=False)['duration_min'].sum().sort_values('duration_min', ascending=False)
    top_3_tasks = time_per_task.head(3)

    # Print to console
    print("\n==== Invalid rows (please inspect) ====")
    if invalid_rows.empty:
        print("None")
    else:
        print(invalid_rows.to_string(index=False))

    print("\n==== Total time per user (minutes) ====")
    print(time_per_user.to_string(index=False))

    print("\n==== Total time per task_type (minutes) ====")
    print(time_per_task.to_string(index=False))

    print("\n==== Top 3 task types by total time ====")
    print(top_3_tasks.to_string(index=False))

    # Save outputs
    time_per_user.to_csv(TIME_PER_USER_CSV, index=False)
    time_per_task.to_csv(TIME_PER_TASK_CSV, index=False)

    with open(OUTPUT_SUMMARY, "w", encoding="utf-8") as f:
        f.write("Top 3 tasks:\n")
        f.write(top_3_tasks.to_csv(index=False))
        f.write("\nInvalid rows:\n")
        if invalid_rows.empty:
            f.write("None\n")
        else:
            invalid_rows.to_csv(f, index=False)
    print(f"\nSaved {TIME_PER_USER_CSV}, {TIME_PER_TASK_CSV}, and {OUTPUT_SUMMARY}")

if __name__ == "__main__":
    main()
