# Actual engine results

Workflow `proper-study`, version 26, digest `3b524a6d19df5980ca690bb96ab62b16063d814580590c05f30f0272caea733b`.
Run `e25d6bf25b38cfb4`; seed commit `06029438b229b8fe3cec36f0bbd16ac538381596`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-lent-to-palm-2027/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `dfcc32e475baada33826f0756328566551c6269d1117210669f9a0f742e1ba21` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `71efe3fa47ebd31c612af649db5ce103dd65fdb6c9c8e6758c58077bec0b36a8` | `a598202838906139ab0bbf8263622070f02c7e6529e56f2776d8ef9e200c3c17` |
| research | 0 | PASS | `7ce58337aaef116b39e37b70b05d65c0d6b4271f344912f69b2a08745c78c069` | `c66f90731b13489e3a19e26f23512472c0bf9c9965978b54d350f0733b8f670b` |
| source-registration | 0 | PASS | `d269888341547ce82ac3cbf0bc3fa40db5755e67773a3ed9beb14373204491aa` | `2207835a56a03d6caad408786f611601d5029904f99b5c48595650584b07f317` |
| research-preflight | 0 | PASS | `aa7a59735bd287ab1de957b15ee1553e91029ea4851c63b4debd02c37fe41e81` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `28224b70478c5c28cbe4170c040a65866a32ea6552ef30443a4db8b5250fdf6e` | `03c7f1bf7208283d2022a55dfaba4d62126144b42af654d49868896820c090fa` |
| research | 1 | PASS | `11d3c1b1b8e41015dab24d21317ed67c367da480dadfa8204aab6c35ec0b1a82` | `e1428894b95c16e5ba2f6a5861c4d3f14719aaf67d2e98b84180d037cf491f62` |
| source-registration | 1 | PASS | `2f95f1d2471819804518585576c1014ef1cbcffbd0f1b3e733c987e8fa625388` | `53f2db1fdb0b91678187e80339d07b2eb65507410f0c8860b4f4b863960f2217` |
| research-preflight | 1 | PASS | `805f4ec7c35da37aef541b9b98e8194f6ec241ddf208b84a902b949edc9a6ab0` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | PASS | `386d63da86bef1d9757772d63933b1fe3bab2e2d4e92df497b340f2070d06d1c` | `404216a9c59fa4279160440100a7e54315adb9adf05cda0c2f764de2098ab4b7` |
| author-study | 0 | PASS | `f1420b65abfa80cd9ac893d18271c287e514b8a17f11ad8292f7cf32c3327694` | `8b481123e2c9590881d5eba429096735acae6c5a24285060685ef1e2cce74aa3` |
| study-preflight | 0 | PASS | `ffdde5f44b3b35dad0126d84e25a7ef8e9ff89b7f2f97ab6c6c7923eddf7bbcc` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | CHANGES_REQUIRED | `c62e2446859a2fda6340fba9858cbec63882e7f576ed79e33c2f457f4c4e7b4b` | `6b7a5f35edd3b902ff8ffb071b4a363bb5757ba4d3f213d9ced1c3eb8930cbbc` |
| author-study | 1 | PASS | `549c4e3e9889355c39955d7b0ac66a003aac8598572ec80b3fdbd77fb5847142` | `1d9da98f46d21d4313155addff3f5636281131b4f3ea1610c3dee799d06eca94` |
| study-preflight | 1 | PASS | `c65ffaea82276be626f5c026bea4c1c7dff738804d011ddebc1c4bb643512a8c` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 1 | PASS | `f45b986fbe8d33b942e750e1d6657df36a89c8f4de1d8bda9f7f522186d55759` | `ed884c5f7a1c683328b70bda1273a52d8cc3d8be5395927c2b75e6ce5bb9dd29` |
| derive-synthesis | 0 | PASS | `e9d214f7177dc2999478faca1ca4568b27f5fa3c33519a8a9ff3d1ed5f573517` | `cdf22cfdade1e6c94e8b57c09252c58a0659d876c28d5f085af06565f13e3cc2` |
| synthesis-preflight | 0 | PASS | `1ea334f6bafefeaa86d2574ecd1f598f1e2f236cdb3d4893e535c6d476757cfd` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | CHANGES_REQUIRED | `4208e1f0e9b288fc48018f4374d348279cb406dc42d23126f9014d3148987ff5` | `ec860c5eba8c701d1072f5a13581dfb95f896c92c324ca909154e456630642b5` |
| derive-synthesis | 1 | PASS | `1f2493b8f0029ed2a3a29bb3b3aeb57753649bb778ab3db8ab1b9f4b49c59295` | `c1f77f5c27b28313be2370aec6107bbbe2b121c385e15655e7adc8318a35a22e` |
| synthesis-preflight | 1 | PASS | `d72564ed6e9cd245b7db4f058f7c18720beca3c2b6ef1c302f67012feb0a64a8` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | PASS | `618c90ee1be309425b00fd8fa3d47706204cc6bcf7a15ee16c6728bbd80476c3` | `65c3a3cd6d10056ebcf78ed470dcce621e4a6928cbc6b3735b11ccda99e20da4` |
| derive-homily | 0 | PASS | `b0ca111d8f75c01ef277eca5ea6d9cbf0b0c891f716a444907180a0e497b963c` | `1fa9aa71877dd2a4d36b03be340543af4870ebef5bebc8b53f3cf33b7e5cb1b7` |
| homily-preflight | 0 | PASS | `e7ba31db8580327208428151a30e30b31a662a8937e830a5c9265b72f29132ab` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `ea63075950af0f30b15d2cb54bd2218a8a23b4acd03bb5619d0028ce19056b6b` | `b780c81ed0080dfda5c5a3d351cc69d968c92e6667f19795c9d11dc4fd2e1f48` |
| build-artifacts | 0 | PASS | `fc1de78af16375bddd1741c4b5357f977d0283f33302b79cd19eacf00a8fcf2e` | `0cd3f7404f21365880c9c0d02424b92cdc29ddde1fa6c9462b908351b0cf24ad` |
| artifact-gates | 0 | PASS | `dcb2286006eb3ba62c21b32474c667c0e5ace71a98824267c390b1936d2a2db2` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `d3b901fae52c8c417a80c5451f2284dba26c512ef84eca2b2b9b989fd7e0c2ff` | `54cc0c9b5576992be853fe0a989d77fb7bb2ad7a61a85faa8932d828776d6a33` |
| web-review | 0 | PASS | `f58a9c7d709e49cb2c916c307d8cee7fdc88f284a8acdf2f7b213219cc1e92a7` | `0464e8b0b94f37d3781ff59374894fee95f6d9a28b06561f5206e732263bbefb` |
| install-publication | 0 | PASS | `2f54f043e26eb13fadfb462a12d23b9bbd1421afba2e1de47469334a381d982d` | `c0aed07a1e67d9ce68be39791ffecc2ddd7323d491c739cffd455783d0e203dc` |
| publication-gates | 0 | FAIL | `34d25010e6773054007a7bf6357df964d12b16289011d5bc1cfa14f229b9762b` | `4e7a8bf156989f310459984c34739e3023c9278e025a72615d7a6da4af0675cb` |
| research | 2 | PASS | `09d3ffbd4a05b3a03933ea643ecb5bafa8a8ad2bdb2aed640fe77545754400d8` | `5f39c6c8678d8644ac3ad961548ba5537975725372bbb28f168d5b08a7b0a2e6` |
| source-registration | 2 | PASS | `59540976dd2c1ef06adc19d2da5c132d2c97c7efc3397da36b99cd41e06f351e` | `1b76b8bc686bcf6cd2e03588d9f463c5a9bf7c567e349f0010566fc09a8d587c` |
| research-preflight | 2 | PASS | `e55fbbdc271a5665c929bc8105c226797cadf34437a4ab604ae39f7e48890987` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 2 | PASS | `f878e240f7a71d391441badc63574486dc92f3601ed3c85cc4de3af7de806a1d` | `70c4dfe5402f79a2f3349674d3bc7e704a0ce6d93355c133584517334be53537` |
| author-study | 2 | PASS | `502c73f8625902ace3bd7b4ef359c72aef280c49819d03e865dace442e47c8fa` | `c3e59ae5dbc7863c790f4a08f2267877317280e487298117a9c0a2dd368600ed` |
| study-preflight | 2 | PASS | `b7dd13cd3e720845d81749ab5457dd59d2061c04085dc63a04b65a8ae507d541` | `fa1f37edf322caf9a8086d37c76932f39c21fd61b9e8cb561d319d286391c9bd` |
| study-review | 2 | PASS | `f460dd9da4cbb8e7d5aeccf6f0a6d2e0d7861924154dc9954a67088dd6503b08` | `7312b338c08bbe8e26c202cdf5a4cce7c31ea113abaa7e694055f745c9d1406e` |
| derive-synthesis | 2 | PASS | `f876fe8df978f265d017d5df17b30254cb22a54f4c0d7ec50f3b11fe3c56e1cf` | `fe365cb66c0d88c2422f464a42e847ad4bbb58c5d88c0f01fbd1389f57766908` |
| synthesis-preflight | 2 | PASS | `9a2963b965220cbbf2e08fd51ee3448cf07d343a79cdf455f78f5dba53f839c1` | `42a2ff6eb1fbf1e3588bd868fb35cdfcf87527144fff18ceffdfdb4cefa15e04` |
| synthesis-review | 2 | PASS | `b542730cda007618dc970a216721ebaba124483d669222ce8e99cd279373939d` | `682107bc20ac20929f97d6b7d5650c7909f280acc865e586a90610cd28feb15f` |
| derive-homily | 1 | PASS | `52846879f003d79149a2e07f46bcd059393f4d518dc23518814f65959cea119a` | `eddd8353f3d4c5a61994e3148ce7e82b16874c329c45dcdb03056a6e549a049c` |
| homily-preflight | 1 | PASS | `7365510bacaae5a69dc9f2aa80d32efdf3322896897eae4428a6404f55ddb998` | `dd64e18d636bf105c5b251444195d128462ca7f80ffb809f123598fc42bea5de` |
| homily-review | 1 | PASS | `abe37f73a05d73ee79dda47301f3132379ce5dde2fefdb75c336a717db4de237` | `3dc400e428076ab9f6de8e4ee9af8708d6d32e1ad42b31dbea6555b506c4f567` |
| build-artifacts | 1 | PASS | `8c6fbce320e6865e35e5d72e1b070879da0a74af0fa6408db9461f4af7cf1fcc` | `a31e84f93e44276809846fec3225f7803661759dddd1bc37f377c6d2e524ae6a` |
| artifact-gates | 1 | PASS | `b177c14d1e2073e361f33fc450012375b937671ec04c6cc965d08f6fd687b91e` | `8d6a7c139b783c8489d67a5012f7cc8e3099b15e615f90603c523961611646cd` |
| generate-web | 1 | PASS | `ae583bb28d83a9a07b5c257cc8a9e8fc70f67366f11440a250c3d773ca2ea918` | `d57b9b75f3780c1ee1fa5c55950a0f037ad6fe079bf961d84dbcdd29df49c35f` |
| web-review | 1 | PASS | `5c800d5e44a0f43f77b1387b5efeb3dca20ee06a86a125a718a93d14a4d25444` | `4e38ea2991f133ba0a448af0349a1a64a9afed874c58712e94e84caff2754ae5` |
| install-publication | 1 | PASS | `91ba68c50cded38a2238494f28613512b3906824a1ea915ac0b19f5a8cd1d109` | `afe603f1cd57b3fa34cb6d25ab3dd9e620aeb23fb8c7fa83dde812f9cd154a9f` |
| publication-gates | 1 | PASS | `6bd9c1e2e89e12f4f78979cee3634ec285372c5301660a5940dc56dfbbc54329` | `ce997de4ddf26681d85bd5133ef4aaeabdfe30dc81dac9bde2a3d404c28d9717` |

The run recorded 50 results over 50 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
