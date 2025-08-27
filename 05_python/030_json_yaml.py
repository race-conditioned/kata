# py: write and read data in both json and yaml formats

import json
import yaml


def write_json(filename: str, data: dict):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    print(f"Wrote JSON to {filename}")


def read_json(filename: str) -> dict:
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)


def write_yaml(filename: str, data: dict):
    with open(filename, "w", encoding="utf-8") as f:
        yaml.dump(data, f, default_flow_style=False)
    print(f"Wrote YAML to {filename}")


def read_yaml(filename: str) -> dict:
    with open(filename, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def main():
    data = {
        "name": "Alice",
        "age": 30,
        "languages": ["Python", "Go", "TypeScript"],
        "active": True,
    }

    json_file = "example_030.json"
    yaml_file = "example_030.yaml"

    # JSON
    write_json(json_file, data)
    loaded_json = read_json(json_file)
    print("Loaded JSON:", loaded_json)

    # YAML
    write_yaml(yaml_file, data)
    loaded_yaml = read_yaml(yaml_file)
    print("Loaded YAML:", loaded_yaml)


if __name__ == "__main__":
    main()

