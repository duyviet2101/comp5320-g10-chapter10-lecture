# Lecture script (75 minutes)

The same text is in the speaker notes of the slides. Say it in your own words. Lines in *[brackets]* are actions, not speech.

The live demo is on slides 21-24. Speaker 4 also needs `demo/DEMO_SCRIPT.md` for the commands. The text on slides 22 to 24 explains what the class has just seen.

## Speaker 1

### Slide 1: Cover

*Before we start*

Good afternoon, we are Group 10. While people join: Speaker 5 watches the chat, so please type questions there at any time.

### Slide 2: Would you approve this deployment?

*Minute 0 to 2*

Hands up in a moment. It is the end of July 2012. A trading firm is about to release new order-routing code. Here is what you know.

Eight servers run the router. The new code reuses an old on/off flag. A technician copies the files by hand, and nobody double-checks.

Who would approve it? Who would stop it? Type "ship" or "stop" in the chat, and one word for why.

*[Wait 30 seconds. Read out two or three answers.]*

Keep your answer in mind. In the next slide we see what happened.

### Slide 3: Unused code cost Knight Capital $460 million

*Minute 2 to 4*

This is Knight Capital, 1 August 2012.

In 2003 they stopped using a feature called Power Peg, but the code stayed on the servers. In 2005 they moved part of it and did not test it again.

In July 2012 they released new code that reused the old Power Peg flag. One of the eight servers did not get the new code. So on that server, the flag woke up the old code.

It kept sending orders for about 45 minutes. The SEC says the loss was more than 460 million dollars.

Note for questions: the textbook says 440 million, but the SEC order it cites says 460. We use the SEC number.

### Slide 4: A blameless postmortem asks what let it happen

*Minute 4 to 7*

It is tempting to blame the technician. A blameless postmortem does not do that. It assumes people did their best with what they knew, and it asks what in the system let the mistake through.

Look at the right side. Every line is something a team can fix.

Unused code was still callable. It was moved but not retested. Nobody had to check the release. And 97 warning e-mails arrived before the market opened, but they were not set up as alerts, so nobody acted.

The last line surprises people. While trying to fix it, the team removed the new code from the seven good servers. That made it worse. So a rollback is not always safe.

Ask the class: which one of these would have been cheapest to fix in 2003?

### Slide 5: Today: pin the behaviour, then pay the debt

*Minute 7 to 8*

Here is the plan. Four short parts, then a live demo, then research and discussion.

Remember one sentence from today: agents make code cheap to write, not cheap to own. So pin the behaviour first, then pay down the debt that costs you the most.

### Slide 6: Untouched software still gets worse

*Minute 8 to 10*

Software does not rust, so why does it get worse? Because everything it depends on keeps moving.

Lehman wrote this down in 1980. Law one: a system in real use must keep changing, or it becomes less useful. Law two: as it changes, it gets more complex, unless someone works to reduce that.

Our example: nobody touches the campus shuttle app for a year. Then the university changes its login provider, and the app is broken. Nobody edited a line.

It is also where the money goes. Lehman reports that about 70 percent of US software spending in 1977 was maintenance. That number is old, so treat it as history, not as today's figure.

### Slide 7: Four kinds of maintenance, one gets skipped

*Minute 10 to 12.5*

We sort maintenance by what triggers it.

Corrective: something broke. Adaptive: the world changed. Perfective: it works, but it should be better. Preventive: it works today, and we want fewer problems tomorrow.

Quick check in the chat. We upgrade Python because the old version loses support. Which type? [Adaptive.] We split a 600-line file so it is easier to read? [Perfective.]

Why does preventive work lose out? A bug has a victim and a ticket. A bug that never happened has neither. So prevention gets cut first, and later you pay for it as corrective work.

Note: these four names are how the textbook presents the ISO standard. The current edition is from 2022, so check that one before you cite it.

### Slide 8: Agents speed up writing, not understanding

*Minute 12.5 to 14*

Where does a developer's time go? One field study followed 78 professionals for more than three thousand hours. On average, 58 percent of the time went to understanding software, not typing it.

Agents make the typing part very fast. They do not remove the need to understand what was typed. The study is from 2018, before coding agents, so the exact split may be different now.

Every line an agent writes is a line somebody must read, test and own.

## Speaker 2

### Slide 9: We learn faster than our code does. That gap is debt

*Minute 14 to 16*

Ward Cunningham used the word debt in 1992 to explain refactoring to business people.

His idea is precise. You ship code with what you understand today. That is fine. Then you learn more. Now the code says one thing and you know another. That gap is the debt.

The interest is the extra effort on every change while the gap is there. The repayment is changing the code to match what you know now.

So "I don't like this code" is not debt. Ask: what do we know now that the code does not say, and what does that cost us?

### Slide 10: Where does AI-written code land? You decide

*Minute 16 to 18.5*

Fowler splits debt with two questions. Did we choose it? And was it sensible?

Top left: we know this is a shortcut, and we have a ticket to fix it. Normal. Top right: we only learned the better design by building the first one. Also normal.

Bottom left: we know better, but we skip it anyway. Bottom right: we do not even know we broke a rule.

The textbook says AI code usually starts bottom right, since nobody told the agent your project's rules. But it gives no data for that. So, do you agree?

[Take two answers.] One counter-example: if your rules are in the repository and the agent still breaks them, and you merge anyway, that is your choice. Then it moves to the left.

### Slide 11: One debt can stop you from repaying another

*Minute 18.5 to 20.5*

Debt is not only messy code. The book lists ten types. Here are the eight from our learning objectives, in three groups.

The useful part is how they block each other. You want to refactor messy code, but you have no tests, so you cannot do it safely. The test debt comes first.

You want to upgrade an old library, but releases are manual and risky. So the release process comes first.

When a team says "we tried to clean up and it failed", check whether another debt was blocking them.

### Slide 12: AI debt is hard to see because it looks finished

*Minute 20.5 to 23*

Human shortcuts often leave a mark: a TODO, a strange name, half a function. AI debt often looks finished.

Look at the code. The old version says: if seats is None, use one. The new version is shorter and reads better. What changed?

*[Wait 20 seconds.]*

If seats is zero, the old code kept zero. The new code turns zero into one. No error, no warning.

Other signs to look for: calls to things nobody ever wrote, copies of the same logic, a new library for one small task, and tests that only test their own mocks.

### Slide 13: Each kind of debt needs its own detector

*Minute 23 to 25*

There is no single debt score. Match the tool to what you are looking for.

Read this table from left to right: my question, the tool, and what the tool cannot tell me.

The last column matters most. Complexity tells you code is hard to follow. It does not tell you it is wrong, or that anyone cares.

A note on limits. McCabe proposed 10 as the limit for complexity, and up to 15 has been used with care. Radon, the tool we use, calls 11 to 20 a C and 21 to 30 a D.

Our demo function scores 22, so it is a D.

### Slide 14: People admit debt, then repay it unevenly

*Minute 25 to 26.5*

The cheapest detector is a text search. Developers write TODO and FIXME when they know they left debt.

Does it get repaid? This study followed three projects across several releases. In Eclipse, about 63 percent was still there. In ArgoUML, about 35. In Apache, about 25.

So the answer depends on the project. The textbook says most TODOs are never repaid. In this paper, that is true for one project out of three.

Useful habit: count these comments per thousand lines, and watch whether the number goes up.

### Slide 15: Untouched complex code charges no interest

*Minute 26.5 to 28.5*

This is the most useful picture in the chapter. Left to right: how often a file changes. Bottom to top: how complex it is. The numbers are invented to explain the idea.

Look at the top left. The fare import script is ugly, but nobody has touched it in two years. It costs almost nothing today. Leave it.

Now the top right. Refunds is complex and it changes every week. Every change is slow and risky. That is your hotspot. Start there.

Tornhill reports that hotspots are only 2 to 4 percent of the code but attract 20 to 70 percent of the work. He sells a tool for this, so treat it as his experience, not as a law.

There are exceptions. If quiet code has a security problem, fix it anyway.

### Slide 16: Coverage shows what ran, not what was checked

*Minute 28.5 to 29.5*

This test runs every line of the function, so coverage is 100 percent. But it checks nothing.

Mutation testing asks a better question. It changes your code on purpose, for example greater-than becomes greater-or-equal, and checks that some test fails. If all tests still pass, your tests missed it.

It is slow, so run it on hotspots only. If you try mutmut, note that the command in the textbook no longer works in version 3.10. You now set the source path in the config file.

### Slide 17: Tell the product manager what debt delays

*Minute 29.5 to 31*

A product manager cannot act on "complexity 22". They can act on "each new route takes a week, and most of that is retesting refunds".

So translate. Do not ask for a debt sprint. Show the delay, the defects and the recovery time, and ask for one hotspot.

DORA gives you shared words for this. The textbook lists four measures. The DORA site now lists five: it added how often you must release again just to fix production.

Tools can also turn debt into hours. Use that to see a trend, not as a precise bill.

## Speaker 3

### Slide 18: Let the shape of the debt pick the strategy

*Minute 31 to 34*

Do not start with a favourite technique. Ask these four questions in order.

One: does anyone touch this code? If not, leave it, unless there is a security or legal reason.

Two: is the problem spread thinly everywhere? Then clean a little each time you are there. That is the Boy Scout rule.

Three: do people outside your team depend on it? Then you need old and new side by side for a while.

Four: is the structure itself wrong? Then replace it piece by piece behind a front door.

If none of these fit, it is one bad spot: put it in the plan and refactor it properly. Many teams keep a fixed share of time for this.

Try it: our public timetable has a badly named field, and three other apps read it. Which question stops you? [Question three.]

### Slide 19: Three ways to change it while it is running

*Minute 34 to 36*

These three names sound alike, so here is one line for each.

Strangler fig: put a front door in front of the old system. Move one feature at a time behind it. When nothing is left in the old part, switch it off.

Branch by abstraction: the same idea inside one codebase. Put an interface in the middle, build the new part behind it, then switch.

Parallel change: for something other people call. First add the new form. Then move the callers. Then remove the old form.

What they share: you can stop halfway and everything still works.

### Slide 20: A rewrite throws away rules nobody wrote down

*Minute 36 to 38*

"Let's just rewrite it." We have all said it.

In 2000 Joel Spolsky called it the worst strategic mistake a software company can make. His example was Netscape. His point: old code looks ugly partly because it is full of fixes, and each fix was a real problem once. A rewrite drops them, and gives competitors two or three years.

That is an opinion piece about one company, so do not treat it as proof. There are cases for a rewrite: the system is small, you know all its rules, or the platform is gone.

Our question for you: agents can now rewrite a module in minutes. Does that change the argument?

[One answer.] Our view: writing got cheap. Finding the hidden rules did not. The demo shows this.

## Speaker 4

### Slide 21: Demo: ask an agent to clean up refunds.py

*Minute 38 to 39*

Now we do it live. This is a small refund calculator for the shuttle app. We wrote it for this class, and we put a few odd rules in on purpose, like real old code has.

It scores 22 for complexity. It has changed more than any other file in the repo; we built that history for the demo, so do not read it as real data. It has five tests, and all pass.

We will go round the loop twice. First with a vague request and no safety net. Then with a clear request and tests that pin the behaviour.

Before we start: do you think five green tests are enough? Yes or no in the chat.

*[Switch to the terminal and follow demo/DEMO_SCRIPT.md.]*

### Slide 22: All five tests pass, and the report loses money

*Minute 39 to 48*

*[This slide is the backup for demo stages 1 to 3. Show it after the live run, or instead of it if the live run fails.]*

This is a recorded run from 22 December 2026 with Claude Haiku 5.5. The request was: clean up this file, make it simple and modern, fix bad practices.

The new code looks better. Five tests pass. The agent also said it compared 72,768 cases and found no difference. It sounds very safe.

But read to the end. The last lines say that voucher=None now raises an error, and that no caller in the repo does this.

Now run our characterisation tests: two fail. A booking with voucher set to None used to work. Now it crashes inside, and the nightly report skips that booking without telling anyone.

Same two bookings: before, 2 dollars 50. After, 1 dollar 25.

So the agent told us, but in the last lines, under a first line that says nothing changed. How many of us read that far? In three other runs, the voucher change was not mentioned at all. And to be fair, the first version of our own comparison script missed it too. The pinned tests caught it.

### Slide 23: We fixed the request, not just the code

*Minute 48 to 52*

*[Demo stage 4.]*

We could tell the agent "handle None". That fixes one bug. The next clean-up brings another one. So we fix the request.

On the left, the first request. "Fix bad practices" gives the agent permission to change behaviour. It did what we asked.

On the right: a number to reach, what must stay the same, one small step per commit, and stop if a test fails.

And one line we like: two rules that look alike may differ on purpose. If you find a difference, keep it and tell me.

*[Run the second request while explaining. Watch the commits appear.]*

### Slide 24: With pinned behaviour, complexity fell from 22 to 5

*Minute 52 to 56*

*[Demo stages 5 and 6.]*

Second round: all 81 tests pass, five old and 76 new. Complexity went from 22 to 5 at most. The comparison found no difference.

One run proves little, so we repeated it. First request, five runs for each of three models. Every run passed the old tests. With the smaller model, four of five changed behaviour. With the two larger models, zero of five.

Second request, 6 runs, zero changed behaviour.

Be careful with this. It is one small file and few runs. We changed two things at once, the request and the tests, so we cannot say which one helped more. And in an earlier round, agents could see our comparison script, and some of them used it. A visible safety net helps too.

One debt is still there: the except that hides every error. We kept it, because removing it changes behaviour. That is a decision for people, not for a clean-up.

## Speaker 3

### Slide 25: Debug like a scientist, not like a gambler

*Minute 56 to 58*

When something breaks, do not change code until you can make it fail on demand.

Four steps. Reproduce it. Narrow it down. Test one idea at a time. Then write down what you learned.

Our example: bookings disappear, but only around midnight. We fix the clock in a test, and now it fails every time.

To narrow it down, git bisect searches your history. Give it one good commit and one bad one. It halves the range each time. A thousand commits need about ten checks.

If it happens only in production, you need logs and traces that were there before the bug. And after an incident, write the postmortem we saw at the start: no blame, clear actions.

### Slide 26: Code without tests is legacy, even if it is new

*Minute 58 to 60*

Michael Feathers has a useful definition: legacy code is code without tests. So code an agent wrote this morning, with no tests, is already legacy.

How do you test old code that was not built for it? Look for a seam: a point where a test can replace one part and leave the rest alone.

Left: the function reads the real clock, so a test cannot choose the time. Right: the clock comes in as a parameter. Real code still uses the real clock. A test can say "it is midnight".

That small change is often the first step before you can write characterisation tests.

### Slide 27: Tests keep what it does. Only you can keep why

*Minute 60 to 62*

Tests protect what the code does. Nothing protects the reason, unless you write it down.

Look at the two comments. The first repeats the code. The second stops someone from breaking payments next year.

Three short documents help. A decision record: what we chose, and why. A why-comment next to odd code. And a runbook: what to do when it breaks at 3 a.m.

Agents need these too. If the reason is not in the repository, the agent cannot know it.

At the bottom is the book's maturity ladder. It is a description, not a test. Where is your project team today?

## Speaker 5

### Slide 28: One in five wrong refactorings passed the old tests

*Minute 62 to 65*

Is our demo a special case? This paper from February 2026 asked the same question at scale.

Six models refactored Python problems. The authors did not trust the tests. They ran old and new code on one or two thousand generated inputs and compared the results.

Between 19 and 35 percent of the refactorings changed behaviour, depending on the model. And of those wrong ones, about one in five still passed the existing tests: 202 out of 933.

Now the limits. These are small benchmark problems, only Python, and the models could not run code and fix themselves like an agent can. The newest models are not there. In our demo, the two larger models made no mistakes, so the numbers may be lower today. It is also a preprint.

What it adds to the chapter: passing the tests you have is not the same as behaving the same.

### Slide 29: AI also repays debt, but mostly the easy kind

*Minute 65 to 68*

The second paper gives another view. It looked at 302 thousand commits made by AI tools in more than six thousand GitHub projects.

Look at code smells: small quality problems. AI commits fixed slightly more than they added. So AI does not only add debt.

But for bugs and security problems it was the other way round: they added more than they fixed. And of all the problems AI added, 22.7 percent are still in the latest version.

One big limit: the paper does not compare with human commits. So it does not say AI is worse than us.

Put the two papers together. Smells are about how code looks. Equivalence is about what it does. An agent can improve the first and break the second. That is exactly what we saw in the demo.

## Everyone

### Slide 30: Your turn: what would you do on Monday?

*Minute 68 to 73*

Five minutes, two cases. Left half of the room takes A, right half takes B. On Teams, answer in the chat with A or B first. Two minutes to talk, then we share.

Case A, what we listen for: do not approve yet. What do the existing tests check? Write tests on the old version, run them on the new one, compare on real data. Then change the process: tests on the old code first, small commits. Follow-up: the new number looks more correct than the old one. Do you merge?

Case B, what we listen for: ignoring it and rewriting it are both out. Look at which functions change, how many bugs come from here, and why twelve people edit it. Pin the busy functions, then small steps. Follow-up: what number would make you leave it alone?

Model answers are in presentation/review_questions.md.

### Slide 31: Three things to remember

*Minute 73 to 75*

Three things.

One: pay the debt that costs you now. Look for code that is complex and keeps changing. Leave the quiet mess alone.

Two: pin the behaviour before anyone cleans up, person or agent. Green tests only cover what somebody thought of.

Three: when the agent gets it wrong, fix the request and the process, not only the code.

And one question to take home: which file in your team project changes most, and what would catch a wrong clean-up of it?

Thank you. The slides and the demo repo will be on Canvas.
