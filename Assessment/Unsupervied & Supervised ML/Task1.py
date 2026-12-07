import statistics as s


# Define a hardcoded list of at least 15 delivery time values (in minutes) that includes realistic
# values between 20–40 minutes and at least 3 outliers above 75 minutes.

delivery_time =[
    22, 25, 28, 30, 32,
    35, 38, 24, 27, 30,
    29, 31, 36, 40, 26,
    85, 95, 120
]

# Calculate and print the mean, median, mode, variance, and standard deviation using Python's
# built-in statistics module.

print("Mean : ",s.mean(delivery_time))
print("Median : ",s.median(delivery_time))
print("Mode : ",s.mode(delivery_time))
print("Variance : ",s.stdev(delivery_time))
print("Standard Deviation : ",s.variance(delivery_time))

# Determine whether the distribution is left-skewed, right-skewed, or approximately symmetrical
# by comparing the mean and median, and print a clearly worded conclusion.

Median = s.median(delivery_time)
Mean = s.mean(delivery_time)

if Mean > Median:
    print("The distribution is Right-Skewed (Positive Skew).")

elif Mean < Median:
    print("The distribution is Left-Skewed (Negative Skew)")

else:
    print("The distribution is Approximately Symmetrical.")
    
    
# Display a formatted summary report with each statistic labelled and aligned, so the output is
# readable without any additional context.

print("\n========== FOOD DELIVERY STATISTICS REPORT ==========")

print("Mean : ",s.mean(delivery_time))
print("Median : ",s.median(delivery_time))
print("Mode : ",s.mode(delivery_time))
print("Variance : ",s.stdev(delivery_time))
print("Standard Deviation : ",s.variance(delivery_time))

if Mean > Median:
    print("The distribution is Right-Skewed (Positive Skew).")

elif Mean < Median:
    print("The distribution is Left-Skewed (Negative Skew)")

else:
    print("The distribution is Approximately Symmetrical.")
    