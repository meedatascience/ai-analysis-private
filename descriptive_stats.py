import pandas as pd
import numpy as np

def generate_table_1(input_path, output_path):
    df = pd.read_parquet(input_path)

    # Stratify by biomarker_x
    groups = df.groupby('biomarker_x', observed=False)

    stats = []

    # Helper to get stats
    def get_row_stats(col_name, is_categorical=False):
        row = {'Variable': col_name}
        for name, group in groups:
            if is_categorical:
                counts = group[col_name].value_counts()
                total = len(group)
                val_str = ""
                for val, count in counts.items():
                    perc = (count / total) * 100
                    val_str += f"{val}: {count} ({perc:.1f}%); "
                row[f'Biomarker X={name}'] = val_str.strip("; ")
            else:
                mean = group[col_name].mean()
                std = group[col_name].std()
                row[f'Biomarker X={name}'] = f"{mean:.2f} ({std:.2f})"
        return row

    # Overall stats
    overall = {'Variable': 'N'}
    for name, group in groups:
        overall[f'Biomarker X={name}'] = str(len(group))
    stats.append(overall)

    stats.append(get_row_stats('age'))
    stats.append(get_row_stats('sex', True))
    stats.append(get_row_stats('race', True))
    stats.append(get_row_stats('ethnicity', True))
    stats.append(get_row_stats('smoking_status', True))
    stats.append(get_row_stats('alcohol_drinks_per_week'))
    stats.append(get_row_stats('vitamin_z', True))
    stats.append(get_row_stats('biomarker_x_percent_vol'))
    stats.append(get_row_stats('biomarker_x_percent_area'))
    stats.append(get_row_stats('study_time_years'))
    stats.append(get_row_stats('hooliganism_event', True))

    table_1 = pd.DataFrame(stats)
    table_1.to_csv(output_path, index=False)
    print(f"Table 1 saved to {output_path}")
    print(table_1.to_markdown(index=False))

if __name__ == "__main__":
    generate_table_1('data/cleaned_data.parquet', 'table_1.csv')
