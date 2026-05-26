import numpy as np

# now lets make a function to handle outliers using IQR method
# First lets calculate Q1 and Q3
# Then lets calculate IQR
# Then lets calculate lower and upper bound
# Then lets clip the data to the lower and upper bound
def handle_outliers(data):

    for col in data.select_dtypes(include=np.number).columns:

        q1 = data[col].quantile(0.25)
        q3 = data[col].quantile(0.75)

        iqr = q3 - q1

        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr

        data[col] = data[col].clip(lower, upper)

    return data