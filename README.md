# Student Result Manager

A simple command-line Python app to manage student records (name, roll number, subject marks) and check pass/fail status.

## Features

- Add students with comma-separated marks (supports integers and decimals).
- View stored students.
- Check a student's result (pass/fail based on average marks).

## Requirements

- Python 3.7+

## Usage

1. Run the script:

```bash
python student_result_manager.py
```

2. Choose option `1` to add a student.
   - Enter the student name.
   - Enter the roll number (used as the unique key).
   - Enter marks as comma-separated values, e.g. `78, 85.5, 92` or a single value like `94.0`.

3. Choose option `2` to view stored students.

4. Choose option `3` and enter the roll number to check the student's result. The app uses the average of the entered marks and considers `>= 40` as a pass.

5. Choose option `4` to exit.

## Notes and suggestions

- The program stores data in-memory for the current run; add persistence (JSON or a small database) if you need to keep records between runs.
- If you prefer "all subjects >= 40" as the pass rule instead of average, update the check in `student_result_manager.py` accordingly.

## File

- `student_result_manager.py` — main script to run the app.

## License

This project is unlicensed. Add a license file if you want to specify reuse terms.
