# Team only

Answers and notes that the class must not see before the session. `make_class_copy.sh` leaves this folder out.

| Path | What it is |
|---|---|
| `SCRIPT_LECTURE.md` | What each speaker says on each lecture slide, with timing |
| `SCRIPT_TUTORIAL.md` | What Speaker 5 says in the tutorial |
| `demo_answer_key.md` | Odd rules in the demo code |
| `instructor_review.md` | Weak points and hard questions |
| `lab/FACILITATOR_GUIDE.md` | How to lead the tutorial. **Speaker 5 starts here** |
| `lab/reveal.py` | Post in the chat at minute 95 |
| `lab/sample/` | Sample answers |
| `lab/canvas_assignment.md` | Text for the instructor |

Never make this repository public: its history contains these files. Run `team-only/make_class_copy.sh FOLDER` and publish the new folder instead.

## Changing what we say

1. Edit `SCRIPT_LECTURE.md` or `SCRIPT_TUTORIAL.md`, not the notes in PowerPoint.
2. Close PowerPoint and run this from the repo root. It copies the words into the speaker notes and shows planned time against script time:

```bash
uv run --no-project --with python-pptx python team-only/sync_script.py
```

The PowerPoint notes contain our answers. Give the class the PDF until the session is over.
