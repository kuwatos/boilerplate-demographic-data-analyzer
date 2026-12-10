import pandas as pd


def calculate_demographic_data(print_data=True):
    # Read data from file
    df = pd.read_csv("adult.data.csv")

    # Count people by race
    race_count = df["race"].value_counts()

    # Calculate the average age of men
    average_age_men = round(df.loc[df["sex"] == "Male", "age"].mean(), 1)

    # Calculate the percentage of people with a Bachelor's degree
    percentage_bachelors = round(df["education"].eq("Bachelors").mean() * 100, 1)

    # Split people into groups by education level
    has_advanced_education = df["education"].isin(
        ["Bachelors", "Masters", "Doctorate"]
    )
    higher_education = df.loc[has_advanced_education]
    lower_education = df.loc[~has_advanced_education]

    # Calculate the percentage earning more than 50K in each group
    higher_education_rich = round(
        higher_education["salary"].eq(">50K").mean() * 100, 1
    )
    lower_education_rich = round(
        lower_education["salary"].eq(">50K").mean() * 100, 1
    )

    # Find the minimum weekly work hours
    min_work_hours = df["hours-per-week"].min()

    # Calculate the percentage earning more than 50K among minimum-hours workers
    min_workers = df.loc[df["hours-per-week"] == min_work_hours]
    num_min_workers = len(min_workers)
    rich_min_workers = min_workers["salary"].eq(">50K").sum()
    rich_percentage = round(rich_min_workers / num_min_workers * 100, 1)

    # Find the country with the highest percentage earning more than 50K
    earns_over_50k = df["salary"].eq(">50K")
    country_percentages = earns_over_50k.groupby(df["native-country"]).mean() * 100
    highest_earning_country = country_percentages.idxmax()
    highest_earning_country_percentage = round(
        country_percentages.loc[highest_earning_country], 1
    )

    # Find the most common occupation among people in India earning more than 50K
    in_india = df["native-country"].eq("India")
    top_IN_occupation = (
        df.loc[in_india & earns_over_50k, "occupation"].value_counts().idxmax()
    )

    # DO NOT MODIFY BELOW THIS LINE

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':
        highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }