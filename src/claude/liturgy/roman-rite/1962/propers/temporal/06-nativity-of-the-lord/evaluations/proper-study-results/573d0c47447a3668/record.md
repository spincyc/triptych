# Actual engine results

Workflow `proper-study`, version 24, digest `a9ad3266dd87928c1db2cfdb7b4dee20cec7a5c07b8d1e20fe064190ef84d823`.
Run `573d0c47447a3668`; seed commit `6d1ed804ef611eb4aedc31adaeab5e44901f25f4`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/claude-1962-06-production-2026-12-24/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `702ff1d9cce04a7b1495e48fecba2beda41309044a34130bcf6f84d331f2538b` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `b2831f51ac49da53e4b928acc8d21efafd80e69358fb5ca52ab8ba7cb70d58f7` | `1f7d8b93d865bf6afb3cd3107eb540f6f3e6355cb39f025ffddb890793e30eac` |
| research | 0 | PASS | `fbc232a2e538609f19fea9f0957eecc608513eca95c2d3d770082f6ca80da78e` | `9abf9a9264aece35d5cd4f82828eaa5a210703ddf114a832baf5358d9fd838af` |
| source-registration | 0 | PASS | `432a565b3071258674704b3b414ec09f1bc4a8acd79d82e7c2cfe14c1697d3f1` | `315c564819083914487c23fe130b81f9195979674bc9fd9c8c191394b96a61e4` |
| research-preflight | 0 | PASS | `645408d0f654df77e719a163fa917c23ef392f3320da267c479fe5541e7169d5` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `5df3b4768328b7aedfcbc0bc5c17ce81c0a5ed3d3becf993415c925ef0b02a94` | `3a95f759e0e61c0874db4cab0cd9cb8c13f76ff01826415eaa08a8ac85b1784a` |
| research | 1 | PASS | `7ec4005817ad0274d368496343d4e4f692f053ca44709382cecacb28e94deb49` | `b1f70e8c334726cc89b1c5d55971665b0bb0edac12e474956be34ed2dfc377b9` |
| source-registration | 1 | PASS | `5503417b88ac1b6dbb9efa738c8d72cd603a4d6aca3925edec667338b1ab5dbd` | `53b701b752c3a1e8aca2b776ad6afbaa83d331b823bbc8701717024cd4882a9d` |
| research-preflight | 1 | PASS | `776c06bdc7086b4a43abe9ea6ce58766f2fb9d2df2337a2b9cdfa03ee498cc74` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | CHANGES_REQUIRED | `b40c60e853ea3e03b0d89f1ba4633944d4552613c7fd4efbea38974151a912f2` | `e44f7b599befdb1e1e778591569c101d7958fa5f436c58fb494f083a2a5bcff3` |
| research | 2 | PASS | `5701141225e53171d53bfe2c416e81727ce601dd8d1fe1553e638507081f0a7c` | `ca72708c0ae40f801c7fdbd978098b19fbf82d7dff3a633d16a8c5a710f5d03a` |
| source-registration | 2 | PASS | `494e1dea757ec85422c6a429995eadb5f14a6a177d30bd0b847efcdca9ef58f6` | `681c771ce9cc4fe4c011002c82cf5802c94bb14623873010d0ba721bfbc38a89` |
| research-preflight | 2 | PASS | `e812c46eba5467817f101ef48284af642301a1e169a3abbe3588c6bee5e42d76` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 2 | CHANGES_REQUIRED | `a70a5f893f1c6e19130cac23fa1f998a30eae4bffa3cc63f54700d9676d6897a` | `c4fb21d4e65ef9ce37628abeb152bf13368b6b5a7c0fef1619c1704755d43beb` |
| research | 3 | PASS | `e84ee966c9b809f8b57aec0e162a5f555e6303963bbf629b0b51e9201f6d3897` | `eb82e7187bb53a3f0827f5c40d3f2200aed6568b8b154d3ed511cba4e06841a9` |
| source-registration | 3 | PASS | `c39e6bbc94e2521677db6a3eb7154ed1e3234e28ab0ef2b0be68b5e1b2f48d09` | `3b883073c03b6727402ffb77d815af1bbde790f116bc8c8e0cfe89198154ae38` |
| research-preflight | 3 | PASS | `587c150a4abc1a16a946e8b71e6109c34ada3965bc2b77571c9e0895e11101b0` | `393e6dd007262b9fe6ed5110a41f98e20f390d80902c760e27d7615b35658411` |
| research-review | 3 | PASS | `dbae1e06823a56681e504f1dd96c2690bb1ce611772d52cc78c7e245602ed3c4` | `f6cca47fa67c02879ed8f1ed161cc133b38b727f3c3c21257e2f88b4d7d48447` |
| author-study | 0 | PASS | `1a3a47f2aadd863a87e8ae83772f97b2e813ed3591a6a821252e9a25162ae264` | `1b3c22d9aa53bc489ce9c64928212021f7b1d0687503f31b200ca65dcc46ad90` |
| study-preflight | 0 | PASS | `487dcaf958ea1cdbe7b3c9183d978e83c4c82f8ea91210caa896da636709a0d3` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | CHANGES_REQUIRED | `351c055b90962d76e3dac559942eb4b2aca42c3dfb94e516e8bbf00d323f6cdd` | `39d0675d09c1083d2ddd1c0205ed019139640d8c0b52389cdd7f855c7ae5d8a6` |
| author-study | 1 | PASS | `4c08a258662d77de420ee716f136781e04a9bce5451f30566c95ebfd1db0beba` | `abc2d786b4f57b7a19819050c6f6286e271998aea02ba20a2005fd98091e8e25` |
| study-preflight | 1 | PASS | `5d69f27fa6f5111833f4058c581de8f9853163a41f49be6bacdedd8eec94c27f` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 1 | CHANGES_REQUIRED | `c9ecacb6978f2126e29afbd5e1da5a1a9bf997ee00589dd5725598a26f4b1f9b` | `208a2800ed56cab1cb4dcfcbce67fa31eca186e569ecb4fcacf7c59a23546ddd` |
| author-study | 2 | PASS | `f9c93d847e9d1947468e1db4ffeea65ff87e5ded619b4fcaf863d8938afba9f4` | `5d2e70db481af1060dd634b2f0e7bc7d20c9be8d00b8448c07ca30424393e7c9` |
| study-preflight | 2 | PASS | `383315646927bbee86754a252e929b10445b67a22d9f1e95445db727a8e55093` | `fa1f37edf322caf9a8086d37c76932f39c21fd61b9e8cb561d319d286391c9bd` |
| study-review | 2 | CHANGES_REQUIRED | `dfb52f3b18031826c4a8985385ae320f8c7849e62874634b9302f9a488b2a436` | `377e74c2a24382c4d113f733c0b5e167efcc84ad44c1ebe23cbc24e8b4a595d2` |
| author-study | 3 | PASS | `9435ee7e9f72d8015bc7b9ed59ad3b890444a5feecbf84bb015c9daf9a896ed2` | `01f8f905d2fdb9709cd13bf3f38573a411793f8438a504badfebc6151b20050e` |
| study-preflight | 3 | PASS | `68fb2e91ccd261c25059178686846cb898a05e9f5427668e119f3110d8dd5ff0` | `d2e347b6068fe56c569ec03f02e85d8a024348a190dcc3b30b097603c418c8b8` |
| study-review | 3 | PASS | `8c738ebc3a77eb01a152dd81c8f619038fbdf7475fdb89fe67f36134782bc82c` | `bd277c2fd4a2e08e0cc0f0d303cb15fc4240b9da5c42c501f691c307530694cf` |
| derive-synthesis | 0 | PASS | `94825d962377de62796c9df1979755ee425c5ea039306b3e080e9d44915138e5` | `86df108d8ea1225f686d6aa39cc338a1fab0a39ac1603bc04d97d72317afd83c` |
| synthesis-preflight | 0 | PASS | `d7967085ca6ab38036043b7b8ec43f4846bcad87f70da6ae39bf1be050d79719` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | CHANGES_REQUIRED | `78749ac7df481550dec114405ee895b0ab1c828dc1d49e039cd8ac1924b56903` | `b8348def5301fc764bb38776150b90034295e683da7ea014c8ea56dc5fda55e9` |
| derive-synthesis | 1 | PASS | `bfd90e35fb05012e4c06b063570f1446159c4d87504bf59e1bcbeb372f6352f8` | `5d8945c6f1bbafe9fe629f9bd99773b4f85a090feb41feedc8198bf624c4c462` |
| synthesis-preflight | 1 | PASS | `b064cd00ecbcc7d6f5df86c604b2f5eceec954e496065819010bbdd1b66b4154` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | PASS | `1edeaa0023d845c1291a3da6f356f71127c8ed44bd301bf56dce82f5442848aa` | `5da89e3fbd830ada0aa74f09e2bad96a79a99f0eb30d7b6017e851edc84ce32c` |
| derive-homily | 0 | PASS | `3cfacb05181beb9f5ef458fa4b622c9ee54de7771df72828d27065f4a0bf3011` | `844efc9c2007e98d259e83d2a3e7f69f425c5443d7f722983496616b460c4145` |
| homily-preflight | 0 | PASS | `140e07aec42aa600f8c24e7daf2cc3e7d5cdda3f854d0b3437113f2f24368c83` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `5d1a95f05e25a0bddfee01fd19acb506213b1012739ac37d034ae57ec7048250` | `6ec1e1f2689d0056aa2b1d1a58a82d13b163a1eaee4f53992b648a7fbd8ec51f` |
| build-artifacts | 0 | PASS | `5ff489f5926ebc20f3af4b2a72d421f969d7accc3d6feb476630ad50e2e6877e` | `521c96e1e05849b8106c34e55d3571ff621be93e26b59b081ce77731b1438382` |
| artifact-gates | 0 | PASS | `6cd9e57198a5aec0b7d15d454f980d80a74b155192b40e64d931dfa8d2938332` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `a900119a6e4f2590f1bd090edec14c6bef4795dfbfbdcb5fb78e598fdddb870f` | `d75b0b7690f80e6ed82ad72323f16e54ed39b25f827c95d8aca9fda6ed5d3c5b` |
| web-review | 0 | PASS | `6b59116ff1fe04d1b39bfe339f30d7bcd9cd6adb760fb7638388891f1418cbb9` | `b6ef1b11d607d464b9f0825fe72354825e110f6282f6c1286a9afdca53cf2e54` |
| install-publication | 0 | PASS | `60615386ab1082d75e5ef13757564db43f9c1ba903907adfa3da24b852e274ec` | `6872d3bb9a94f6220671d44fcf3f3c89c8a345deee9d481a31fd17de71b28b27` |
| publication-gates | 0 | PASS | `8806a355556d8ac4f66a53721ad2c2cdd44a65ce192f2243ad04808a3e3d237c` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` |

The run recorded 45 results over 45 packets, all of which are preserved verbatim under `packets/`.

`interventions/` holds the 19 manual interventions this run recorded. They are unencoded workflow debt, not acceptances.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
