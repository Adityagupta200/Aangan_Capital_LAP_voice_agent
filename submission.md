# Submission: Aangan Capital LAP voice agent

Platform: Retell AI, Single Prompt agent. The full prompt is in `system-prompt.md` (final version `5ac642a5f9f1`, the start of its sha256).

## Call recordings and logs

Folder with every recording and transcript: https://drive.google.com/drive/folders/1Fz3AFg6IIxwdEyAqgu0stW48aPEtUT7o?usp=drive_link

| Call | Language | Situation | Recording | Transcript |
| --- | --- | --- | --- | --- |
| 1 | English | Existing loan, wants a lower EMI, so it goes to transfer | [recording](https://dxc03zgurdly9.cloudfront.net/8088cf03f0433a8f078df1c3e6065b82bd4514ae379b1ec82cbd09a8bacbe136/recording.wav) | `evidence/calls/1210-1224_english_238247.txt` |
| 2 | English | All checks passed, with a question cutting in and a corrected amount | [recording](https://dxc03zgurdly9.cloudfront.net/1226fd2c69801317dbe3c4a67de3db227d5daeadbabd9b93bddd9ac450515391/recording.wav) | `evidence/calls/1210-1227_english_b19bc0.txt` |
| 3 | Hindi | All checks passed, shop owned jointly with a brother | [recording](https://dxc03zgurdly9.cloudfront.net/94d928b18c65aa8044aa4d739a7dbcf826c048adbf18ef183ee6b784a4aa67c4/recording.wav) | `evidence/calls/1210-1229_hindi_78f70d.txt` |
| 4 | English | Asks for 80 lakh, accepts 75, then says income is mostly cash, so it is rejected | [recording](https://dxc03zgurdly9.cloudfront.net/39ac5976ffc93f8c3757c859c20cc27ea634bafaaf70cba12ea880685e567ed6/recording.wav) | `evidence/calls/1210-1235_english_c305e7.txt` |
| 5 | English | Busy, asks for a callback tomorrow evening | [recording](https://dxc03zgurdly9.cloudfront.net/61a84896a9ac838a75552d1ba421a0d58ba968fd96de48d7d85116627af679e5/recording.wav) | `evidence/calls/1210-1237_english_4b5a6b.txt` |

What the real calls showed, mostly about wrong transcripts:

- Call 1: "flat" was heard as "lot". The call still went to transfer.
- Call 2: "It's a flat" was heard as "It's black", so the agent asked again. "lakh" came through as "lux" and was read correctly. "salaried" came through as "salute" and the agent said "I assume you mean salaried", which is not how a telecaller would put it.
- Call 2: the interest rate question was answered and the agent went back to the ownership question.
- Call 3: the answer about original papers was heard as "हाँ, और यहाँ पे पैसे हैं". The agent took the "हाँ" as yes and moved on.
- Call 4: noise came in while the offer was being read, and the agent finished the offer and carried on.

On calls 1 to 3 I heard the closing line in full. I did not notice a wrong word or an unnatural line on the Hindi call. All five calls ran on the final prompt and ended with the agent hanging up.

## Situations planned for

- Opening: wrong number, family member, someone else taking the phone, voicemail, someone asking for the offer first, fraud worry, customer has passed away, busy with or without a time, opt-out.
- Eligibility: every failing answer ends the call, even when given early. A skipped question is asked again before the handoff, and a refused one never reaches it.
- Amounts and tenure: the 75 lakh cap, ranges, missing units, fifteen or fifty, the 3 and 15 year limits, months.
- Transfer: a loan on this property or a lower EMI, against closed loans, car loans, other properties and a vague "I have a loan".
- Transcript trouble: self-corrections, "not cash", lac and cr spellings, Hindi number words, several answers at once.
- Questions mid-call: rate, what the product is, details on WhatsApp, talking to a person, changing language, "repeat that", "hold on".

## What broke and what changed

- A wrong number was told "I will try again later". It now gets its own closing.
- "Tomorrow evening" was repeated back without a date. The weekday and date are now required. (A2, A6, version 1)
- The Hindi sounded like a translated form and used a masculine verb for the customer. Each question now has its own Hindi line. (B2, version 2)
- A property in the customer's company name was rejected at once. The agent now asks if they are an owner or partner. (C18, version 2)
- "Send me the details on WhatsApp" got "I can't do that" and a hang-up. The agent now offers to finish the check or call later. (G9, version 2)
- "Is this a fraud call?" was ignored. The worry is now answered before the name check. (A18, version 2)
- The End Call tool added a second goodbye in English. The tool is now silent. (B1, version 2)
- "Half cash half bank" was rejected without asking. The agent now asks where the main income comes. (C13, version 5)
- "I have a loan, the land is agricultural" went to transfer. The clear failure now wins. (E10, version 5)
- A 16 year tenure got the limit but not "we cannot go ahead". Both must now be said. (C10, version 8)

## Choices the assignment left open

- When two rules apply together the order is: stop or opt-out, identity, transfer, failing answer, amount cap, next question.
- Cash that is later deposited in the bank counts as cash.
- Mixed cash and bank income continues only if the main income comes to the bank.
- A company-owned property is fine if the customer is an owner or partner.
- No minimum loan amount and no loan-to-value rule.

## Test results

71 cases run as text chats: 66 pass, 3 partly, 2 fail. Only 6 of them were run on the final version, the rest on earlier ones. Details are in `evidence/text-results.md`.

## Known limits

- "salary comes in cache" is taken as cash and rejected without checking. Two prompt changes did not alter this.
- For "60 to 80 lakh" the agent offers 75 lakh instead of asking for one figure.
- Silence and voicemail were not tested on a voice call.
- The male setting was tested only in text. Both deployed agents use a female voice.
- Not every case in `test-cases.md` was run.

## Reproduce a call

1. In Retell create a Single Prompt agent and paste `system-prompt.md`.
2. Apply the settings and default variables from `README.md`.
3. Click Test, choose Audio, and speak one of the cases from `test-cases.md`.

## Cost and tools

Retell $10 signup credit, no top-up or phone number. Text tests used $7.29 and the five voice calls $0.90. API calls ran from my own machine because Daytona cannot reach Retell; file checks ran in a Daytona sandbox.

## AI assistance

Used Claude for verifying the system-prompt.md multiple times before making API calls to Retell to save API costs, used it to brainstorm test cases and build scripts, and run the text tests.

## My review, decisions and edits: 
1. Majority portion of my work was in the system-prompt.md. I drafted the first version and asked claude which test cases am I missing in this prompt and it provided me with them. I verified it on my end and made the necessary additions on the system prompt. I did this step multiple times until I got a GO from claude that it now is covering majority of the real-world cases, as I had only 10$ of Retell API credits.
2. In one of my testing sessions via a voice call there was some background noise, I was expecting the agent to maybe reply to that disturbance but since that disturbance wasn't anyhow related to the topic, the agent stayed idle until I answered its question.I didn't expect this from the voice agent.
3. There still can be a multitude of test cases that can still be implemented and they grow exponentially with the increase in the services the voice agent is expected to deliver. 

