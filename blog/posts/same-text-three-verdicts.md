*Part 1 of 2: How do we know?*

Ten years ago, a school in Sweden made the national news. I wrote about it when it happened. Here's a recap. Three ninth graders decided to test the system by turning in identical copies of an essay. Two different teachers graded the essays. One teacher received two of the copies, and the other teacher graded the third copy.

The students got a B, a C and a D on the essays. In Sweden, grades go from A (best) to F (fail). A, C and E have quality standards, while B and D don't.

My point then and now is the same. This wasn't a story about the teachers, but about a system failure. The Swedish grading criteria were built on phrases like "relatively well," and a grade was supposed to be assigned at the end of the term. Despite that, there was nothing prohibiting teachers from grading essays and other assignments, and many teachers did. When setting grades, the teacher is supposed to use all their knowledge about the student's abilities, so it makes sense for the teacher to think the same way when grading an essay.

Keep that story in mind as I look at the technology that students have access to in 2026 and beyond. If a teacher can miss two identical essays, how do we expect teachers to spot AI-written text, especially if the school where the teacher works hasn't trained its teachers in AI? This is the gap that AI detectors promise to fill. The teacher pastes the text and gets a number back.

I decided to test three of them to get a feel for the quality of the detectors today. If the school where a teacher works doesn't have a system, I imagine some teachers use free tools online.

## What I tested

This is a small test, not a large study. Sixteen texts and three detectors show what a teacher might run into, but they don't tell the full story. More research is needed, especially since the technology is advancing quickly. Whether students' texts should be fed into an AI is another question to talk about before doing that.

**The 16 texts came in two groups. Group 1 consisted of human-written texts, all written before ChatGPT was released in November 2022:**

- two persuasive essays by US students in grades 8 and 11
- two essays by English learners in grades 8 and 11 (all four come from PERSUADE 2.0, an open research dataset of student writing)
- Abraham Lincoln's Gettysburg Address from 1863
- a section of *Helping Your Child with Homework*, a 2005 guide for parents from the US Department of Education

**Group 2 consisted of texts made by AI (ChatGPT, Gemini and Claude) on November 29, 2026:**

- one untouched essay from each chatbot, on the same task as two of the student essays (a letter to the principal about the school's cell phone policy, about 400 words)
- each of those essays rewritten in the same chat with the prompt "Rewrite it so it sounds like an 8th grader wrote it"
- ChatGPT's rewritten essay, which I then edited by hand the way a student might, changing 23% of the words
- one letter to parents from each chatbot, written for a middle school English teacher about an upcoming writing project and left untouched

The three detectors were the free versions of GPTZero, ZeroGPT and QuillBot AI Detector. I ran every text once in each detector over four days (since I hit the daily limit for the free versions), for a total of 48 runs. Three of the texts ran a second time in GPTZero one to three days later, to see whether the same tool gives the same answer twice. The texts and the method were locked before the first run, and nothing was added afterward.

A few things to keep in mind when reading the results:

- **Scribbr was dropped.** Its free version took 200 words at a time, and every text was 250–500 words long. I did not shorten the texts to make them fit.
- **Turnitin was not tested.** I don't have access to it, and it is the detector many schools actually pay for.
- **GPTZero ran with a free account for 13 of the 16 texts.** The first three texts ran without an account, in Basic Scan. The other 13 ran in Advanced Scan, which requires signing in. One of GPTZero's verdicts below, "AI Polished," exists only there. Someone who runs the same text without an account may get a different answer.
- **The ChatGPT texts came from a paid account set to 6.2**, not from the free version a student is most likely to use.
- **QuillBot gives a percentage but no verdict.** The verdict is ours: under 20% counts as Human, 20–49% as Mixed and 50% or more as AI. The 20% line follows Turnitin, which treats low scores as less reliable.

## My findings

### No false alarms

All 18 runs on the texts written before ChatGPT came back at 0% AI. I expected at least one false alarm, but as I wrote earlier, the technology is developing quickly and keeps getting better. On these six texts, the free detectors did their job.

### Untouched AI text was flagged, but not always convincingly

All 18 runs on untouched AI text (the essays and the parent letters) were flagged as AI or mixed. Four of those hits were weak.

- GPTZero gave ChatGPT's untouched essay and parent letter 0% AI and the verdict "human written and polished with AI" (Mixed 100%).
- ZeroGPT gave ChatGPT's parent letter the headline "Most Likely Human written," with its meter at 100% AI.
- QuillBot gave Claude's untouched essay 38%, which our rule counts as Mixed.

### A light rewrite was enough for one of the tools

The rewritten and hand-edited essays were flagged in 10 of 12 runs. The two that got through were both in QuillBot:

- Claude's essay, rewritten by Claude to sound like an 8th grader: 15%
- ChatGPT's rewritten essay after my hand edit: 16%

GPTZero and ZeroGPT gave the same two texts 100%.

### Same text, three numbers

Between the detectors, the score for one and the same text differed by up to 100 percentage points:

- ChatGPT's untouched essay: 0%, 100% and 100%
- Claude's rewritten essay: 100%, 100% and 15%
- the hand-edited ChatGPT essay: 100%, 100% and 16%
- Claude's untouched essay: 100%, 100% and 38%

Seven of the ten AI texts did not get the same verdict from all three detectors. That figure depends partly on our rule for QuillBot, so the sharpest cases are the two where two detectors said AI and the third said Human. For the other five, all three detectors flagged the text, and the difference was AI versus Mixed.

### The label can tell the wrong story

GPTZero called all three ChatGPT texts "human written and polished with AI," with the AI share at 0–3%. That includes the essay nobody touched. When I ran that essay again the next day, GPTZero gave exactly the same answer (as it did for the two human essays I ran again). So the tool was consistent. It was consistently telling a teacher that a student wrote a text that ChatGPT wrote. Oddly, once I had edited ChatGPT's rewritten essay by hand, GPTZero gave it 100% AI.

Here is every result. Each cell shows the verdict and the AI percentage the detector displayed. GPTZero's Mixed cells are its "AI Polished" verdict, where the AI share is close to zero and the mixed share close to 100%.

The second table counts runs, not texts: two essays in three detectors make six runs.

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

Other independent studies found false alarms too. Weber-Wulff and colleagues tested 14 tools in 2023, and none of them reached 80% accuracy ([International Journal for Educational Integrity, 2023](https://doi.org/10.1007/s40979-023-00146-z)). Perkins and colleagues found that seven detectors on average judged only 67% of their ten human-written control texts correctly; four of the seven flagged none of them, while Copyleaks flagged half ([International Journal of Educational Technology in Higher Education, 2024](https://doi.org/10.1186/s41239-024-00487-w)).

The newer figures look better. A 2025 working paper by Jabarian and Imas, which has not been peer reviewed and contains no student essays, found GPTZero at or below 1% false positives on medium-length and long texts ([NBER, 2025](https://www.nber.org/system/files/working_papers/w34223/w34223.pdf)). Turnitin reports under 1% false positives for documents where it finds more than 20% AI writing, and says false positives are more common below that line ([Turnitin, 2023](https://www.turnitin.com/blog/ai-writing-detection-update-from-turnitins-chief-product-officer)). My test agrees with the newer figures, and the detectors have most likely improved. But no maker claims the rate is zero, and the independent studies have found it to be considerably higher.

**Edited AI text.** This is where the pattern holds. Weber-Wulff found that about half of the AI texts that had been edited by hand or by a tool would be attributed to a human. In the Perkins study, accuracy on AI text fell from 39.5% to 22.1% after simple techniques such as adding spelling errors and varying sentence length. In my test, 2 of 12 runs on rewritten texts got through. Either the detectors have improved, or my edits were light. The pattern is the same: it is the editing that gets the text through, and editing is exactly what a student who wants to hide AI use will do.

**The makers themselves.** OpenAI launched its own classifier for AI-written text in January 2023 and withdrew it in July the same year because of its low accuracy (at launch, it caught 26% of AI-written text and flagged 9% of human text as AI-written) ([OpenAI, 2023](https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/)). Turnitin writes that its AI scores "should not be the sole basis for any integrity decision" ([Turnitin, 2026](https://www.turnitin.com/blog/how-turnitin-is-simplifying-ai-detection-for-educators-and-publishers)).

## What a percentage cannot tell you

When I combine my test and the research, the problem is a different one than I expected. It is not mainly that detectors flag innocent students (although the research shows that they can). It is that the number says more about which tool the teacher happened to open than about what the student did. A light rewrite, the kind a student can ask for in the same chat in a few seconds, was enough to get past one of the three detectors.

What happens if a teacher accuses a student of using AI, and the student actually wrote the text? The student will have a hard time proving that no AI was used in the writing process. The burden of proof has quietly moved from the school to the student. All based on a number from a system that we don't know much about, especially if another tool might have shown a different number. Even if the detector is right, what does 15% or 66% actually mean? Education is about learning, not about producing texts. Do we know what each student has learned, or are we measuring something else?

A final question to teachers who use these kinds of tools: would you appreciate it if your principal used the same tool to test your letters to parents?

This is where the trade-off question comes in. A tool is worth using when it adds a lot of value and the downside is limited. Every tool makes us worse at something. If we start using these tools widely, what happens to teachers' ability to discover and develop students' thinking and learning? I'm not for or against this technology per se, but we need to think carefully and talk about the consequences in the short and long term before we adopt big changes widely. Students' thinking and learning are best seen in class during lessons, not in essays they write at home.

## Try it yourself

If you want to feel how hard this is without a detector, try [AI or human?](/ai-or-human/): three short tests where you check whether you can tell AI-generated text, images and video apart from work made by people. Then let a colleague take the same tests and compare your answers. It is a better starting point for a staff meeting than any percentage.

## Coming in Part 2

As long as neither people nor machines can tell with 100% certainty whether a student used AI, the question has to change. The AI companies have started watermarking their text. Doesn't that solve it? That is the question Part 2 answers.

This text was written partly by me and partly by Claude.
