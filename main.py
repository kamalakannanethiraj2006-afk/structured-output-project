
import json
from jsonschema import validate, ValidationError

schema = {
    "type": "object",
    "properties": {
        "name": {"type": "string"},
        "age": {"type": "integer"},
        "course": {"type": "string"}
    },
    "required": ["name", "age", "course"],
    "additionalProperties": False
}

responses = [
    '{"name": "Kamal", "age": "twenty", "course": "Python"}',
    '{"name": "Kamal", "age": 20, "course": "Python"}'
]

def get_valid_output():
    for attempt, response in enumerate(responses, 1):
        try:
            data = json.loads(response)
            validate(instance=data, schema=schema)
            print("Valid JSON received!")
            return data

        except (json.JSONDecodeError, ValidationError) as error:
            print(f"Attempt {attempt} failed: {error}")

    raise ValueError("All attempts failed")

if __name__ == "__main__":
    result = get_valid_output()
    print(json.dumps(result, indent=4))
