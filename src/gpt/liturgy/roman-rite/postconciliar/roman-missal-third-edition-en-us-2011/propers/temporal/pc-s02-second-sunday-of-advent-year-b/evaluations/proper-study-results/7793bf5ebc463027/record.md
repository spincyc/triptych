# Actual engine results

Workflow `proper-study`, version 20, digest `81d5ea24d5b46f918fcf703ca2c7f13dd9b7154fa34b674219fac23785449f64`.
Run `7793bf5ebc463027`; seed commit `41b1e98c319386a25321c4d85e67d59d817aacd6`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-pc-s02-b-advent-2026-12-06/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `d15ab2c59039d3d866cde25e88e009dd03e075acb22e518ced0de42e5522dfd4` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `97aa55c7ea0467f8be949b85629c158745fe8ad521ccf604031ba8fac33871ca` | `ded86b6b64ba26a571c08024e59ebbf8c0a29f16c463f105bd1a455a6121a098` |
| research | 0 | PASS | `4a966cfc85e5f4e4b75deb0ff3ffb56e3e3da9f69320d64c50553d6951f5181f` | `e0525754062aea5859fa9c857dfb9808c94b17dc6f776c931ea45a53f108edee` |
| source-registration | 0 | PASS | `58a6bb68fc03342b64c56ea0df739f862e900514c31bf6464d80f287d2ea5953` | `a71ff4e3773307abe589b7a2ba9d681c7b6522ad4d9ccc16903230b40ebcc010` |
| research-preflight | 0 | PASS | `eb5067a7a47449601589a3bc1e0a1bdaa6df9af0982ff2f8ecdbd604032b6416` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `1051c3df9dd44b4678dbbe8d22f92d90d14866efdfba8cf43783784edea21266` | `01090817fddb97c9783707120193a3d84ee9e9d95fa7fb2963030d06bb5dfe8c` |
| research | 1 | PASS | `dc275ae2b8c7e8d7892e575f93ffcc2c76755457a4c25c680e4ef86794513349` | `342fa9381b310d83d4a60a8f500ecc033e6893481662e2af6f5f711eea1b8f85` |
| source-registration | 1 | PASS | `cd9d5fc6579d9d84b1c72ac2c13871c92fde1e46b0f3d4b1a48c401aa2a4cb27` | `b5fa721fd78df7b8f5a59bbc552a38d4b5cebf738cf626b8a8d1eb5460c23ee3` |
| research-preflight | 1 | PASS | `0fb4c54ee375146ca74b6ef2e8a2d5bed92ed24387b36120518b9ac3bcfcef3c` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | PASS | `ac0f7dd4561de02db2a7fd6c79051b20f6637671964dd3b1dc52b2eaf068f296` | `c0272452d4f97c53b8c6f502ae4aa9041d38543ab7e6462a9317021f86d5d09f` |
| author-study | 0 | PASS | `e0ce66db112980f7c86b8ad41f993fb2a291be495165dadc7c8c15804461d97d` | `1605b3728e415196f3174924b3ec0dc22675071a027d4b4447c75ab1705647c5` |
| study-preflight | 0 | PASS | `7f4ca38888cf221f463b18b844eae71b9907e0b4e20b6b4a64709ff09fd3486c` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | CHANGES_REQUIRED | `3853cfc4a8d3d6fa2b0ff51795e25d680f5bd48886096385287b97b78a3e7c52` | `fe0e75abcc6b9b3df67245eb03026aafbd8f9652f026e90186b3b105ef462ed2` |
| author-study | 1 | PASS | `00f1f1874b7ad526a9b787183a7f4cb688a194c866f423fee31491db0a111709` | `3b53f460a233d619d9949b9cfdd150b365d1dd797b1d3ca3e88daf3d1d3e3276` |
| study-preflight | 1 | PASS | `48044b91306932185ffbe2754245d184687bb9769a4ab7d8c0583f19bc6ed5bf` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 1 | CHANGES_REQUIRED | `888c92e27491e0ba53e3d9e4d03c317d0292b761246bb48058635775e622d0e3` | `e8d1e3b6b03d300525b3815922b662098f50c1e8092f0dfd15149c5fd6ac09d8` |
| author-study | 2 | PASS | `3a96dd57731e68da8b8adaa590e15001739d95babea7d895068713e5a2aefe3d` | `40c05943ae66174c0de3530f9c7f7d6c70667bc89a4ba80c9fff265a1be1e2df` |
| study-preflight | 2 | PASS | `35116916f83323d4d278d305ea1c9b8bf6e5a2114d72e91a2eff69076905d4fe` | `fa1f37edf322caf9a8086d37c76932f39c21fd61b9e8cb561d319d286391c9bd` |
| study-review | 2 | PASS | `467e7671100495d17493605390016a298bba553c8b0e89e16396d076a0e0b99e` | `aaf97cb10f0e2720b2d5f52a56f41fe782e8430fd96e16c80e26d83ebbe79c99` |
| derive-synthesis | 0 | PASS | `6604de85f9aae2794ee3b974aa7dc66aa14d9dd19cd468b03856a0690ddb88c4` | `e1684b0a69d07bf826470e1e8da797828a710ebcb9f05e70dfa1f152e7106369` |
| synthesis-preflight | 0 | PASS | `d78914336367127c62110f9ace9f79857e00e77925ec8ff8adb6602db9eddb5b` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | CHANGES_REQUIRED | `f442c80dcd99b1c94df235afa9b9a01d0d7b0a8490c37a2f920a682e1434acf6` | `27ca3662ee7169fbc6756f558cf1f3ee7c91df3f6a631b0509f5c48493fed5ad` |
| research | 2 | PASS | `c238c578a4f3ccfeafe5f3240ca031df10f44b43245d54c5e20780004ccec76f` | `d85ea87efd1a61d9a190505dcf2e3dc3b182f63966c916ec75134ca433f4ac2e` |
| source-registration | 2 | PASS | `a6d825e472dafbdd4fa06cae9ac63c844aae8a8a76dc17653efd1da847b52afe` | `ca57d887f8814453073cf2e0e11415bffbaecdca7bb4a3e2f9b41bf61e5b3745` |
| research-preflight | 2 | PASS | `ba3535b8a82793fb280ba4a1cd036ef771a56adc2035330789c03863ca36d3e9` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 2 | PASS | `9a9afff72cf29566c35d0156e5ad12d9dc8e913f08b227b25348e407a78b4534` | `3b1c1e85dd65347877eceafc7d7152b674139c7816b7f17c7f27cd27b7ad7ee2` |
| author-study | 3 | PASS | `32442705a0a796a0d51da476aec0e001adc258c69f20dfe48806fbd5bf3eab03` | `83c0ae4d0d62e84c1b1c7eb3ce3a50df05d892a9188aa9f4223f3860e82131c9` |
| study-preflight | 3 | PASS | `979c842ce3c17e3a54192ce9ffaac7cc126a9640abbc6c7eac581c877f20fc59` | `d2e347b6068fe56c569ec03f02e85d8a024348a190dcc3b30b097603c418c8b8` |
| study-review | 3 | PASS | `498251f8b4c77e7b0cd543d35af1ed5e34ef2ec150e5509d7c14bc70e5c667e4` | `7d393d40ddcfe6881f3370aff403005fd1bc3cb8b512601acae99c9f6e8147ae` |
| derive-synthesis | 1 | PASS | `920f9f49423f7c94c4ec4333426591c79d99cda6b37bd2684751fb42a25e5d09` | `bb054716099767413140f24b551de029c39920eb9a95c198e9bb2c71d51556a7` |
| synthesis-preflight | 1 | PASS | `cb7f70c41460155fde6b7a9100a1e6e93bbf0746b4e32beef67af41f36cb99e0` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | CHANGES_REQUIRED | `254b6d6cde9c0bcff878a609707687c6167303f805c4cfc96abc9d9f2d04a7bd` | `4795aa08ea27d09b970cd9a8f0cc01a13992246b63794af3e720a7e5461a0bb5` |
| derive-synthesis | 2 | PASS | `511571e8a83837788cc04962cc7a60c62f9036f32c5093a6b9115a21e6756692` | `2f613c7a9d893e8eb25701eeb546a9d75d2fb461d9c6caa55e0a6bbda8971870` |
| synthesis-preflight | 2 | PASS | `e918736c365261026c5d0d72a55995a993abca8b4d703a81edaa9ade5e03c48c` | `42a2ff6eb1fbf1e3588bd868fb35cdfcf87527144fff18ceffdfdb4cefa15e04` |
| synthesis-review | 2 | PASS | `258aa87c7a810e4e1966061b3aa3ccdd370001fcc33273601fd35f426c6ae5a7` | `8e22de664ddf7eef7feed85cbca6ef69e445bde4208632e58e8573ce30a96c33` |
| derive-homily | 0 | PASS | `aec24cf0c9f22efe77d31b421ca53d78c8b4e7ef40f24aa88a9e3dd7cd8ad63e` | `6d4dfce403f3875a4ebb788f93752d24400ff6b76adc91508dadee6b2a360605` |
| homily-preflight | 0 | PASS | `9d657e89f042d680b72ef0143ecce495fc9e3586084eb12280550660c2ceecc7` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `4f064bb8c520cef5a49be0dbaf6b0c576f5d42f25db9e7dc1e216f9d8abc38d1` | `e469b7c8c4ff850fd55de1e6e981c7ae86209811a2b334ea2ad7da2cbed92e27` |
| build-artifacts | 0 | PASS | `e76e3f62c91db0ae3920b7bb3b30ca2d4111fbbf83aab2ea3651a9aba77d038b` | `0550254f12020a004a3772823a2a652b0786b8b3a80247075b1ddacf6b95c17b` |
| artifact-gates | 0 | PASS | `68f3568ddb57ddd3aabf01a1430722184ea57c6cd6bf0f34d4350ae38eb2202f` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `156bbdcc36f65406ca257b9abdb2350a314a5db47ce30a163fc7cd6318652232` | `4633f1140a863c58afacf8f26773e61063b72b227f683d6b2612046c45b8255d` |
| web-review | 0 | PASS | `3940d18941b0184c50e0f5361829cd3979f4f85a3ce19c90a2891617654fe3cf` | `daaf13346eca89d8fbdef62d30dd351793ba21b9d3f0b6ee7ffcd1a948ddf67f` |
| install-publication | 0 | PASS | `3ea2764c0c0f5596cde7e0b7613ae7ede2be2598a01d490ec28d65c5184ee02b` | `60458bcd0b22a6cf833754ae3e2fe7c49b469e781af08f10dc7e87408e2781f7` |
| publication-gates | 0 | PASS | `33a469eae7330a2c2c7d875e23b54fabb61b94031ae14ad9789df5a8b74ec7d7` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` |

The run recorded 44 results over 44 packets, all of which are preserved verbatim under `packets/`.

`interventions/` holds the 3 manual interventions this run recorded. They are unencoded workflow debt, not acceptances.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
