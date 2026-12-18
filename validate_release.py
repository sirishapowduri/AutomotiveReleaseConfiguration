
import json
import re

# Read the JSON configuration
with open("release_config.json", "r") as file:
    release_data = json.load(file)#reads json from file

# Get release information
release_name = release_data["release_name"]
required_components = release_data["required_components"]
components = release_data["components"]

# Store validation errors
errors = []

# Get the names of components included in the release
included_components = [
    component["name"] for component in components
]

# Check whether all required components are included
for required in required_components:
    if required not in included_components:
        errors.append(f"Missing component: {required}")

# Check whether each component has a valid version
for component in components:
    name = component.get("name", "Unknown")
    version = component.get("version")

    if not version:
        errors.append(f"Missing version for component: {name}")

    elif not re.fullmatch(r"\d+\.\d+\.\d+", str(version)):
        errors.append(f"Invalid version for component: {name}")

# Generate release summary
print("\nAUTOMOTIVE SOFTWARE RELEASE SUMMARY")
print("-----------------------------------")
print(f"Release Name: {release_name}")
print(f"Total Components: {len(components)}")

if errors:
    print("\nRelease Status: FAILED")

    for error in errors:
        print(f"ERROR: {error}")

    raise SystemExit(1)

else:
    print("\nRelease Status: PASSED")
    print("All required components are included.")
    print("All component versions are valid.")
