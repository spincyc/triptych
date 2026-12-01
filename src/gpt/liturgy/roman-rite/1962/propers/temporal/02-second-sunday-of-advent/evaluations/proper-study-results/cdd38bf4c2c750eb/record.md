# Actual engine results

Workflow `proper-study`, version 20, digest `81d5ea24d5b46f918fcf703ca2c7f13dd9b7154fa34b674219fac23785449f64`.
Run `cdd38bf4c2c750eb`; seed commit `a24472a1320e01a8037a1f7dffdb558c53f7492f`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-1962-02-advent-2026-12-06/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `755e7a52a2277c08b53bc78d4c8bc030e6a1e997b0dcdef7b65fa42dfea67bf1` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `25cf5ccbb5b764cda1d6dbaf326d2c05544961c10ba40e7b476db1d49785fe9d` | `35ee6ea2290e1a429e994d7941e97c85a27b23d9f282543d36f82d0c5a84e7a3` |
| research | 0 | PASS | `0bebe7d0a8d2d9be0ef3a7deb8ae3ae58e0dac02a77e52d660ba54ea0b2dfa58` | `4663999b5555893c14e674e5e7899daa0f8b1cb9f8da0ca183a30e384e776f1e` |
| source-registration | 0 | PASS | `8acd373c02d8717e1d0dd4bd606ec10e2175b990e6417299819d953faa2382bf` | `4f3d0cf4b2df9f229d8d00fb62d21a43bd11baa03c394c363ea2b78aaa74eafd` |
| research-preflight | 0 | PASS | `17bc33a09845261a2f1bb4c51f8f447793972569de0d761825b8f96ce563f8e7` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `974074cc3b6e7bb55ff1aedafac3b9be181d46e7a02a0fccef61835562dadb39` | `6c4fc5313cfff15e4b6af9a8bdab791950224e504c566466e8eeb90678d8051b` |
| research | 1 | PASS | `346cdb6ed6aadefbd6d132b8a2a52c8af51edfebb084b35182b56cb048613bf6` | `e59ffe99cfc67afbc1330fc38cb4c80d7ad5b766b448203d0821a13378699a73` |
| source-registration | 1 | PASS | `b241af02556ce1dcab524515da834109535551c5030b608f7f4d43d8a07237bc` | `a240a17c17490c97d9ceddaac5113836b89f0b41a0050033de3d810926b003d5` |
| research-preflight | 1 | PASS | `16e7eed9d15318b592453929f488ee555ffce1aca5910ca266b70ce08198479d` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | CHANGES_REQUIRED | `40f9b4f60c0ebf15ac7c0b2cc23a995dafbc4a0aac64fb0e6ec3ea94a8aca3f2` | `4579827a5bc7b007d70e6c78a219775c0f524f401e7f6fb461286fbe423ec987` |
| research | 2 | PASS | `e01d17ef195985915acbe5283dcd1ca43b8352c3fa5332435b7acede9a2b4ed0` | `8c297b64a10c87e6919f7983f303c27aa4c40f44e727ca7e17c8a05517b86141` |
| source-registration | 2 | PASS | `ad6bd9357b7ce431dde3267e53e3f36e91f1244990f5fe481eef373684d1d599` | `719126d6fd222837e3d39fdcb83312d2068e37d8958b6c32d028530d909ce0e0` |
| research-preflight | 2 | PASS | `06ccbbdf973e7679845dad4f9b6f478ab9013e4a0535af8fe0258ae7c7c0393c` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 2 | PASS | `4ad535be9f54f95be362231ef6f516cda6883800de3e1e47221f06761e63af58` | `09ad5ba0fffdb4497e69addf0a7700e7e1410e6d2056e55b3d9f2a8fffbba8ef` |
| author-study | 0 | PASS | `c7bdd556ac2d89c5c559b50d0372c9fdf7622a4a43c1199106571bb9c6be8a82` | `1f7bda8e747fcbb7a162f2829a8cbe5a56e7e4d9e7d97e19917baadf809a618a` |
| study-preflight | 0 | PASS | `e33dc268cf4e977c12df3486d323af50e7630888f0544df747c093c2923de739` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | CHANGES_REQUIRED | `da5185fcffab635178ff34403b9e73b60d6322087dad88fe3849fa2fd16cff27` | `346c9b9ca540f3ebfb97223cce4e4d443a1c95b05ee34bf14fcb616ed2a2d26a` |
| author-study | 1 | PASS | `457f4530387195726ecd49e725a2d3d5823a07c576cb8df65fc6c05b67cc3c39` | `92de47618ef4fd95d843fcba294f4c1d9f7e9de2622d49819a76d5acd89d40ee` |
| study-preflight | 1 | PASS | `90af317a877f506e15bcbed74cdcd31b9bf3953d10e4e68f8407938710739756` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 1 | PASS | `7400e5e403b2c4fd4452cc7bf346482d3781036c0d13d9fe50767f99f5904395` | `b4f150ee9801db85a964559b5920678012d123b89a5d34b07423198ac01cadd9` |
| derive-synthesis | 0 | PASS | `b745fe5a66cdd5d67653fb58ea789f41f9d1357a99f4ca1f55c6b356ece11f82` | `f04fe627fdaa263108d3fa7b7966cf1d2f84001eb72eae82caaaebbb85a675e7` |
| synthesis-preflight | 0 | PASS | `e4a60467b2e28c9b7acca9a759016052c18ee26b4f31853d0080267d51b1eb4b` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | CHANGES_REQUIRED | `95f5656f2a6c22f759cd99412798908364893e24e2f59abfc81fb6cc26776bc2` | `fa74daa72054e377b706952a29b84a81cdc074809f2ca0bce8744ea9d0160a8e` |
| derive-synthesis | 1 | PASS | `1fe87a7359e06fb01b9e94bd6745987c7eb874a6924555d63f0682490cc5f128` | `db1ccee09833bdf7b4c24e4728d1566034e95e046b2abd2a75a4d6239208d964` |
| synthesis-preflight | 1 | PASS | `a974be93fb990ea64f74c9bb23c433cd13710bf950b6b7f94cf7f75f252f3af2` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | PASS | `1c271e2a5a2b2d46814004c8c26176e13485f52eea1d9c65ef6bb7bb5cd8c080` | `2567af5948999a6ec151a1aca18c20ff3fe6f4d2d2f93f813ea83841cc77af1c` |
| derive-homily | 0 | PASS | `2592945b5256c6cada9760fea1b12b28824a1ca3a54650477a7eb6f82703c028` | `3cea0d9708b8c5a2e4f52c4a6d4c6726508011ebc0c230b99e6fb61f123d30ba` |
| homily-preflight | 0 | PASS | `f464038deae6660f64446b9a4e08cfc453b21be6867fcbe02c3cb733f5231ca6` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `6fbe982f2767b0e12a9600cbbb16408a29b4d32c89a99329949470ed94b989d6` | `2c455814c45cac8ed1aa3b8d707cfa23344dffa2e98ee4af32128f7a0c975338` |
| build-artifacts | 0 | PASS | `44882f39d994f2a0ded89d3cfd2d221745c96e82a9f38048324e35aa2d5ad44f` | `e8e1341c1d74bbe52fab191966d10418ec638c4fa6acf0fdfceceee8ee7deb07` |
| artifact-gates | 0 | PASS | `c108702a3288101aa68966e027b8bf26dc231f42bbdb32e29e56518498826fea` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `ee58b873f9d69e1ed35182d0a28dd7970e306a85f94de495bf153cb71ff815e3` | `306886726bef0b9a0ea26d98e99da69d6dcfa03a9869e97bebe943e4e68da02c` |
| web-review | 0 | PASS | `4d25d9d003ff277733fd17d0a57c26d233729d57a76ce2734f728dd17f0d6e9c` | `0f27d3c80c14051b5521cdef56cdb9e8b524906db953d730cdf172309de0ed10` |
| install-publication | 0 | PASS | `7c2ef9b19e79752fbcd5160318078717541abb2bd88410298944021ced006072` | `cbda0d3bfd2d81b2234a5cb3001b539fe281f919641169ac56535e7c6b25dd48` |
| publication-gates | 0 | PASS | `853cc8ee690c683799fb9f39e680e5a5624cb6801205a92825fc1672c29c971f` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` |

The run recorded 35 results over 35 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
