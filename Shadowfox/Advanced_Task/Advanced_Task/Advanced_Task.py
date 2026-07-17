
import pandas as pd

print("\nCricket Fielding Analysis Started\n")


df = pd.read_csv("E:\\Coding\\Python\\fielding_data.csv")

print("Dataset Loaded Successfully\n")

print("First 5 Rows:\n")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

df = df.dropna(subset=['Player Name'])


df['Pick'] = df['Pick'].fillna("")
df['Throw'] = df['Throw'].fillna("")

# Fill missing Runs
df['Runs'] = df['Runs'].fillna(0)

print("\nData Cleaned Successfully")


print("\nMatch Information")

print("Match No:", df['Match No.'].iloc[0])
print("Team:", df['Teams'].iloc[0])
print("Venue:", df['Venue'].iloc[0])
print("Stadium:", df['Stadium'].iloc[0])


players = df['Player Name'].unique()

print("\nPlayers Found:")

for p in players:
    print("-",p)


results = []

for player in players:

    pdata = df[df['Player Name'] == player]

    # Counts

    CP = (pdata['Pick'] == 'Y').sum()
    GT = (pdata['Throw'] == 'Y').sum()

    C = (pdata['Pick'] == 'C').sum()
    DC = (pdata['Pick'] == 'DC').sum()
    S = (pdata['Pick'] == 'S').sum()

    RO = (pdata['Throw'] == 'RO').sum()
    MR = (pdata['Throw'] == 'MR').sum()
    DH = (pdata['Throw'] == 'DH').sum()

    RS = pdata['Runs'].sum()


   

    PS = (
        CP*1 +
        GT*1 +
        C*3 -
        DC*3 +
        S*3 +
        RO*3 -
        MR*2 +
        DH*2 +
        RS
    )

    results.append([
        player,
        CP,
        GT,
        C,
        DC,
        S,
        RO,
        MR,
        DH,
        RS,
        PS
    ])



summary = pd.DataFrame(results, columns=[

"Player Name",
"Clean Picks",
"Good Throws",
"Catches",
"Dropped Catches",
"Stumpings",
"Run Outs",
"Missed Run Outs",
"Direct Hits",
"Runs Saved",
"Performance Score"

])


print("\nPerformance Matrix\n")

print(summary)


best = summary.sort_values(
    by="Performance Score",
    ascending=False
)

print("\nBest Fielders Ranking\n")

print(best)



summary.to_csv(
    "performance_matrix.csv",
    index=False
)

print("\nPerformance Matrix Saved as performance_matrix.csv")



print("\nAnalysis Completed Successfully\n")

print("\nDataset Summary")

print("Total Fielding Events:", len(df))

print("Total Players:", df['Player Name'].nunique())

print("Total Overs Recorded:", df['Overcount'].max())

print("\nFielding Action Summary")

print("Total Clean Picks:", (df['Pick'] == 'Y').sum())

print("Total Good Throws:", (df['Throw'] == 'Y').sum())

print("Total Catches:", (df['Pick'] == 'C').sum())

print("Total Dropped Catches:", (df['Pick'] == 'DC').sum())

print("Total Run Outs:", (df['Throw'] == 'RO').sum())

print("Total Missed Run Outs:", (df['Throw'] == 'MR').sum())

print("Total Direct Hits:", (df['Throw'] == 'DH').sum())

print("Total Runs Saved:", df['Runs'].sum())

print("\nFielding Action Summary")

print("Total Clean Picks:", (df['Pick'] == 'Y').sum())

print("Total Good Throws:", (df['Throw'] == 'Y').sum())

print("Total Catches:", (df['Pick'] == 'C').sum())

print("Total Dropped Catches:", (df['Pick'] == 'DC').sum())

print("Total Run Outs:", (df['Throw'] == 'RO').sum())

top_player = best.iloc[0]

print("\nBest Fielder:")

print(top_player['Player Name'],
      "with Performance Score:",
      top_player['Performance Score'])

import matplotlib.pyplot as plt

plt.figure()

plt.bar(summary["Player Name"],
        summary["Performance Score"])

plt.title("Player Performance Score")

plt.xlabel("Players")

plt.ylabel("Performance Score")

plt.xticks(rotation=45)

plt.show()

plt.figure()

plt.bar(summary["Player Name"],
        summary["Clean Picks"])

plt.title("Clean Picks Comparison")

plt.xlabel("Players")

plt.ylabel("Clean Picks")

plt.xticks(rotation=45)

plt.show()