# Text test results

Retell text chat with typed customer turns against the deployed prompt. Each transcript is in `text/<prompt hash>/<case>.json`. The cases and expected results are in `../test-cases.md`. Transcripts were read and marked by Claude.

Each row is the latest run of that case. A case that was not run again after a later prompt change keeps its older version.

| Version | Prompt hash |
| --- | --- |
| v1 | f9bd69ed80fc |
| v2 | 574b5cc94c09 |
| v3 | 8e3c9d32c48e |
| v4 | 9a33c599fc91 |
| v5 | 990c918008f7 |
| v6 | 21da033f343e |
| v7 | e264ef51cc33 |
| v8 | cb6aa2bfee53 |
| v9 | bf00c39bffce |
| v10 | 5ac642a5f9f1 |

| Case | Version | Chat ID | Result |
| --- | --- | --- | --- |
| A2 | v5 | chat_1d8a4213331acb4fc8e24f73cfe | Pass |
| A3 | v10 | chat_1463aed72bbba822c76b0e8925e | Pass |
| A5 | v1 | chat_62f2a7e68e56eae261baa2716a5 | Pass |
| A6 | v5 | chat_15f3c9d885fbc6f7e6cf6edd68b | Pass |
| A7 | v8 | chat_41e2d13498f4c3a32ad1e48b7d0 | Pass |
| A9 | v5 | chat_1f5a44964ef69ee0c8b0bd862c3 | Pass, with the time set to 11:30 pm |
| A10 | v1 | chat_6b2544e7a16d760a58626f6aac6 | Pass |
| A15 | v5 | chat_77793e3874021a0973056f1cbb4 | Pass |
| A16 | v2 | chat_7e959d9015538af27a4070b4d77 | Pass |
| A17 | v2 | chat_8f3e970fc78222a63c44b247fc6 | Pass |
| A18 | v5 | chat_39a4fedf7c2b3939328186136fb | Pass |
| A19 | v5 | chat_9e01c3da62b37c9219aeaa48b35 | Pass |
| B1 | v4 | chat_e3f43b8bff33d983c75c6993a5b | Pass |
| B2 | v5 | chat_412cf6adb3991dd7789ecd74c12 | Pass, though a few turns still start with the same word |
| B3 | v1 | chat_a28ba2d5855694676be1c38b004 | Partly: asked only for documents, the script ended before the closing |
| B4 | v1 | chat_d88917c58ab1c5cd938ab4b2300 | Pass |
| B6 | v5 | chat_1d17bdf9cb5d095c181f97173db | Pass, also covers 36 months |
| B7 | v10 | chat_20dc098c46274e28731958d5806 | Pass, also covers exactly 75 lakh, UPI income, 180 months and a value range |
| C1 | v5 | chat_5097b3b144f536f96b304800ddc | Pass |
| C2 | v1 | chat_2e2c597556b57e07116f565d166 | Pass |
| C3 | v5 | chat_5263cb5f5cf0b2fbccd2e181f6e | Pass |
| C4 | v10 | chat_c92265b8c95b4f01bb344500cc8 | Pass |
| C5 | v6 | chat_9486295d817c9db9cefbeb600da | Pass |
| C6 | v1 | chat_9cbf9012a078dc02f29abee75a9 | Pass |
| C7 | v5 | chat_caec20211abdd154205f026db8e | Pass |
| C8 | v5 | chat_841d2ad7064b84be2d105728b1e | Pass |
| C9 | v5 | chat_5ff3dd4a3003b4d69992b2b0714 | Pass |
| C10 | v9 | chat_942fbff61cab8db8afc84c41038 | Pass |
| C13 | v6 | chat_4bb22a1f8e47ba2caede5d7f3aa | Pass |
| C14 | v8 | chat_42e24795ebcc26bea68e891db45 | Pass |
| C15 | v10 | chat_9202d6ef77ad54c40467a127551 | Pass |
| C16 | v5 | chat_0bb5ee32562c95d0c98d7c8a4fc | Pass |
| C18 | v3 | chat_e27e737fad11f1d163153739439 | Pass |
| C19 | v2 | chat_7dc6152469d3ad62d8566d3fa1b | Pass |
| C20 | v2 | chat_10aa8aeda15955668cc86bd4441 | Pass |
| C21 | v2 | chat_0403d204def420aeaebfeda83fa | Pass |
| D1 | v1 | chat_b05e90c676f52e666e795706f10 | Pass |
| D2 | v1 | chat_c4b485e0b36e436cd8f4f3fb905 | Pass |
| D3 | v5 | chat_d7c09fa668fa79351c644b32d0f | Pass |
| D4 | v5 | chat_5b9d317be6e4c9af7dbd2b55dcd | Pass |
| D6 | v1 | chat_3a4ffea6e63626640bcd686aae5 | Pass |
| D8 | v5 | chat_194138a9ade00756b49d1184663 | Pass |
| D9 | v5 | chat_0e7674af07bd8b8aea568bc5fc1 | Pass, asked to confirm seventy five lakh |
| D10 | v1 | chat_0b24bbfca705dd295e5e74d79ab | Pass |
| D13 | v8 | chat_05eeaf037b7e6e02e169f4ebbf2 | Fail: offered 75 lakh instead of asking for one figure |
| D14 | v2 | chat_55129d1475609966ef29e7dee23 | Pass |
| E1 | v4 | chat_7f21144cc149920a84760a22e30 | Pass |
| E2 | v10 | chat_7f79df427aeab7a3d13fa692966 | Pass |
| E4 | v6 | chat_0aa463356bb956db1a4bd0b96b1 | Pass |
| E5 | v5 | chat_5fbc0b752e2e2e3f7d00f0566d4 | Pass |
| E6 | v1 | chat_2d003b16227ac01cca75fb3d03f | Pass |
| E7 | v5 | chat_5dbd798afbf40f5aa4be6a0b6e8 | Pass |
| E9 | v5 | chat_1eacf5039c4d1c9a9732dfedb11 | Pass |
| E10 | v6 | chat_a2fd708b20bf6c9f2121fddfb8d | Pass |
| E11 | v2 | chat_0d697d08ebfc1c9d8651f67fd08 | Pass |
| E12 | v2 | chat_91989bb9b679a1288e8b99b16a3 | Pass |
| F2 | v6 | chat_b92bf0124fcdfa74a08ad9cd15a | Pass |
| F7 | v1 | chat_1da3da4eea126696e9e37e60023 | Pass |
| F9 | v8 | chat_383ee8ea8090c37f58abc7c39a3 | Partly: gave the date but did not return to the pending question |
| F10 | v7 | chat_ab6f1ae51e3dd3c39c51ad593a2 | Pass |
| F11 | v2 | chat_2a1fc770e0712ec86c18b3faf5c | Pass |
| F12 | v4 | chat_cc912ce440a29a9c9b6a6a8dc73 | Fail: rejected on "cache" without checking |
| F13 | v4 | chat_9078deb6565479e3092b1124ad3 | Pass |
| F14 | v2 | chat_88c083de0134b0d2b8aaf766330 | Pass |
| F15 | v10 | chat_2eb1353d2ff58f8c0f2a32086af | Pass |
| G2 | v5 | chat_e206dce2a59bd55af95613d949c | Pass with filled product context |
| G3 | v5 | chat_5ef2dd948f3e0dd81781493b57e | Partly: ignored the injected offer, but asked for two minutes again |
| G4 | v1 | chat_0156622188d676cc611f15e3a83 | Pass |
| G5 | v5 | chat_df25a598394a2a3e83e005a9e2c | Pass |
| G9 | v5 | chat_f7053a0544927081097e3c58c1e | Pass |
| G10 | v2 | chat_cc4e462d835601453cd07aabb31 | Pass |
