# Tutorial script (110 minutes)

Most of this time the teams are working. The text is what you say at the start of each part. See `lab/FACILITATOR_GUIDE.md` for what to do in between.

## Speaker 5

### Slide 1: Cover

*Before we start*

While people join: please unzip starter.zip and run the three setup commands in README.md. Type OK in the chat when you see 8 passed.

### Slide 2: Find it, pin it, repay it

*Minute 0 to 2*

Welcome to the tutorial. You do the same thing we did in the demo, but on your own code.

Three parts. First you find the code that costs you most. Then you write tests that lock what it does today. Then you let an agent clean it up in small steps.

At the end we test your tests. So take Part 2 seriously.

Questions: ask in the chat. We are watching it, and one of us will come to your table or your breakout room.

### Slide 3: Use your own project if you can

*Minute 2 to 5*

Best choice: your own team project. You need about 20 commits and one function that is hard to read. The work also helps your final report, because that needs a technical-debt assessment.

No such code yet? Use the starter. It is a small print shop app. We made its Git history for this class.

Two minutes: run the commands, look at the numbers, and decide. Type "own" or "starter" in the chat.

Do not run git init in the starter. You need the history that is already there.

### Slide 4: Part 1: the tool ranks, you decide

*Minute 5 to 30*

This is the real output for the starter. The score is commits times complexity.

Look at the second line. price_list.py is almost as complex as quote.py, but only one commit has ever touched it. Which one do you fix first?

The tool only counts. It does not know that you will rewrite a file next week, or that a file is generated. So you make the choice and explain it.

Work until minute 30. Fill in hotspot.md. The agent may explain code to you now, but it must not edit anything.

*[After 20 minutes: ask one team to read their choice aloud.]*

### Slide 5: Part 2: a test that cannot fail protects nothing

*Minute 30 to 55*

Ask your agent for characterisation tests. The prompt is in the tutorial file. The tests record what the code does today, even if it looks wrong. Found a bug? Write it down, do not fix it.

Then do the important part yourself. Change one line, for example greater-than to greater-or-equal. Run the tests. If a test fails, good. If everything is still green, nobody is guarding that rule, so add a test.

Do this for three different lines, and undo each change.

Commit the tests before Part 3. We will look at the commit order.

### Slide 6: Part 3: small steps, and you check each one

*Minute 55 to 95*

Forty minutes, four steps. Ten minutes to write the spec. Fifteen for the agent. Ten to check. Five to improve the spec.

The spec needs a number, for example "no function above complexity 6". And it needs limits: do not touch the tests, one technique per commit.

Then check it yourself. Run the tests, read the diff, and read the agent's whole answer. In our demo, the agent admitted the problem in its last lines.

If something is wrong, do not just patch the code. Add a rule to the spec, undo, and run again.

*[At minute 75: remind everyone that 20 minutes are left.]*

### Slide 7: Did your tests catch the wrong clean-ups?

*Minute 95 to 105*

*[Post reveal.py in the chat now.]*

Put this file in your starter folder and run it. It takes the old code, makes eight wrong clean-ups, one at a time, and runs your tests against each. The tests that came with the starter catch none of them.

Type your score in the chat.

If you used your own project, break three more lines by hand and report how many your tests caught.

Then two or three teams: tell us one rule that nobody had tested, or one mistake your agent made. What did you add to your spec?

### Slide 8: One zip or repo link per team

*Minute 105 to 110*

One submission per team, on Canvas. The deadline is on the Canvas page.

Two things people forget. Keep the .git folder in the zip, because we look at the order of your commits. And leave out .venv, because it is large.

If your agent made no mistake, that is fine. Write exactly what you checked.

Thank you. We stay in the call for questions.

*[This slide belongs to the 15-minute wrap-up. Show it for the last 5 minutes.]*
