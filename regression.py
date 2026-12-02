import csv


def predict_population(species, region, prediction_year):

    years = []
    populations = []

    with open("data/wildlife_data.csv", "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            if row["Species"] == species and row["Region"] == region:

                years.append(float(row["Year"]))
                populations.append(float(row["Population"]))

    if len(years) < 2:
        return None

    average_year = sum(years) / len(years)

    average_population = sum(populations) / len(populations)

    numerator = 0
    denominator = 0

    for i in range(len(years)):

        numerator += (
            (years[i] - average_year) *
            (populations[i] - average_population)
        )

        denominator += (
            (years[i] - average_year) ** 2
        )

    if denominator == 0:
        return None

    slope = numerator / denominator

    intercept = average_population - (slope * average_year)

    predicted_population = (
        intercept + slope * prediction_year
    )

    return max(0, round(predicted_population))