import pandas as pd

# Data inladen
df = pd.read_csv("data/pg_staffing.csv")

# Datum goed zetten
df["Date"] = pd.to_datetime(df["Date"])

# Eerste check
print("Eerste rijen:")
print(df.head())

# Basis informatie
print("\nDataset info:")
print(df.info())

# Werkdruk analyse per dienst
print("\nGemiddelde werkdruk per dienst:")
print(df.groupby("Shift")["Patients"].mean())

# Verschil tussen geplande en aanwezige medewerkers
df["Staff_Difference"] = df["Planned_Staff"] - df["Present_Staff"]

print("\nGemiddeld personeelstekort per dienst:")
print(df.groupby("Shift")["Staff_Difference"].mean())

# Hoogste werkdruk dagen
print("\nTop 5 drukste momenten:")
print(df.sort_values("Patients", ascending=False).head(5))

print("\nAnalyse klaar!")
