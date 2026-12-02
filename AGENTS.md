# AGENTS.md

## What Mailroom is

- Mailroom is a command-line tool for one newsletter: Kettlebird Tea's Steep Club. It reads the subscribers, checks an issue, and sends it to a practice mail server.

## Tools

- Use uv for everything.

## Types

- Every function has type hints: each parameter and the return value.
- `uv run pyright` must report 0 errors before a step is done.

## Code layout

- The code is a package under `src/mailroom`, one module per job.
- Only the commands module prints.
- Pass Subscriber and Issue objects around, never raw rows or raw text.

## Email safety

- Never use a real person's email address. Use `@example.com`, and `@resend.dev` for practice sends.

## Dates

- Never read today's date inside the logic. Pass the run date in. Only the command line may read today's date.

## Workflow

- Commit and push after every step.

## When something breaks

- Show me the full error, exactly as printed, before changing anything.

## Behaviors first

- I give the expected answers.
- You write them as tests in test_mailroom.py, one test per behavior.
- You show me the tests failing with `uv run pytest`.
- Then you write the code that makes them pass.

## How I learn

- I am new to Python. I have completed up to 13.7 of https://agentfactory.panaversity.org/building-ai-workers/programming-fundamentals/ and I update this number as I learn.
- Write only with what I have learned. If something new would really help, stop and tell me its name in one line. I decide.
- When the code uses something new, show me that piece first and ask me to predict what it does. Stay quiet while I guess. Then run it, and explain a line only when I ask.
