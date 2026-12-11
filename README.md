# Aangan Capital LAP voice agent

A Retell AI voice agent that calls an existing customer (a fictional one, for this demo) about a Loan Against Property offer of up to 75 lakh and runs the 7-point eligibility check.

All the conversation logic is in one file, `system-prompt.md`. It is pasted into Retell as it is.

## Files

| File | What it is |
| --- | --- |
| `system-prompt.md` | The prompt that is deployed |
| `test-cases.md` | Test cases, each with the expected result written before it was run |
| `submission.md` | Call links, what was tested, what broke and what changed |
| `evidence/` | Text chat logs (one folder per prompt version) and call recordings |
| `scripts/` | Three small Python scripts and one API helper |

## Setup in Retell

1. Create a Single Prompt agent and paste `system-prompt.md` into the prompt box.
2. Model `tell-1` (Retell's default). Add the built-in End Call tool and turn off "speak during execution", otherwise the agent says goodbye twice.
3. Make one agent per language, because the language is known before the call starts.

| Setting | English agent | Hindi agent |
| --- | --- | --- |
| Language | English (India) `en-IN` | Hindi `hi-IN` |
| Voice | Saanvi (Inworld, Indian accent, female) | Saanvi (Inworld, female) |
| Default `language_to_speak` | English | Hindi |
| Timezone | Asia/Kolkata | Asia/Kolkata |
| Who speaks first | Agent | Agent |
| Data storage | Everything | Everything |
| Voicemail detection | Hang up | Hang up |
| Handbook presets | None | None |
| Contact memory | Off | Off |
| Silence reminders / hang up | 2 reminders, 90 s | 2 reminders, 90 s |
| Boosted keywords | Aangan, customer name, lakh, crore, EMI, salaried, self-employed, agricultural | same |

4. Set the default dynamic variables from the table below.
5. For a male agent, set `agent_name` and `agent_gender` and pick a male voice (Nikhil, Inworld).
6. Test with Test > Audio in the dashboard.

## Variables

| Name in the assignment | Where it comes from | Demo default |
| --- | --- | --- |
| `company_name` | dynamic variable | Aangan Capital |
| `customer_name` | dynamic variable | Rohan Mehta (fictional) |
| `agent_name` | dynamic variable | Riya |
| `agent_gender` | dynamic variable | female |
| `language_to_speak` | dynamic variable | English or Hindi, set per agent |
| `current_date`, `current_day`, `current_time` | Retell's `{{current_time_Asia/Kolkata}}`, which gives all three together. Retell has no separate date or day variable | filled by Retell |
| `additional_context_from_rag` | dynamic variable, plain text | `NONE` |
| `conversation_history`, `customer_utterance` | not variables, Retell keeps the live conversation itself | |

If a value is empty or missing, the prompt has a section that says what to do instead.

## Scripts

Put `RETELL_API_KEY` in `.env`, then run from this folder:

```
python3 scripts/setup_retell.py          # push the prompt and settings
python3 scripts/run_text_tests.py B1 C5  # run chosen test cases as text chats
python3 scripts/export_calls.py          # save recordings and transcripts of calls
```

`retell-ids.json` holds the agent and LLM ids of my workspace. For another workspace, create the English agent in the dashboard and put its `english_agent` and `llm` ids there.

The scripts only send HTTPS requests. They run on my own machine because the free Daytona sandbox cannot reach `api.retellai.com`.
