# GradeCompass

Plan the average mark needed on remaining coursework to reach a target grade.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Use percentage weights and marks. Each completed row contains weight then mark. The weights must total less than 100.

## Example input

```json
{
  "completed": [
    [
      20,
      80
    ],
    [
      30,
      90
    ]
  ],
  "target": 85
}
```

## Example result

```json
{
  "earned": 43.0,
  "remaining": 50,
  "required": 84.0,
  "attainable": true,
  "maximum": 93.0
}
```

## Reference check

The built-in test evaluates `output["required"] == 84` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
