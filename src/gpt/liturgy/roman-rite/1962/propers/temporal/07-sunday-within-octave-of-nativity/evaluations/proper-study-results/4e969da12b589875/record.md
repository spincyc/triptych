# Actual engine results

Workflow `proper-study`, version 22, digest `26fd63bbfbd4cb9d8f7edf329c000acd8b22a3e6ba13dcfaada20fc5b7349a74`.
Run `4e969da12b589875`; seed commit `3a022c7c902f36c6c2fc9e39e1db6d8cfd3c9c10`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-sunday-propers-2026-12-20/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `296f7ae3683fabc994fa4f985944d1b8c6c16135dc3599d57a7c28ad25a10910` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `ce5107f7d8b9b3149540a41131be0f7fc2d94e6fd30909e4d6832e48faa1ecfd` | `a0103ffc96d054e16c2efa8f3de952765ff6717d1a0356ac50d15464538be54e` |
| research | 0 | PASS | `d526a17e39a71dc09cea41559a3145ec5cfa6a0797f4410b69369d7cd42fa30c` | `4a5118ff0a95bab8c7a550e40e641c1808a118ef303f8d39ef92d43d72a1dd7b` |
| source-registration | 0 | PASS | `29a4fbe54f32c582f15d9fdc00d1dce6eec87f396c9a0e72f9285ce2c9dbf1ba` | `0c1d9e737f98338834c06e3a0200052dc452b63cebae45c4309807ed5c8525fe` |
| research-preflight | 0 | PASS | `5a6f7cbd0321c13a9dfd3807ae1329c3f6df9ce428fa014f116339bf1397352c` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `b68d0535597dc134fbf142b2f52733bc411a9bcc23f3fadd301a750344981e6c` | `b7cd593aeacb002ce1595b38a2c1a8b4f8b0cd62f65f9be8d55168342ee5663a` |
| research | 1 | PASS | `ef84ef6c7f79669f6df58f3c1516614e7f9f5bf6190a136a10372dadc2b7cb1d` | `270e360aa25ad4cd1c6422c3e4919b29d209bc0eac447ba04c528261644cfb67` |
| source-registration | 1 | PASS | `c04e2d1d00dd4aba500e45583736d78e5aa56108448fb199d028cbbf4d84008f` | `776595ec064eebc011c3fdb200de07f08876738a333a12a36f48d6b65d32e794` |
| research-preflight | 1 | PASS | `77dc87cb4e7665b902b89fd27a98a79ba24a7c69f37fa9165504604bed6311a5` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | PASS | `eea994c922c727c07826572ab4a0598c8340323602ad94473d81abe7470bd61f` | `2d9d140ecdfcb41de1a579b10c6958e02585840078fb795cf2e3f7ceca15ed26` |
| author-study | 0 | PASS | `cf37d6d266dacf866143e341cf2e520a9f7d81b49e2f7d3e2ebc11789c2920c8` | `0a82197cd314e40ddbc788628aae53f36ccc954fcabdb90f138b7d4d4e637bae` |
| study-preflight | 0 | PASS | `00cacb5a1f5f646d9ce9fef6ee97a99efa89d3e8332f499f62c3aab0cb3f3df7` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | CHANGES_REQUIRED | `bd08ef76d69772a3b6573150fb6a686485a0b634d3fc397faea93b1691b09714` | `a3d595852cff19fe6dd8b2ae463c11b79e8cec31bb8095a8631cc6cfeb0895c1` |
| research | 2 | PASS | `2bede3c49484295eeea7934bd79a150b0810c5514ba66f3d8f35def92b49a400` | `77d93959e24528c32b4ba95b7a01163ba14061f423f4ca50c13fdf174a3e6026` |
| source-registration | 2 | PASS | `5af68f5113213f50b0a91d7bd3e681ff7f1e9d33ca2dc605f9dc1509c903b82d` | `06ae122a76768655c4f32ab8c78dd5892fc0e3c2ec2c530d610e5ef496dc4101` |
| research-preflight | 2 | PASS | `a6a9e3afa2396988716c995185fad86b11a84dd8004807925b8710a38fdc2ef5` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 2 | PASS | `8247e8eb5341bdfc8b52daf2c2723131a8b3cc4251cc85b955218affee308b88` | `1b9fc2e1998710d366e545f8c5a9cd671ee3a950ec522cb57bf84d3659a0e72e` |
| author-study | 1 | PASS | `e4c030ddd4c61b0f365ed994476e2e1f4ada377372f0325a11578f39bc2bcb77` | `8e71c7cc2fb2d5b07c7561c2c9bc63699d0a842894206153a5a44ae7292d3bef` |
| study-preflight | 1 | PASS | `6a0de3c5942dcbac8926ae3510b2f9682e4afba8c858243d93f0b0aa4204bfda` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 1 | PASS | `7417df0d0481abaff4b6990b5007e294edd958e3f83922c0e70aae4dd44a3686` | `61f97ddab9a85229a52711f55a74f2dcea9459b0d29189f745e237edabedc202` |
| derive-synthesis | 0 | PASS | `f1b202d106240096bab508e30084cb26cb0fb501d145ab5c0fceca599a5842aa` | `22bceceb564c1f3d9c9a9bae552e3984471514040cc7a3846f50ccc96278feb1` |
| synthesis-preflight | 0 | PASS | `cb4154a55ef16d62684fde62fec9af0f391ff30d3b3c2ec000272ef66992948c` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | PASS | `85d4fd6c53eb5629fb478fb352bda536163074ea69850039913292007c2490b0` | `5dbdee49bc9e159d35fe405d193bf7612b3afcf467e780b898251810d1c803e0` |
| derive-homily | 0 | PASS | `9ad02dd9d2582a54558b7cf3f3b32e1d384b4b92c871e5d69e61775e2d6ec83d` | `f9593b40710dc0ce0b4b86b487c409dc3afbe9cb26a1d95f3a1de02e456bcd8c` |
| homily-preflight | 0 | PASS | `7cf1b5c154bf322a2184fced8bcf8ed690646e6cf09fdb96901ccfff7ac4f7d2` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `07dcd3475dce3111ef2b2edce4a2ddc2f259a8e87da7276b41de8305b6fc3053` | `d3d134cb421ad5f4c5a4d5a200ddcda9d673c3b4ab9de18a5074c973431dc890` |
| build-artifacts | 0 | PASS | `25d0140ae569434999fc653c2db4b449e5756b172e477a1d21e5f5754fb75678` | `207b05a715be53dfe3f988acdd05a89b17f8603091f7e3cdd40071b4160e3a42` |
| artifact-gates | 0 | PASS | `e219d0cb2c8187ec8b7088bd052ee90b6b8dec6acb4cd536bce0fa53a277f9d5` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `c313dfe6d550a75f36994fc1f38c074ad5c8b8df078aa27ceb25003ade45b6ab` | `68b10dda24f7e595b6a18439e449f077181b942a32c37e85be078922fb03f187` |
| web-review | 0 | PASS | `28f01f0d225c5f64177eb052e5a253a9a7c90c91a304272991127fb88eee12ae` | `9b53e3d68e0fd464987919d0c84a14a9b7f1ab7beb8e43635801ab858ca4b8a3` |
| install-publication | 0 | PASS | `710be5220072565c021803100bea6041c8eeb04988ff82d0e735e84a807b1cb1` | `3b983b84093cd19b2124479c69c6606a110ea7b0b6b340b7668497c0b8431b0e` |
| publication-gates | 0 | PASS | `2a98d7b2cb1f2fe9ce3aeeb859dae5d989cbb3278594d480fc8f6e07ffc62915` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` |

The run recorded 32 results over 32 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
