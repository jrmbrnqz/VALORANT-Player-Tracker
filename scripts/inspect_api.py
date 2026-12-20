import vlrdevapi
from importlib.metadata import version

# Check installed package version
print("VLRDevAPI Version", version("vlrdevapi"))

# Inspect available player functions
print("\nAvailable Player Functions:")
print([
    name for name in dir(vlrdevapi.player) 
    if not name.startswith("_")
    ])

# Inspect available series functions
print("\nAvailable Series Functions:")
print([
    name for name in dir(vlrdevapi.series) 
    if not name.startswith("_")
    ])
