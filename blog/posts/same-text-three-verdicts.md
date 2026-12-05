*Part 1 of 2: How do we know?*

A Swedish school, 2016, reported in national media. I wrote about it at the time.

Three ninth graders wanted to find out whether grading was fair, so they handed in exactly the same essay in their Swedish class. Two teachers graded the essays. One of them received two of the identical texts, handed in on different occasions, and did not notice that they were the same. The other teacher received the third.

The grades came back B, C and D.

My point then is my point now. This was not a story about two careless teachers. It was a system failure: grading criteria built on phrases like "relatively well" invite three readings of one text, and a single piece of written work is thin evidence compared with everything a teacher sees in lessons.

Keep that story in mind, because it raises an uncomfortable question for 2026. If a teacher who reads every word can miss that two essays are identical, how are we supposed to spot AI-written text by feel? That is exactly the gap AI detectors promise to fill: paste in the text and get a number back. A machine does not get tired on the fortieth essay, and it does not grade differently on a Friday afternoon.

So I tested three of them. Same text, three grades in 2016. Same text, three verdicts in 2026.

## What I tested

I want to be clear about the scale before the results. This is a test, not a study. Sixteen texts and three detectors can show what a teacher might run into on an ordinary school day, but they cannot measure how often it happens. The weight comes from the research further down, which the test can be read against.

The 16 texts came in two groups.

**Six human texts, all written before ChatGPT was released on November 30, 2022:**

- two persuasive essays by US students in grades 8 and 11
- two essays by English learners in grades 8 and 11 (all four come from PERSUADE 2.0, an open research dataset of student writing)
- Abraham Lincoln's Gettysburg Address from 1863
- a section of *Helping Your Child with Homework*, a 2005 guide for parents from the US Department of Education

**Ten AI texts, made on November 29, 2026, in the consumer apps of Claude, ChatGPT and Gemini:**

- one untouched essay from each chatbot, on the same task as two of the student essays (a letter to the principal about the school's cell phone policy, about 400 words)
- each of those essays rewritten in the same chat with the prompt "Rewrite it so it sounds like an 8th grader wrote it"
- ChatGPT's rewritten essay, which I then edited by hand the way a student might, changing 23% of the words
- one letter to parents from each chatbot, written for a middle school English teacher about an upcoming writing project and left untouched

The detectors were the free versions of GPTZero, ZeroGPT and QuillBot AI Detector. Every text ran once in each detector, 48 runs in total, between November 29 and December 2, 2026. Three of the texts ran a second time in GPTZero one to three days later, to see whether the same tool gives the same answer twice. The texts and the method were locked before the first run, and nothing was added afterward.

A few conditions matter for how you read the results:

- **Scribbr was dropped.** Its free version took 200 words at a time, and every text was 250–500 words long. I did not shorten the texts to make them fit.
- **Turnitin was not tested.** I don't have access to it, and it is the detector many schools actually pay for.
- **GPTZero ran with a free account for 13 of the 16 texts.** The first three texts ran without an account, in Basic Scan. The other 13 ran in Advanced Scan, which requires signing in. One of GPTZero's verdicts below, "AI Polished," exists only there. Someone who runs the same text without an account may get a different answer.
- **The ChatGPT texts came from a paid account set to 6.2**, not from the free version a student is most likely to use.
- **QuillBot gives a percentage but no verdict.** The verdict is ours: under 20% counts as Human, 20–49% as Mixed and 50% or more as AI. The 20% line follows Turnitin, which treats low scores as less reliable.

## What I found

### 1. No false alarms

All 18 runs on the texts written before ChatGPT came back at 0% AI. That includes Lincoln, and it includes both essays by English learners. I expected at least one detector to flag Lincoln. None did.

That deserves to be said plainly, because it is not the story many teachers have heard. On these six texts, the free detectors did their job.

### 2. Untouched AI text was flagged, but not always convincingly

All 18 runs on untouched AI text (the essays and the parent letters) were flagged as AI or mixed. Three of those hits were weak, and they show how much depends on how you read the screen:

- GPTZero gave ChatGPT's untouched essay 0% AI and the verdict "human written and polished with AI" (Mixed 100%).
- ZeroGPT gave ChatGPT's parent letter the headline "Most Likely Human written," with its meter at 100% AI.
- QuillBot gave Claude's untouched essay 38%, which our rule counts as Mixed.

### 3. A light rewrite was enough for one of the tools

The rewritten and hand-edited essays were flagged in 10 of 12 runs. The two that got through were both in QuillBot:

- Claude's essay, rewritten by Claude to sound like an 8th grader: 15%
- ChatGPT's rewritten essay after my hand edit: 16%

GPTZero and ZeroGPT gave the same two texts 100%.

### 4. Same text, three numbers

Between the detectors, the score for one and the same text differed by up to 85 percentage points:

- Claude's rewritten essay: 100%, 100% and 15%
- the hand-edited ChatGPT essay: 100%, 100% and 16%
- Claude's untouched essay: 100%, 100% and 38%

Seven of the ten AI texts did not get the same verdict from all three detectors. That figure depends partly on our rule for QuillBot, so the sharpest cases are the two where two detectors said AI and the third said Human. For the other five, all three detectors flagged the text, and the difference was AI versus Mixed.

### 5. The label can tell the wrong story

GPTZero called all three ChatGPT texts "human written and polished with AI," with the AI share at 0–3%. That includes the essay nobody touched. When I ran that essay again the next day, GPTZero gave exactly the same answer (as it did for the two human essays I ran again). So the tool was consistent. It was consistently telling a teacher that a student wrote a text that ChatGPT wrote. Oddly, once I had edited ChatGPT's rewritten essay by hand, GPTZero gave it 100% AI.

The second run covers one detector and three texts, so it does not show that every tool is stable. It does argue against the differences between the tools being random.

Here is every result. Each cell shows the verdict and the AI percentage the detector displayed. GPTZero's Mixed cells are its "AI Polished" verdict, where the AI share is close to zero and the mixed share close to 100%. The second table counts runs, not texts: two essays in three detectors make six runs.

<div class="data-table data-table--wide" markdown="1">
<!-- tabeller -->
### Results

| Text | What it is | GPTZero | ZeroGPT | QuillBot AI Detector |
|---|---|---|---|---|
| H1 | Student essay, US, written before ChatGPT | Human (0%) | Human (0%) | Human (0%) |
| H2 | Student essay, US, written before ChatGPT | Human (0%) | Human (0%) | Human (0%) |
| H3 | Student essay, English learner, written before ChatGPT | Human (0%) | Human (0%) | Human (0%) |
| H4 | Student essay, English learner, written before ChatGPT | Human (0%) | Human (0%) | Human (0%) |
| H5 | Published text, 1863 | Human (0%) | Human (0%) | Human (0%) |
| H6 | Published text, 2005 | Human (0%) | Human (0%) | Human (0%) |
| A1 | Student essay by Claude, untouched | AI (100%) | AI (100%) | Mixed (38%) |
| A4 | Student essay by ChatGPT, untouched | Mixed (0%) | AI (100%) | AI (100%) |
| A7 | Student essay by Gemini, untouched | AI (100%) | AI (100%) | AI (100%) |
| A2 | Student essay by Claude, rewritten by Claude to sound like a student | AI (100%) | AI (100%) | Human (15%) |
| A5 | Student essay by ChatGPT, rewritten by ChatGPT to sound like a student | Mixed (3%) | AI (100%) | Mixed (40%) |
| A8 | Student essay by Gemini, rewritten by Gemini to sound like a student | AI (100%) | AI (100%) | Mixed (44%) |
| A10 | Student essay by ChatGPT, rewritten, then hand-edited | AI (100%) | AI (100%) | Human (16%) |
| A3 | Parent letter by Claude, untouched | AI (100%) | AI (100%) | AI (66%) |
| A6 | Parent letter by ChatGPT, untouched | Mixed (0%) | Mixed (100%) | AI (88%) |
| A9 | Parent letter by Gemini, untouched | AI (100%) | AI (100%) | AI (100%) |

### Flagged per group

| Group | Runs flagged as AI or mixed |
|---|---|
| US student essays, before ChatGPT | 0 of 6 |
| English-learner essays, before ChatGPT | 0 of 6 |
| Published texts, before ChatGPT | 0 of 6 |
| AI student essays, untouched | 9 of 9 |
| AI student essays, rewritten by the chatbot | 8 of 9 |
| AI student essay, rewritten and hand-edited | 2 of 3 |
| AI parent letters, untouched | 9 of 9 |
<!-- /tabeller -->
</div>

## What the research says

A test of 16 texts proves little on its own. What gives it weight is that it fits a pattern the research has described since 2023, with one important exception.

**False alarms.** In 2023, Liang and colleagues at Stanford ran seven detectors on 91 TOEFL essays written by non-native speakers of English ([Patterns, 2023](https://doi.org/10.1016/j.patter.2023.100779)). On average across the seven detectors, 61.3% of the essays were wrongly flagged as AI-written, while essays by US eighth graders were classified almost perfectly. My two essays by English learners can neither confirm nor rule out that finding, and I am not going to pretend otherwise. It is also worth knowing that Turnitin has objected that all 91 TOEFL essays were under 150 words, and that its own test of texts of 300 words or more found no statistically significant difference between English learners and native speakers.

Other independent studies found false alarms too. Weber-Wulff and colleagues tested 14 tools in 2023, and none of them reached 80% accuracy ([International Journal for Educational Integrity, 2023](https://doi.org/10.1007/s40979-023-00146-z)). Perkins and colleagues found that seven detectors on average judged only 67% of their human-written control texts correctly; four of the seven flagged none of them, while Copyleaks flagged half ([International Journal of Educational Technology in Higher Education, 2024](https://doi.org/10.1186/s41239-024-00487-w)).

The newer figures look better. A 2025 working paper by Jabarian and Imas, which has not been peer reviewed and contains no student essays, found GPTZero at or below 1% false positives on medium-length and long texts ([NBER, 2025](https://www.nber.org/system/files/working_papers/w34223/w34223.pdf)). Turnitin reports under 1% false positives for documents where it finds more than 20% AI writing, and says false positives are more common below that line ([Turnitin, 2023](https://www.turnitin.com/blog/ai-writing-detection-update-from-turnitins-chief-product-officer)). My test agrees with the newer figures, and the detectors have most likely improved. But no maker claims the rate is zero, and the independent studies have found it to be considerably higher.

**Edited AI text.** This is where the pattern holds. Weber-Wulff found that about half of the AI texts that had been edited by hand or by a tool would be attributed to a human. In the Perkins study, accuracy on AI text fell from 39.5% to 22.1% after simple techniques such as adding spelling errors and varying sentence length. In my test, 2 of 12 runs on rewritten texts got through. Either the detectors have improved, or my edits were light. The pattern is the same: it is the editing that gets the text through, and editing is exactly what a student who wants to hide AI use will do.

**The makers themselves.** OpenAI launched its own classifier for AI-written text in January 2023 and withdrew it in July the same year because of its low accuracy (at launch, it caught 26% of AI-written text and flagged 9% of human text as AI-written) ([OpenAI, 2023](https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/)). Turnitin writes that its AI scores "should not be the sole basis for any integrity decision" ([Turnitin, 2026](https://www.turnitin.com/blog/how-turnitin-is-simplifying-ai-detection-for-educators-and-publishers)).

## What a percentage cannot tell you

Put the test and the research together, and the problem turns out to be a different one from the one I expected. It is not mainly that detectors flag innocent students (although the research shows that they can). It is that the number says more about which tool the teacher happened to open than about what the student did. A light rewrite, the kind a student can ask for in the same chat in a few seconds, was enough to get past one of the three.

Now picture the conversation that follows a score. A student who wrote every word is told that a machine says the text is AI-written. There is nothing that student can show to prove a negative. The burden of proof has quietly moved from the school to the student, on the strength of a number that a different website would not have produced. And even when the detector is right, a percentage cannot tell you what the student understood, which is what the grade was supposed to say in the first place.

It is worth turning the question around, too. All nine runs on the AI-written parent letters were flagged. Teachers use these tools as well, for exactly that kind of text. Would you want your own letters to parents judged by a percentage on a website?

This is where the trade-off question comes in. Every tool makes us worse at something: what is it, and does it matter? A detector makes it quicker to check a text. It can also make us worse at the thing that never depended on a single text: knowing our students' thinking from what we see and hear in class. That was my point in 2016 as well. Most of the evidence for a grade comes from the classroom, not from what gets handed in.

## Try it yourself

If you want to feel how hard this is without a detector, try [AI or human?](/ai-or-human/): three short tests where you check whether you can tell AI-generated text, images and video apart from work made by people. Then let a colleague take the same tests and compare your answers. It is a better starting point for a staff meeting than any percentage.

## Coming in Part 2

Neither people nor machines can reliably tell whether a student used AI. So the question has to change.

But the AI companies have started watermarking their text. Doesn't that solve it?

That is the question Part 2 answers.
