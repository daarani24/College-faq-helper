# Requirements — College FAQ Helper

Based on [intent.md](intent.md) (**[Assumed]** this is the approved version, even though the `Approved by:` line is currently blank).

## Requirements

| ID | Requirement | Pass Test | Result |
|---|---|---|---|
| **REQ-1** | **Ask a question:** A student can type a question in the web form on `/` and click **Ask** to submit it. | Open `/`, type a question, and click **Ask**. Does the page return a reply box without a browser or server error? | ☐ Yes / ☐ No |
| **REQ-2** | **FAQ-only answers:** Answers come only from the `## ` sections in [faq.md](../data/faq.md) (read via [faq_reader.py](../faq_reader.py)), and the app never invents a college rule. | Test 10 classmate questions on the 7 FAQ topics. Do at least 8 of 10 return the right FAQ info, with **0** made-up rules? | ☐ Yes / ☐ No |
| **REQ-3** | **Show the source:** Every FAQ-based answer displays the exact `## ` section title it came from. | Ask *"When does the library open?"*. Does the reply show `Library timings` as the source? | ☐ Yes / ☐ No |
| **REQ-4** | **Unknown fallback:** If a question is not covered by the FAQ, the app shows an unknown-state message (`.reply.unknown`) telling the student to contact the college office. | Ask an uncovered question like *"What is the canteen menu?"* **[Assumed example]**. Does it say the answer is not in the FAQ and direct the student to the office without guessing? | ☐ Yes / ☐ No |
| **REQ-5** | **Fast response:** A student gets an answer or fallback message in under 10 seconds. | Submit 5 normal questions one by one and time each **[Assumed test count]**. Does every reply appear in under 10 seconds? | ☐ Yes / ☐ No |
| **REQ-6** | **Safe errors and privacy:** Missing keys or API errors show a friendly error message (`.reply.error`) without crashing, exposing secrets, or storing personal data. | Submit a question with a missing/invalid `GEMINI_API_KEY` **[Assumed test setup]**. Does the page show a friendly error with no traceback or key shown, and are secrets kept in `.env` with `"store": False` sent to Gemini? | ☐ Yes / ☐ No |

*(For the current repo state, `REQ-1` is the main part already present; `REQ-2`–`REQ-6` still need `faq_reader.py` and the AI call wired into [app.py](../app.py).)*

## User Stories

1. **US-1 (Student — quick answer):** As a student, I want to type a college question on a simple web page and get a short answer from the approved FAQ in under 10 seconds, so I do not have to walk to the office.
2. **US-2 (Student — trust & honesty):** As a student, I want to see which FAQ section the answer came from—or be told to contact the office when it is not covered—so I can trust that no rule was made up.
3. **US-3 (Office staff — fewer repeats):** As a college office staff member, I want routine questions answered from approved FAQ text before students visit, so I spend less time answering the same questions every day.

## Assumptions
- **Approved intent source:** Used [intent.md](intent.md) and treated it as approved even though `Approved by:` / `Date:` are blank.
- **No separate staff screen:** `US-3` assumes office staff benefit indirectly through fewer repeated visits; there is no admin UI or login in this version.
- **Sample test details:** [intent.md](intent.md) does not specify an off-topic example, the number of timing trials, or how to simulate an API failure, so *"What is the canteen menu?"* (`REQ-4`), **5** sequential timed runs on a working internet connection (`REQ-5`), and testing with a missing/invalid `GEMINI_API_KEY` (`REQ-6`) were assumed.
- **Gemini as default provider:** `REQ-6` references `"store": False` based on [ask_gemini.py](../ask_gemini.py); if [ask_other.py](../ask_other.py) is used instead, check that provider's data-storage policy separately.
- **Blank submissions:** Not added as a separate requirement since [intent.md](intent.md) does not mention input validation rules.
