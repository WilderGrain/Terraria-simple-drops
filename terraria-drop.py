import pandas as pd
import numpy as np
print("=" * 40)
print("Terraria Item Drop Simulation")
print("=" * 40)

drops = {
    "item": ["Copper Ore", "Iron Ore", "Silver Ore", "Gold Ore", "Platinum Ore"],
    "drop_rate": [0.3, 0.3, 0.2, 0.1, 0.1]
}

df = pd.DataFrame(drops)
print(df)

print("=" * 40)

drop = np.random.choice(
    df["item"],
    p=df["drop_rate"]
)
print(f"drop: {drop}")

print("=" * 40)

def simulate_drops(trials: int = 1000) -> pd.Series:
    print(f"Simulating {trials} drops...")
    results = np.random.choice(
        df["item"],
        size=trials,
        p=df["drop_rate"]
    )
    return pd.Series(results).value_counts()

drop_simulation = simulate_drops(10000)
print(drop_simulation)

print("=" * 40)

print(simulate_drops(7272727))