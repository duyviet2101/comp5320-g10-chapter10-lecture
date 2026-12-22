# Review questions

Use Q2 and Q1 in class. Q5 is partly covered by the opening postmortem. Answers are ours and take about 60 seconds to say.

## Q2. AI refactor with no safety net (use in class, 3 min)

**Answer:** Do not approve yet. Lower complexity says the code is easier to read, not that the numbers are the same. Green tests only help if they cover the rules that matter, so first ask what they check. Take the version before the change, write characterisation tests on it, and run them on the new version. For a revenue report, also run both versions on last month's real data and compare every figure. Then ask for the change in small commits. For the team: no agent refactor is reviewed without tests that were written against the old code and merged first.

**Trade-off:** Speed of merging against confidence that behaviour is unchanged.
**Follow-up:** The comparison finds one difference, and the new result looks more correct. Do you merge?

## Q1. Hotspot triage (use in class, 2 min)

**Answer:** Ignoring it is out: it is complex and it changes constantly, so the team pays for it every week. A rewrite is out too: 14% coverage means nobody can say what it does. Before choosing, look at which functions change, how many recent bugs came from this file, and whether twelve people edit it because it does too many jobs. Start by pinning the functions that change most, then refactor those in small steps. Choose a strangler fig only if the evidence shows a boundary problem, not just messy code.

**Trade-off:** Acting now against gathering enough evidence to pick the right strategy.
**Follow-up:** What number would convince you to leave this file alone?

## Q3. Strangler fig argument

**Answer:** Against the rewrite. The service still earns 30% of revenue, and "unmaintainable" usually means its rules are not written down, which is also why a rewrite would miss some. Put a facade in front, move one payment type at a time, compare old and new results, and keep the old path until they agree. Before starting: characterisation tests on current payments, a facade that can route and roll back, and monitoring that compares both sides.

**Trade-off:** A clean start against continuous, reversible delivery.
**Follow-up:** When would you accept a rewrite?

## Q4. Reframing debt for a product manager

**Answer:** Do not ask for a debt sprint. Say what the debt does to their roadmap: how long a change takes from commit to production, how often a release needs a fix, and which file is behind the late features. The smallest useful step is about half a day: list the most changed files, match them with recent bug tickets, and show the top one. Then ask for one hotspot, not a clean codebase.

**Trade-off:** Visible features now against delivery speed later.
**Follow-up:** The product manager says "fine, but show me it worked". What do you measure?

## Q5. Knight Capital postmortem

**Answer:** Code debt: unused code stayed callable, so delete it when the feature ends. Test debt: part of that code was moved in 2005 and not retested, so test anything still reachable. Process debt: deployment was manual with no written procedure or second check, so verify every server automatically. The process change that limits the damage most is a rehearsed stop rule: who may halt trading, and on what signal. During the incident the team removed good code from seven servers, which made it worse.

**Trade-off:** Preventing the fault against limiting its damage.
**Follow-up:** Which of these three would your own project fail today?
