# Lecture script (75 minutes)

What each speaker says on each slide. Learn the idea, then say it in your own words.

- *[Lines in brackets]* are actions or notes, not speech.
- The live demo is on slides 21 to 24. The commands are in `demo/DEMO_SCRIPT.md`.
- The same text is in the speaker notes. After you edit this file, run `sync_script.py` to update the slides and check the timing.
- The times assume 120 words per minute. Nobody has rehearsed with a clock yet.

## Speaker 1

### Slide 1: Cover

*Before we start*

Good afternoon, everyone. We are Group 10, and today is Chapter 10: software maintenance and technical debt.

While people join: Speaker 5 watches the chat, so please type questions there at any time. You do not need to wait for the end.

### Slide 2: Would you approve this deployment?

*Minute 0 to 2*

Let's start with a decision. It is the end of July 2012. You work at a trading firm, and new order-routing code is ready to go live. You have to say yes or no.

Here is what you know. Eight servers run the router. A technician copies the new files to each server by hand. The new feature is switched on by a flag, and that flag is not new. An older feature used it years ago. And nobody is asked to check the servers afterwards, because there is no written procedure that says so.

Would you ship it, or stop it? Type "ship" or "stop" in the chat, and one word for why.

*[Wait 30 seconds. Then take 15 seconds to read out two or three answers.]*

Thank you. Keep your answer in mind, because this was a real release.

### Slide 3: Unused code cost Knight Capital $460 million

*Minute 2 to 4*

This is Knight Capital, and the date is 1 August 2012. Let's read the timeline from the left.

In 2003 they stopped using a feature called Power Peg. They stopped using it, but they did not delete it. The code stayed on the servers, and it could still be called.

In 2005 they moved one part of that code to another place. Nobody tested the old feature again after the move. Why would they? Nobody used it.

Then July 2012. The new code reuses the old flag. The technician copies the files, and one of the eight servers is missed. Nobody notices.

On 1 August the flag is used. Seven servers run the new feature. The eighth server still has the old code, so there the same flag wakes up Power Peg, after nine years.

It sends order after order, and it does not know when to stop. In about 45 minutes the firm makes more than four million trades it never wanted. The loss is more than 460 million dollars.

If you read the textbook, you will see 440 million. The book cites the order from the SEC, the US market regulator, and that order says 460. So we use 460.

Now, whose fault was it?

### Slide 4: A blameless postmortem asks what let it happen

*Minute 4 to 7*

The easy answer is the technician. One person forgot one server. If we stop there, what do we learn? "Be more careful." That does not help anybody on the next release.

A blameless postmortem asks something else. It assumes that people did their best with what they knew at the time. Then it asks: what in our system let this small mistake become a big one?

Look at the right side. On the left of each line is what let it happen, and on the right is something a team can change.

Retired code could still run. So delete code when the feature ends. The code moved in 2005 and was not tested again. So test anything that can still be called. Nobody checked the release. So let a script compare all the servers.

Next line. That morning, before the market opened, the system sent 97 automatic e-mails that pointed to the problem. But they were not set up as alerts, so nobody acted. A warning that nobody has to answer is not a warning.

And the last line surprises people. While they tried to fix it, the team removed the new code from the seven good servers. Now all eight ran the old code, and it got worse. So practise how to stop safely, before you need it.

Question for you: which of these five would have been the cheapest to fix, back in 2003?

*[Wait 20 seconds. Take one answer.]*

*[If nobody answers, continue here.]*

We would say the first one. Deleting unused code in 2003 is a small job. Nine years later, it helped to lose 460 million dollars.

That is what debt means today: a small shortcut that nobody paid back.

### Slide 5: Today: pin the behaviour, then pay the debt

*Minute 7 to 8*

Here is the plan. First, why software needs maintenance at all. Then what technical debt is, and what it is not. Then how to find it, and how to repay it.

After that comes a live demo. We ask an AI agent to clean up some old code, and we check what it really did. We finish with two research papers and a discussion, where you decide.

If you remember one sentence from today, take the one at the bottom. Agents make code cheap to write, but not cheap to own. So first pin down what the code does today. Then repay the debt that costs you the most.

### Slide 6: Untouched software still gets worse

*Minute 8 to 10*

Software does not rust. If nobody touches the code, the code stays the same. So why does it stop working?

Because everything around it moves. The phone gets a new system. The library gets a new version. The law changes. Your users want something they did not want last year.

Meir Lehman described this in 1980, and we need two of his laws. The first is continuing change: a system that people really use has to keep adapting, or it slowly becomes less useful to them. The second is increasing complexity: every change adds a bit of tangle, and the tangle stays, unless somebody spends effort to remove it.

Put the two together and you have the problem of this whole chapter. You must change it, and every change makes the next one harder.

Here is our example. Think of an app for booking the campus shuttle. We will use it all day. Nobody edits it for a year. Then the university changes its login provider, and on Monday morning no student can log in. Nobody changed a line, and the app is broken.

Now the chart. Lehman reports that in 1977 about 70 percent of software spending in the US went to maintenance. That number is almost fifty years old, so please read it as history, not as today's figure. But the point is still useful: finishing version one is the start of the cost, not the end.

### Slide 7: Four kinds of maintenance, one gets skipped

*Minute 10 to 12.5*

Not all maintenance is the same. We sort it by one question: what started the work?

Corrective: something is broken. Two people book the same seat, and we fix it. Adaptive: our code was fine, but the world around it changed. The map service has a new version. Perfective: it works, and we want it to be better. We simplify the seat picker. Preventive: it works today, and we want fewer problems tomorrow. We add tests to the timetable code before exam week, when everybody travels.

Let's try two. Answer in the chat. Number one: we move to a newer Python because the old version will lose support. Which type is that?

*[Wait 15 seconds.]*

Adaptive. The outside world set the deadline. Number two: we split a 600-line file so that it is easier to read.

*[Wait 15 seconds.]*

Perfective. If you said preventive, you have a point, because easier code can also mean fewer bugs later. The borders are not sharp. What matters is the reason you write on the ticket.

Now look at the preventive line. Why is this work the first to be cut? A bug has a victim and a ticket. A bug that never happened has neither. Nobody thanks you for it. So teams skip prevention, and later they pay for the same thing as corrective work, usually at a worse moment.

*[Only if someone asks: the four names are how the textbook presents the ISO standard. There is a newer edition from 2022. We could not open the full text, so check it before you cite it.]*

### Slide 8: Agents speed up writing, not understanding

*Minute 12.5 to 14*

So where do coding agents help? To answer that, we need to know where the time goes.

One field study followed 78 professional developers for more than three thousand hours. On average, 58 percent of their time went to understanding software. Reading code, following calls, searching for the right place. Not typing.

Now look at the right side. Agents made the top box very fast: typing, scaffolding, boilerplate. The bottom box still needs a person. Somebody has to know what the code must do, review it, and live with it for years.

To be fair, this study is from 2018, before coding agents. Agents can also explain code to us, so the split may be different today.

But one thing did not change. Every line an agent writes is a line that somebody must read, test and own. If we write ten times more code, who reads it?

That unread code is one way to get into debt. Speaker 2 will explain what debt really is.

## Speaker 2

### Slide 9: We learn faster than our code does. That gap is debt

*Minute 14 to 16*

Thank you. We use the word "technical debt" all the time, often just for code we do not like. The original meaning is more exact.

Ward Cunningham used it in 1992, when he had to explain to business people why his team wanted to change code that already worked.

Look at the picture. The top line is what we know. It goes up, because we learn from users every week. The bottom line is what the code says. It moves only when we change it. The gap between the lines is the debt.

An example. When we start the shuttle app, we believe one booking means one person. So the code has one name per booking. After a month we learn that people book for their friends too. Now we know something that the code does not say.

The interest is the extra work on every change while that gap is open. The repayment is to change the code so that it matches what we know now.

Notice that the first version was not a mistake. We shipped with what we understood that day. The problem starts when we learn more and never go back.

So "I don't like this code" is not debt. Ask two questions instead. What do we know now that the code does not say? And what does that cost us each week? If you cannot answer the second one, maybe it is just a matter of taste.

### Slide 10: Where does AI-written code land? You decide

*Minute 16 to 18.5*

Is debt always bad? Martin Fowler splits it with two questions. Did we choose it? And was it sensible?

Top left: we chose it, and it was sensible. For the pilot we write two routes directly into the code, and we have a ticket that says when to remove them. Top right: we did not notice, but it was sensible. Only after a term of real use do we see that a booking needs its own module.

Bottom left: we know better and skip it anyway. "No time for tests", and no plan to come back. Bottom right: a screen talks straight to the database, and nobody knows that this is a problem.

Now, where does AI-written code land? The textbook says usually bottom right, because nobody told the agent your project's rules. But the book gives no data for this. So do you agree? Type the corner in the chat, and say what could move it.

*[Wait 30 seconds. Then take 15 seconds for two answers.]*

Here is one case. Your rules are written down in the repository. The agent breaks one anyway. You see it in review, and you merge because it is Friday. Now it is your choice, so it moves to the left.

The agent does not own the debt. The person who merges it does.

### Slide 11: One debt can stop you from repaying another

*Minute 18.5 to 20.5*

When people say debt, they think of messy code. But debt can sit in many places. The book lists ten types. Here are the eight from our learning objectives, and we put them in three groups.

In the code: copied logic, one class that does everything, services that call each other in a circle. Around the code: missing tests, lost reasons, old packages. In operation: servers that somebody set up by hand, and security holes that we know about and have not closed.

You do not need to remember the list. The useful part is at the bottom. One kind of debt can stop you from repaying another.

First line. You want to refactor a messy function. But there are no tests, so you cannot tell whether you broke something. The messy code is what you see, but the missing tests are what stops you. So you start with the tests.

Second line. You want to upgrade an old library. The upgrade itself takes an hour. But every release is done by hand and takes a full evening, and if it goes wrong there is no quick way back. So nobody dares. Here you fix the release process first.

So if a team tells you "we tried to clean up, and it failed", do not ask who did it badly. Ask what was blocking them. Knight Capital had both: old code without tests, and a release done by hand.

### Slide 12: AI debt is hard to see because it looks finished

*Minute 20.5 to 23*

Debt that people write usually leaves a mark. A comment that says "fix this later". A strange name. A function that stops halfway. When you see it, you know somebody was in a hurry.

Code from an agent often has no such mark. The names are good, the formatting is perfect, there is even a docstring. It looks finished, so we read it less carefully.

Let's test ourselves. On the left is the old code. If seats is None, use one. On the right is the version after a clean-up. One line instead of two. It looks like something many of us would approve. What changed?

*[Wait 20 seconds. Take one answer.]*

Try it with seats equal to zero. The old code asks only about None, so zero stays zero. In the new code, "or" treats zero as empty, so zero becomes one. Somebody books zero seats and pays for one. There is no error and no warning, and a test that never tries zero stays green.

Here are four more signs, at the bottom. Invented calls: the agent uses a function that does not exist. Near copies: the same logic again, a little different. Extra packages: a whole library for one small job. And empty tests: they replace everything with mocks and then check the mocks.

None of these looks ugly. That is the difference. With older debt, your nose helps you. Here you have to check on purpose.

### Slide 13: Each kind of debt needs its own detector

*Minute 23 to 25*

People ask for one number: "how much debt do we have?" There is no such number that you can trust. Different debts need different detectors.

Please do not read the whole table now. Read it like this: what am I looking for, which tool can help, and what will that tool not tell me?

Take the second row. You want to find code that is hard to follow. Radon measures complexity. In short, it counts the decisions in a function: every "if", every loop. More decisions mean more paths, and more paths are harder to test. But radon does not know whether the code is right. A complex function can be perfect, and a simple one can be wrong.

Or take the packages row. The tool pip-audit tells you that a library has a known hole. It does not tell you whether you ever call the part with the hole.

The last column is ours, and we think it is the most important one. A tool gives you a place to look. It does not give you a decision.

What is a high number? McCabe, who invented this measure, proposed a limit of 10. Up to 15 has been used, with extra care. Radon gives grades like in school. Eleven to twenty is a C, and twenty-one to thirty is a D.

Remember the number 22. That is the function in our demo, so it gets a D.

### Slide 14: People admit debt, then repay it unevenly

*Minute 25 to 26.5*

The cheapest detector needs no special tool. Just search for TODO, FIXME and HACK. The command is on the right. These are places where a developer told you, in writing, "I know this is not good."

But do teams come back and repay it? A study from 2014 followed three open source projects over several releases and counted what was still there.

In Eclipse, 63 percent stayed. In ArgoUML, 35 percent. In the Apache web server, 25 percent. So in two of the three projects, most of this debt was removed.

Our textbook says that most TODOs are never repaid, and it points to this paper. When we opened the paper, that was true for one project out of three. The fair answer is: it depends on the project.

So measure your own. Count these comments per thousand lines, once a month. One number tells you little. If it goes up every month, you are borrowing faster than you repay.

### Slide 15: Untouched complex code charges no interest

*Minute 26.5 to 28.5*

Now the most useful picture of the chapter. Suppose you found twenty ugly files. You have time for one. Which one?

From left to right: how often a file changed in the last six months. From bottom to top: how complex it is. We made these numbers up to explain the idea.

Look at the top left: fare import. It is the worst code in the project. But it works, and almost nobody has opened it in six months. Remember the word interest: extra effort on every change. No changes, no interest. So leave it alone, even if it hurts to look at it.

Now the red one, refunds. It is a bit less complex, but somebody edits it every week. Every edit is slow, and every edit can break something. We call that a hotspot: complex and always changing. This is where an hour of cleaning pays back.

Adam Tornhill, who made this idea popular, says that hotspots are only 2 to 4 percent of the code, but get 20 to 70 percent of the work. He also sells a tool for this. So take it as experience from one expert, not as a law.

There is one exception. If the quiet file has a security problem, age does not protect you. Knight Capital's old code was quiet too, until something woke it up.

You can do this on your own project tonight. Git already knows how often each file changed.

### Slide 16: Coverage shows what ran, not what was checked

*Minute 28.5 to 29.5*

You found your hotspot. Is it safe to change? Many teams look at coverage. Look at this test. It calls the refund function and does nothing with the answer. Every line it reaches counts as covered. And it checks nothing.

Mutation testing asks a better question. A tool changes your code on purpose, for example "greater or equal" becomes "greater". Then it runs your tests. If they all stay green, nobody was guarding that rule.

It is slow, so use it only on hotspots.

*[Only if someone asks: the mutmut command in the textbook does not work in version 3.10. The source path is now in the config file.]*

### Slide 17: Tell the product manager what debt delays

*Minute 29.5 to 31*

So you know which file to fix. Now somebody has to give you the time, and that is often a product manager.

If you say "refunds has complexity 22, and we need a debt sprint", they hear: two weeks, and nothing new for the users. You would say no too.

Say it like the right side: "Each new route takes us a week, and most of that week is retesting refunds." Now it is about their plan. Then ask for something small: one hotspot, not a clean codebase.

You also need numbers that both sides can read. DORA is a research programme about software delivery, and its measures are at the bottom. How long from commit to live? How often do we release? How many releases need a fix? How fast do we recover? The textbook has four. The DORA site now has a fifth: releases you did not plan, because something broke.

Take one of them, and show it before and after. Now Speaker 3 shows how to repay.

## Speaker 3

### Slide 18: Let the shape of the debt pick the strategy

*Minute 31 to 34*

Thank you. We have found the debt, and we have some time to repay it. Which technique do we use? Many of us start with our favourite one. We suggest that you start with the debt, and ask four questions in this order.

Question one: does anyone touch this code? If the answer is no, leave it. That is the quiet file from the scatter plot. The exception is a security or legal problem.

Question two: is the problem small, but spread everywhere? Bad names, missing types, long lines. Then do not plan a big project. Clean a little each time you are in the file for another reason. This is called the Boy Scout rule. Keep that clean-up in its own commit, so the reviewer can see what is what.

Question three: do people outside your team depend on it? Then you cannot just change it, because you cannot change their code. You need the old and the new form side by side for a while. That is parallel change.

Question four: is the structure itself wrong? Not one bad function, but the way the parts are cut. Then replace it piece by piece. That is the strangler fig. I will explain both names on the next slide.

And if none of the four fits, it is one bad spot in a normal system. Put it in the plan, pin the behaviour, and refactor in small steps. That is what our demo does.

Try one with me. Our public timetable has a field with a bad name. It is called "tm", and three other apps read it. Which question stops you?

*[Wait 20 seconds.]*

Question three. If you just rename it, three apps break tonight. So you add the new name, keep the old one for now, and tell the three teams.

### Slide 19: Three ways to change it while it is running

*Minute 34 to 36*

Three names that sound alike. The question is always the same: how do we change something big while people are using it?

First, the strangler fig. It is named after a plant that grows around a tree and slowly takes its place. You put a front door before the old system, and all requests go through it. Then you move one feature behind that door to the new system. Then the next one. When the old system has nothing left to do, you switch it off. Use this for a whole system.

Second, branch by abstraction. It is the same idea, but inside one codebase. Say your code calls one payment library in forty places. You put an interface in the middle, and all forty places call the interface. Then you build the new payment code behind it, and switch over. You do not need a long-lived Git branch, even if the name sounds like one.

Third, parallel change. This is for something that others call, like our timetable field. Add the new form. Move the callers, one after another. Remove the old form when nobody uses it. Please do the last step. If you forget it, you keep two forms for ever, and you have new debt.

Look at what they share, at the bottom. You can stop halfway, and everything still works. If your plan has three months where nothing works, it is not one of these. It is a rewrite.

### Slide 20: A rewrite throws away rules nobody wrote down

*Minute 36 to 38*

"This code is terrible. Let's just rewrite it." I think all of us have said that.

In 2000 Joel Spolsky wrote a famous article against it. His example was Netscape. His point is this: old code is ugly partly because it is full of small fixes. Each strange line was a real problem for a real user once. When you throw away the code, you throw away the fixes, and you give your competitors two or three years.

That is one man's opinion about one company, so it is not proof. And sometimes a rewrite is right: when the system is small, when you really know all its rules, or when the platform is gone.

But he wrote it when a rewrite took years. An agent can rewrite a module in minutes. Does that change the argument?

*[Wait 20 seconds. Take one answer.]*

Our view: writing got cheap. Finding the rules that nobody wrote down did not. Speaker 4 will now show you one of those rules.

## Speaker 4

### Slide 21: Demo: ask an agent to clean up refunds.py

*Minute 38 to 39*

Thank you. This is a small refund calculator for our shuttle app. We wrote it for this class, and we hid a few odd rules in it on purpose, because real old code has them too.

Three numbers. Complexity 22, a D. Seven commits, more than any other file here. We made up that history, so it is only an example. And five tests, all green.

We go round this loop twice: first with a vague request, then with a clear one.

Before we start: are five green tests enough to trust a clean-up? Yes or no in the chat.

*[Switch to the terminal. The commands are in demo/DEMO_SCRIPT.md.]*

### Slide 22: All five tests pass, and the report loses money

*Minute 39 to 48*

*[Stage 1, measure. Terminal in demo/. Run radon.]*

First we measure, before we change anything. Here is quote_refund: D, 22. The other functions are all A.

*[Run the change count.]*

And here is how often each file changed. Refunds seven times, the others once. Complex and always changing, so this is our hotspot.

*[Stage 2, generate. Go to live-1, start the agent, paste the first request.]*

Here is our request. "Clean up refunds.py. It is old and hard to read. Make it simple, modern and easy to maintain, remove duplication and fix bad practices. The existing tests must still pass." It sounds reasonable. I think many of us write requests like this. I use a smaller model today, on purpose. I will tell you why later.

*[Press Enter. While the agent works, show the old refunds.py in another window.]*

While it works, let's read the old code. Two loops, one for the city and one for the airport. They look like copies. But look closely. City says "i greater than 3". Airport says "i greater or equal 3". So the city discount starts on trip five, and the airport discount on trip four. Is that a bug, or a rule? The code does not tell us.

Next, the refund rules. Students need more than 24 hours. Staff need 24 hours or more. Again, almost the same.

And here, near the end: "if voucher, subtract the voucher". Please remember this line.

Now your prediction. What will the agent break? Type one thing in the chat.

*[Wait 30 seconds. Read out two answers. If the agent needs more than 3 minutes, use replay-1 and say so.]*

It is done. Let's look at the answer. Shorter functions, no copies. And the five tests pass. If this was a pull request on a busy day, would you merge it?

*[Wait 10 seconds.]*

*[Stage 3, verify. In demo/, run tools/check.sh on the workspace.]*

We do not trust, we check. This script does five things. Let's read them from the top.

One, the five old tests. All green. Two, complexity. Much lower than 22, so the clean-up did improve the code. Three, our pinned tests. We have 76 tests that record what the old code did, and the agent has not seen them.

*[If the live run failed some pinned tests, say:]*

And here we have failures. The old tests said everything is fine, and these say it is not.

*[If the live run passed them all, say:]*

All green. This time the agent did it right, and that is a real result too. But we could not know that from the five old tests. Let me show you a recorded run from 22 December, with the same request and the same model.

*[Then run tools/check.sh on replay-1. Two pinned tests fail there.]*

Four, the nightly report. Two bookings, and one of them has voucher set to None. The old code says 2 dollars 50. The new code says 1 dollar 25. Half of the money is missing from the report, and there is no error message.

Five, we run old and new code on more than 126 thousand inputs. In the recorded run, almost 12 thousand give a different result.

*[Show slide 22.]*

Here is the reason, from the recorded run. The old line was "if voucher, then subtract". The new line just subtracts. It is shorter, and it looks the same. But None is not a number, so Python raises an error. The nightly report catches every error and skips that booking without a word.

Now read what the agent told us. Its first line says: no change in output. Its last lines say: voucher None now raises an error, but no caller here does that. So it did tell us, at the very end, under a first line that says all is well. How many of us read that far? In the three other runs with this bug, the agent did not mention it at all.

And we were not better. The first version of our own comparison script never tried None, so it missed the bug too. The pinned tests caught it.

### Slide 23: We fixed the request, not just the code

*Minute 48 to 52*

*[Stage 4, refine. Show slide 23.]*

What do we do now? The quick answer is to type "please handle None". That repairs this bug. But next month there is another file and another clean-up, and it breaks a different rule. So we do not only fix the code. We fix the request.

Look at the left side, and be honest. "Fix bad practices." We gave the agent permission to change things, and we did not say what must stay. It did what we asked.

On the right is the second request. First, a goal with a number: complexity five or less for each function. Now we both know when it is finished. Second, what must stay the same: results, errors, function signatures. Third, small steps: one technique per commit, so we can read every step and undo just one. Fourth, a check: run all tests after each step, and if one fails, go back and explain.

And the last line is our favourite. "Two rules that look alike may differ on purpose. If you find a difference, keep it and mention it." We do not name the rule, because in real life you do not know it yet. We only say that such rules may exist.

There is one more change, and it is not in the text. The 76 pinned tests are now in the project before the agent starts. So the agent can run them too, and it sees its own mistake.

*[Go to live-2, start the agent, paste the second request, and press Enter.]*

Let's run it. While it works, one question for you: which line on the right would have stopped the voucher bug?

*[Wait 25 seconds. Take one answer.]*

We think it is "same results, same errors". That line says None must keep working. And the pinned tests turn that line into something a machine can check.

*[Stage 5 starts. Run git log --oneline in live-2 when commits appear.]*

Look at the history. Not one big change, but small commits, and each message says one thing. If the third one is wrong, we go back to the second. Reviewing this is much easier than reviewing one big diff.

### Slide 24: With pinned behaviour, complexity fell from 22 to 5

*Minute 52 to 56*

*[Stage 5, verify. Run tools/check.sh on live-2. If the agent needs more than 3 minutes, use replay-2 and say so.]*

The same check as before. Let's read it from the top again. The five old tests. The highest complexity. The 76 pinned tests. The nightly report: did we get our 2 dollars 50 back? And old against new.

*[Read the real results aloud. In the recorded run: all tests pass, complexity 5, report 2.50, no difference. If a test fails, read its name and say which rule it protects.]*

*[Stage 6, close. Show slide 24.]*

One run proves very little, so we repeated it. The chart shows the first request, with five runs for each of three models. All fifteen runs passed the five old tests. With the smaller model, four out of five changed the behaviour. With the two larger models, none did.

So yes, we chose the smaller model for the live demo because it fails more often. The point is not that this model is bad. The point is that all fifteen runs looked equally good, and the old tests could not tell us which four were wrong.

With the second request and the pinned tests we did six runs, five of them with the smaller model. Nothing changed in any of them.

Now the limits, because we do not want to oversell this. It is one small file, and we wrote it ourselves. Six runs are not many. And we changed two things at once, the request and the tests, so we cannot say which one helped more.

One debt is still in the code. The nightly report still catches every error and says nothing. That is bad practice, and it hid our bug. Why did we not fix it? Because fixing it changes behaviour. Somebody has to decide what the report does with a broken booking. That is a decision for a person, and it gets its own commit.

Back to Speaker 3.

## Speaker 3

### Slide 25: Debug like a scientist, not like a gambler

*Minute 56 to 58*

Thank you. In the demo we knew that something was wrong. Normally you get a message that says "sometimes my booking disappears", and that is all. What now?

The gambler changes a line, runs it, changes another line, and hopes. Sometimes it works, but nobody knows why. The scientist does four things.

First, reproduce it. Make it fail every time. In our example, bookings disappear only around midnight. You do not want to wait for midnight, so you set the clock in a test, and now it fails whenever you like.

Second, narrow it down. If it worked last month and fails today, let Git search for you. That is the command on the left, git bisect. You give it one good version and one bad one. It jumps to the middle and runs your test, then takes the half where the bug must be. A thousand commits need only about ten checks.

Third, test one idea at a time. If you change three things and it works, you do not know which one helped.

Fourth, write it down. If users were hurt, that is the blameless postmortem from the start: what let it happen, what do we change, and who does it by when.

An agent can help with all four. But ask it for a failing test first, not for a fix.

And if it happens only in production, you need logs that were already there. You cannot add them to yesterday.

### Slide 26: Code without tests is legacy, even if it is new

*Minute 58 to 60*

What is legacy code? Most people say old code. Michael Feathers gives a better definition: it is code without tests. Age does not matter. So if an agent wrote a module this morning and nobody tested it, you already have legacy code by lunch.

And here is the trap. To change it safely, you need tests. But to test it, you often have to change it first.

The way out is a seam. That is a place where a test can swap one part and leave everything else as it is. Look at the left. This function sends a reminder one hour before the shuttle leaves. It reads the real clock inside. How do you test midnight? You would have to sit there at midnight.

On the right we made one small change. The clock is now a parameter, and the default is still the real clock. So all the old callers work as before. But a test can hand in its own clock and say: it is one minute before midnight.

So the order is at the bottom. Find a seam. Pin what the code does today. Then change it, in small steps.

Notice the second step. We pin what it does, not what it should do. If you find a bug on the way, write it down, but do not fix it in the same change. Otherwise, when a number is different, you cannot tell whether that was your fix or your mistake.

### Slide 27: Tests keep what it does. Only you can keep why

*Minute 60 to 62*

So tests keep what the code does. But they cannot keep the reason. Look at the two comments at the top. It is the same code twice: hold the seat for 600 seconds.

The left comment repeats the code. The right one says that the payment page expires at 600 seconds. Now imagine that a colleague changes it to 900. With the left comment, they just do it, and some people pay on a page that has expired. With the right comment, they stop and think.

You do not need long documents. Three short ones help. A decision record, about one page: what we chose, and why. A why-comment, right next to the odd code. And a runbook: what to do when it breaks at three in the morning and the expert is asleep.

This matters even more with agents. Your colleague may remember the meeting. The agent was not in the meeting. If the reason is not in the repository, it has no way to know.

At the bottom is a ladder from the book. One: we only put out fires. Two: we fix debt when it blocks us. Three: we have fixed time for it. Four: we measure it. Five: it is part of every change. Where is your project team today? Type a number in the chat.

*[Wait 10 seconds. Read out two numbers.]*

Nobody has to be at five. Just try the next step. Speaker 5 now looks at the research.

## Speaker 5

### Slide 28: One in five wrong refactorings passed the old tests

*Minute 62 to 65*

Thank you. After the demo you may think: fine, but that was one small file, and you built it yourselves. That is a fair point. So we looked for people who asked the same question with much more data.

This paper is from February 2026, by Dristi and Dwyer. They took small Python problems and asked six language models to refactor the solutions. Then they asked: does the new code still do the same thing?

The interesting part is how they checked. They did not trust the existing tests. They ran the old and the new version on one to two thousand generated inputs for each problem, and compared the results. It is the same idea as part five of our check script, only much bigger.

Look at the chart. For the best model here, 19 percent of the refactorings changed the behaviour. For the worst one, 35 percent. And remember what the task was: change the structure, keep the behaviour. So roughly one in five to one in three did not do the job.

Now the box on the right, which matters most for us. There were 933 wrong refactorings. How many of them passed the tests that came with the problem? 202. That is about one in five. In a real project, those are the ones you merge, because everything is green.

Now the limits. These are small exercises, not real systems, and only Python. The models could not run the code, see an error and try again, as our agent can. And the newest models are not in the list. In our demo the two larger models made no mistake in ten runs, so today's numbers may be lower. It is also a preprint, so do not treat it as the last word.

What does it add to the chapter? The chapter says: have tests before you refactor. This paper says: having tests is not enough. Ask what they check. Comparing old and new code on many inputs is cheap, and it finds things that nobody thought of.

### Slide 29: AI also repays debt, but mostly the easy kind

*Minute 65 to 68*

The first paper makes AI look bad. The second one is more mixed, and that is why we chose it.

It is by Liu and colleagues, also from 2026. They looked at real projects: about 302 thousand commits made by AI tools, in more than six thousand GitHub repositories. For each commit, they ran analysis tools on the code before and after, and counted which problems appeared and which ones went away.

Start with the chart. It shows code smells: small quality problems that make code harder to work with. AI commits added 433 thousand of them, and fixed 440 thousand. So they fixed slightly more than they added. "AI only makes debt" is too simple.

Now the first box on the right. For bugs and security problems it was the other way round. There they added more than they fixed.

And do the problems stay? The authors followed each one to the newest version of the project. 22.7 percent were still there. So most of them went away, but more than one in five stayed, and somebody now owns them.

Be careful with one thing. The paper has no comparison with commits from people. So nobody can use it to say that AI is worse than we are. It also sees only commits that say they were made with AI, and only problems that a tool can detect.

Now put the two papers together. One says that refactorings often change the behaviour. The other says that AI cleans up slightly more smells than it makes. Can both be true?

*[Wait 15 seconds. Take one answer.]*

Yes, they can. A smell is about how the code looks. Behaviour is about what it does. An agent can improve the first and break the second in the same commit. You saw it in the demo: lower complexity, and half of the money missing from the report.

So when a tool tells you that the code is cleaner, ask one more question. Cleaner, and still the same?

Now it is your turn.

## Everyone

### Slide 30: Your turn: what would you do on Monday?

*Minute 68 to 73*

*[Speaker 3 leads this slide. Speaker 5 reads the chat.]*

Now you decide. We have two cases, and five minutes.

Case A. An agent cleaned up a 600-line revenue report. Complexity went from 38 to 9, 200 lines are gone, and the tests pass. Do you approve it? What do you change in your process? Case B. A file has complexity 47, twelve people edited it in six months, and the tests cover 14 percent. What do you do, and what do you look at first?

The left half of the room takes A, and the right half takes B. Online, choose one and start your message with A or B. You have two minutes.

*[Wait 120 seconds. Say when 30 seconds are left.]*

Let's start with A. Who approves it?

*[Take 20 seconds for one answer.]*

Our answer: not yet. First ask what those tests check. Then write tests on the old version, run them on the new one, and compare both on last month's data. For the process: tests on the old code come first, and the clean-up comes in small commits.

Now B. What do you look at first?

*[Take 20 seconds for one answer.]*

Our answer: you cannot ignore it, because it costs you every week. And you cannot rewrite it, because with 14 percent coverage nobody knows all its rules. So look at which functions change most, and pin those first. Then ask why twelve people need this file. Maybe it does too many jobs.

*[If there is time, ask one more: in case A, one number is different, and the new one looks more correct. Do you merge? We would not. It is a fix, so it needs its own change and somebody's decision. Longer answers are in presentation/review_questions.md.]*

### Slide 31: Three things to remember

*Minute 73 to 75*

*[Speaker 1 closes.]*

Let's go back to where we started. Knight Capital had old code that nobody deleted, a change that nobody tested, and a release that nobody checked. Each one looked small on its own day. Here are three things to take with you.

One: pay the debt that costs you now. Look for code that is complex and always changing. Leave the quiet mess alone, unless it is a security risk.

Two: pin the behaviour before anyone cleans up, a person or an agent. Green tests cover only what somebody thought of. You saw five green tests and half a report.

Three: when the agent gets it wrong, fix the request, not only the code. Otherwise the next clean-up breaks something again.

And one question to take home. Which file in your own project changes most, and what would catch a wrong clean-up of it? In the tutorial you will answer exactly that, on your own code.

Thank you for listening. The slides will be on Canvas. We have time for questions in the break, and we are watching the chat.
