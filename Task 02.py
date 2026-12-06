# TASK 02 – STRUCTURED OUTPUT PROJECT

**Project Title:** AI Student Information Extractor Using Structured JSON Output

**Subject:** Prompt Engineering  
**Task Number:** 02  
**Submission Date:** 21 December

## 1. Introduction

Structured output is a method of making an AI model return information in a fixed format, such as JSON.

JSON stands for JavaScript Object Notation. It is commonly used to exchange information between applications.

In this project, I created a Python program that extracts student information and stores it in a structured JSON format.

The program checks whether the AI-generated output follows the required format. If the output is incorrect, the program attempts to repair it by requesting a corrected response.

## 2. Objective

The main objectives are:

- Define a JSON schema for student information.
- Make the AI return data in the required format.
- Validate the generated JSON.
- Reject incorrect or incomplete output.
- Retry or repair the output when validation fails.
- Return only valid and correctly typed data.

## 3. Selected Task

**Task:** Extract student information and return it as structured JSON.

**Example input:**

"Rahul is a 19-year-old CSE student in his first year. He knows Python and HTML."

**Expected JSON output:**

```json
{
  "name": "Rahul",
  "age": 19,
  "department": "CSE",
  "year": 1,
  "skills": ["Python", "HTML"]
}
```

## 4. JSON Schema

A schema defines the structure and rules that the JSON output must follow.

The following schema is used in this project:

```json
{
  "type": "object",
  "properties": {
    "name": {
      "type": "string"
    },
    "age": {
      "type": "integer"
    },
    "department": {
      "type": "string"
    },
    "year": {
      "type": "integer"
    },
    "skills": {
      "type": "array",
      "items": {
        "type": "string"
      }
    }
  },
  "required": [
    "name",
    "age",
    "department",
    "year",
    "skills"
  ],
  "additionalProperties": false
}
```

**Explanation:**

- `name`: Must contain text.
- `age`: Must contain an integer.
- `department`: Must contain the department name.
- `year`: Must contain an integer.
- `skills`: Must contain a list of text values.
- `required`: Ensures all five fields are present.
- `additionalProperties`: Prevents unwanted extra fields.

## 5. Python Implementation

The following Python program demonstrates JSON generation, validation and automatic retry.

```python
import json

# JSON schema definition
schema = {
    "name": str,
    "age": int,
    "department": str,
    "year": int,
    "skills": list
}

# Validate the generated JSON
def validate(data):

    if not isinstance(data, dict):
        return False

    if set(data.keys()) != set(schema.keys()):
        return False

    for key, expected_type in schema.items():
        if type(data[key]) != expected_type:
            return False

    if not data["name"].strip():
        return False

    if data["age"] < 0 or data["year"] < 1:
        return False

    if not all(isinstance(skill, str)
               for skill in data["skills"]):
        return False

    return True


# Demonstration of model responses
responses = [
    '{"name": "Rahul", "age": "19", "department": "CSE", "year": 1, "skills": ["Python"]}',
    '{"name": "Rahul", "age": 19, "department": "CSE", "year": 1, "skills": ["Python", "HTML"]}'
]

# Simulated model call
def call_model(prompt):
    return responses.pop(0)


# Generate and validate JSON
def generate_data(prompt):

    for attempt in range(2):

        output = call_model(prompt)

        try:
            data = json.loads(output)

            if validate(data):
                return data

            print("Invalid data. Retrying...")

        except json.JSONDecodeError:
            print("Invalid JSON. Retrying...")

        prompt = (
            "Your previous response was invalid. "
            "Correct it and return valid JSON with "
            "name, age, department, year and skills. "
            "Use the required data types."
        )

    raise ValueError("Could not generate valid JSON")


# Main program
prompt = (
    "Extract student information from: "
    "Rahul is a 19-year-old CSE student in "
    "his first year. He knows Python and HTML."
)

result = generate_data(prompt)

print("Final Valid JSON:")
print(json.dumps(result, indent=4))
```

**Note:** The model call is simulated using sample responses so the program can run without an API key. In a real application, this function would be connected to an AI model.

## 6. Validation Process

The program follows these validation rules:

1. Checks whether the response is valid JSON.
2. Checks whether all required fields are present.
3. Checks whether each field has the correct data type.
4. Rejects negative age and invalid year values.
5. Checks whether all skills are strings.
6. Rejects additional unwanted fields.

If any condition fails, the output is rejected.

## 7. Retry and Repair Mechanism

The program attempts to generate valid JSON up to two times.

**First attempt:**

The AI returns the age as `"19"` instead of `19`.

The program rejects this response because the age must be an integer.

**Second attempt:**

The program requests a corrected response.

The AI returns the age as `19`, along with the other required fields.

The program validates the response and accepts it.

If both attempts fail, the program raises an error instead of returning invalid data.

## 8. Sample Output

```text
Invalid data. Retrying...

Final Valid JSON:
{
    "name": "Rahul",
    "age": 19,
    "department": "CSE",
    "year": 1,
    "skills": [
        "Python",
        "HTML"
    ]
}
```

## 9. Advantages of Structured Output

- Provides information in an organized format.
- Makes it easier for Python programs to process data.
- Reduces errors caused by incorrect data types.
- Helps applications communicate with AI models.
- Improves reliability through validation and retry mechanisms.

## 10. Conclusion

Through this project, I learned how to use structured JSON output with Python.

I understood how to define a schema, validate AI-generated data and reject incorrect responses.

I also learned how retry and repair mechanisms can improve the reliability of AI applications.

This project helped me understand the importance of structured data in real-world software development and AI-based applications.

**Project Status:** Completed  
**Final Outcome:** A Python program that accepts only valid, correctly typed student information and rejects invalid output.
dddddddddddddddddddddddddddd
