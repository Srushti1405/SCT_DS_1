import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("data.csv")

# Create bar chart
plt.figure()
plt.bar(data["AgeGroup"], data["Population"])

# Labels and title
plt.xlabel("Age Groups")
plt.ylabel("Population (in Millions)")
plt.title("Population Distribution by Age Group")

# Save output
plt.savefig("output.png")

# Show plot
plt.show()
