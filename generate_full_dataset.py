import pandas as pd

routes_data = {
    "1C": [
        "Ondipudur","Singanallur","Uzhavar Sandhai","Boat House","Rajalakshmi Mill",
        "Central Studios","Andal Marriage Hall","Alvernia School","Sowripalayam Pirivu",
        "Ramanathapuram","Olympus","Chinthamani","Sungam","Air India","Rainbow",
        "Government Hospital","Railway Station","Collector Office","DSP Office",
        "CSI Church","RS Puram","TNAU","Botanical Garden","Mullai Nagar","Vadavalli"
    ],
    "90A": [
        "Somanur","Power House","Sangeetha Theatre","Krishnapuram","Karumathampatti",
        "Prema Hospital","Kaniyur","Kaniyur Check Post","Kollupalayam","KPR Institute",
        "Thennampalayam","Sulur Pirivu","Neelambur","Le Meridien","Chinniyampalayam",
        "RGP Pudur","PLS Nagar","Thottipalayam Pirivu","Goldwins","KMCH","SITRA",
        "Aravind Eye Hospital","Codissia","CIT College","Hope College","PSG Tech",
        "Lakshmi Mills","GKNM Hospital","Anna Statue","Town Hall","Ukkadam"
    ],
    "20A": [
        "Gandhipuram","Women Polytechnic","Mani School","Parsan Kaikadai","Lakshmi Mills",
        "Nava India","Peelamedu","Krishnammal College","Fun Mall","Varadharaja Mills",
        "Hope College","CIT College","Codissia","SITRA","KMCH","Neelambur","Sulur Pirivu",
        "Kaniyur","Karumathampatti","Somanur"
    ],
     "140": [
        "Gandhipuram","Women Polytechnic","Mani School","Parsan Kaikadai","Lakshmi Mills",
        "Nava India","Esso Bunk","Peelamedu","Krishnammal College","Fun Mall",
        "Varadharaja Mills","Hope College","Manis Theatre","Ramanujam Nagar",
        "Lions Singanallur","Karthikeya Mill","ESI Singanallur","Vardharajapuram","Singanallur"
    ],

    "74": [
        "Gandhipuram","Women Polytechnic","Kuppusami Naidu Hospital","Lakshmi Mills",
        "Nava India","Esso Bunk","Peelamedu","Krishnammal College","Varadharaja Mills",
        "Hope College","Manis Theatre","Ramanujam Nagar","Karthikeya Mill",
        "ESI Singanallur","Vardharajapuram","Singanallur","Sri Garden",
        "L G Nagar","Vellalore","Karikkadai","Rice Mill Vellalore","Edayarpalayam"
    ]
}

HOTSPOT_STOPS = {
    "PSG Tech","CIT College","KMCH","Lakshmi Mills","Krishnammal College",
    "Codissia","SITRA","Gandhipuram","Railway Station","Town Hall","Ukkadam",
}
 
days       = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
time_slots = ["5:00-5:15","5:15-5:30","5:30-5:45","6:00-6:15",
              "8:00-8:15","8:15-8:30","8:30-8:45"]
 
 
def crowd_label(time_slot: str, stop: str, idx: int, total: int) -> int:
    """
    Deterministic crowd level (0=Empty, 1=Moderate, 2=Crowded).
    Rules based on time-of-day, stop position, and hotspot status.
    NO RANDOM NOISE.
    """
    is_hotspot = stop in HOTSPOT_STOPS
    frac       = idx / total   # 0.0 at terminus → 1.0 at end
 
    # Peak hour (8 AM) — always crowded everywhere
    if "8:" in time_slot:
        return 2
 
    # Early morning (6 AM) — mostly empty
    if time_slot == "6:00-6:15":
        if frac <= 0.4:   return 0
        if is_hotspot:    return 1
        return 0
 
    # Pre-dawn (5 AM) — builds up through the route
    if frac <= 0.20:      return 0   # first 20% of stops: empty
    if is_hotspot:        return 2   # hotspot: crowded
    if frac <= 0.60:      return 1   # middle section: moderate
    return 1                         # tail: moderate
 
 
def seat_label(crowd: int, idx: int, total: int) -> int:
    """
    Deterministic seat score (0=No seat, 1=Limited, 2=Available).
    Near-terminus stops always have seats. Otherwise follows crowd level.
    NO RANDOM NOISE.
    """
    frac = idx / total
    if frac <= 0.20: return 2   # near terminus: seats guaranteed
    if crowd == 0:   return 2
    if crowd == 1:   return 1
    return 0                    # crowded: no seat
 
 
data = []
for route, stops in routes_data.items():
    for direction in ["UP", "DOWN"]:
        stops_list = stops if direction == "UP" else list(reversed(stops))
        total = len(stops_list)
        for day in days:
            for ts in time_slots:
                for idx, stop in enumerate(stops_list, start=1):
                    crowd = crowd_label(ts, stop, idx, total)
                    seat  = seat_label(crowd, idx, total)
                    data.append([route, direction, ts, day, stop, idx, crowd, seat])
 
df = pd.DataFrame(data, columns=[
    "route","direction","time_slot","day","stop","stop_index","crowd_level","seat_score"
])
df.to_csv("final_bus_data.csv", index=False)
print(f"✅ Generated {len(df)} rows  →  final_bus_data.csv")
print("\nCrowd distribution:")
print(df["crowd_level"].value_counts())
print("\nSeat distribution:")
print(df["seat_score"].value_counts())
 