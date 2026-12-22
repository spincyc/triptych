# Actual engine results

Workflow `proper-study`, version 22, digest `bee5410c0b9839497ff043870bd587b2a5e50373b1ad427d4f5fc6ce9e518e47`.
Run `4df724ca56bac90c`; seed commit `a03044d4597f76e10fd981314c6e4d6485a4da93`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-epiphany-to-lent-2027/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `7d50f4df96fc3908e7e98445453585ebdb5770eb4bc4812efdd1c64ca832b82d` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `91428a715eb40da95bfc696c14cd42578ffa4b65039331d2b6a2c76b7a3e0234` | `af084be1a7fc63d2fd43de5359e32ceb755299d5ee3d1a901dadcb63fe43e84b` |
| research | 0 | PASS | `44e7c81cf185545eb4ee8b118c4b5a9e31dcaad06defafedaa13a059d51f9755` | `9c03b69d3a9d8413574b4a9d4f265d7354b5c7638d087349dd85635e78653bf6` |
| source-registration | 0 | PASS | `2ebd9ac9b501c5b399a13044a19400b3fa238acf20e253635e6a1413c9c59f39` | `56dc824ea40b61c7d8ce4be7f15b3aeb6a7184e5e9a7ee2db1ef97034885425f` |
| research-preflight | 0 | PASS | `e59609a6d10cac75a86a46698751f2b0a0d76351baa4fb772869136ffc22de5b` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `e1b00f5ea37406f895cf042f8c8276df516a7d08df8b04784c9200bb456ba3dc` | `41a6d395183eea98a2a6301305a46ec711ede771a619247707c5e22877196821` |
| research | 1 | PASS | `dc092b39eb1f2f370d4f4fda9f3b3b26a2fead5e66ebd4b681494e733e2a486a` | `be8342af81bf8e5927a7d7e342a7965e866f147ee8cfca9fbb11b176b5ec69f4` |
| source-registration | 1 | PASS | `7c619c0ae2393e168d34093024c2515e3e241ee17cb315e94e81b4c107399acd` | `54cd0e83691d7f6a3e2c44b2f22fc3aa285a26f42142b31447c8b3758d5d9081` |
| research-preflight | 1 | PASS | `268f1c0d9b391773c5a273408eba207c2acfdbf73a1ccea9a54cf24447202ef1` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | CHANGES_REQUIRED | `2e298594537eaa52b38528d8318df84508fd0b53737120701f50be10e263c21d` | `98f7f0b66be09367586865e8b7829d376bfe672868985f3f94ef9721ecd90685` |
| research | 2 | PASS | `69a8dd0f1c0c14b86ca0dc266eb0b375d654041c0208998bed4efc2109b2bca6` | `23fc98c71af1749caab5db503041d9ce90dda3266ede23eb15a0a8f6858fb881` |
| source-registration | 2 | PASS | `f8aa558325a3489ff05a5e5c3654f6812000af2b4ea0b351566ad9a85a5ddc3a` | `0d609d8697eb648dbb1c475f1261e62ae292ecace7dbfba2003cc07df4cd4dbd` |
| research-preflight | 2 | PASS | `ce8ef1d01b9d05e33ff03e673b9f37faa6721042a4bc41af89de96c76191a2c8` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 2 | PASS | `0e6dccc26a1602466533aaa0038cae584ab8e7ed0e124c87fbb2a6f9b290966d` | `16b5fcd9c43042c0b3550b199117543cbe64d3df323e6b3c267072d4920ede94` |
| author-study | 0 | PASS | `3adcacab98de8b74baa2b6f316ae5e5ca6da1e9fcd03e92ed1da77bc0d2d5c4b` | `e3a73d2a45ea411e812416be5564d9f315a4ec64c09093a773a49ca2f42ebd09` |
| study-preflight | 0 | PASS | `53999872ab975185c2631dd34e5487925cb1770729b9e289a6d716814e5a8904` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | CHANGES_REQUIRED | `4e84d186fc8fe74eb03394e6b64df72a1e44ca4b72b186d8d0154e0bea5191c0` | `4e59043de310dfa6afb6e882912dcc942050f7f50b84cfe61edd5fbf90aff4af` |
| author-study | 1 | PASS | `e74e3a8a1586e9a5f5cef4a7c8988cf065183ef873bf0a0a951a25c122333b89` | `a3cfe60415d8fb617e6ce4fb08d4d667971ecb1c13d505028700b4db85dcf9e8` |
| study-preflight | 1 | PASS | `a9b25facfe1928072ad243182262ceb6c66e1454f46fc22913d87fd0af7148f6` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 1 | PASS | `a21f5218232dcb5b5a3b34fd714862c9ac692d98d7423d90c8fbb77525495cd1` | `7d8dc606a90f3c613e934f4518911ac2e84b9cfeec069bd440184f693d58499f` |
| derive-synthesis | 0 | PASS | `bc51ccff0ffe1fd29d83f335799173b286d33c7a8b6875c8aa7cffe8249ffdf2` | `f116174cdd252923111eadd6767f2c60dd3db929327053bcc1212b8531e81e91` |
| synthesis-preflight | 0 | PASS | `fa38966f8d3353e6876ee55f727f8155b46361feeb16710e55aed5c5b58e0cce` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | CHANGES_REQUIRED | `5fe8399a75ce3f6c01b7e23a9abddd042c82ee8f30bcc040c9ef01df642bd2b2` | `62cc212ed97dd1abb8a428f3cbb5a23bc6d4ef9a6c73d20798d24962c79aac74` |
| derive-synthesis | 1 | PASS | `4e897cf9e60e364e5b96e60c7c422f231fff9fdc8d767cbfae3f125bbd5326b4` | `eb307581c19ee3ffd68e3b7691ab42a4e9e242cf8d4e5165813035fe18d82103` |
| synthesis-preflight | 1 | PASS | `1f9cea96c834c02a8048cea10520cfe50c5ebc6255c0a09ce14801f07195f96d` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | PASS | `ccd7c54161643839b8765f74b13a8c879be4b695d5b76ddc3a156788054a36da` | `f171d4b84a1ba8978636596bba73ed3cb73d20a409471e0ae99b4c8237df5c6e` |
| derive-homily | 0 | PASS | `342610ea3caa05bab78847fb19b187c0a5b13e877cf2a6d1d6168a211e7e5672` | `589c047a1c923b45195dbbada4c966049b7f4fbf4a7ea22167303040589eaf42` |
| homily-preflight | 0 | PASS | `11e4dbd2003ad1a5a397700d6406c70441dccdc80f1b03162feaaf83497e5abc` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | CHANGES_REQUIRED | `a7591ee310cc5fcd40946d45c07caa89f98ab27ea1ea53c6bc359832de975404` | `7454a4a224cc8e5740c8649028b44e475be07b008af2ab2eec8a7bb7e563fdac` |
| derive-homily | 1 | PASS | `5b6d66cdcba142dd604f018840b348eb27bf11d0de93ee4750de56a2546b6340` | `27d054685bd80c55036efbd68749ba5aa36264e2ac5840fe691f56b72586c4eb` |
| homily-preflight | 1 | PASS | `4b3c1fa579275cb4a0a870ed7a23104d17bcfc2105adfa8efb57ca635c14f688` | `dd64e18d636bf105c5b251444195d128462ca7f80ffb809f123598fc42bea5de` |
| homily-review | 1 | PASS | `6575591daaff9f44f383528406760882db5617eefec74aa869de30be172f19f8` | `2ef59cd6b954902774ba1fd07192fa2cc247f387539305353cfb6361c62457f7` |
| build-artifacts | 0 | PASS | `d2e90df3967610585ef9717eb13772f7cb105655d12da7004e1862f139582cdc` | `e10eddb5faaca20de23233d90c95a3e4730b292d869a4fd108021f752c850159` |
| artifact-gates | 0 | PASS | `1aa3b37cd6e2607546e18789923f4931038f759fd7582bfe7207b1e6abf16532` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `4a47c38a21a93df9d68b73e27069b4cabcca64d36942a583c7a975c568ad15c1` | `a40edd6aaf5e7f810e6a50ad30967f91165eb719d3ef4861428c63943473740d` |
| web-review | 0 | PASS | `1aaef4ff1229b0048f6aaf3e799c6b5c714dc7c401e28145d6ab5412fd25ab3c` | `57671f7e227627c34d1070f05d53d9db52e030da7d3e069254990683c3b9b0a5` |
| install-publication | 0 | PASS | `a7b07828cbf68589724d4a69607659ee69a8dfa22f8c2e98c4800f5722216023` | `a5612ed55bf420a4f059ee0a44f6eee8263a6a3ae7c93dec2cd3dfa0e4400cbf` |
| publication-gates | 0 | PASS | `4b70fb454fb5beffc688703be28fe7a93e1902ba2568c0eb8615083f516bf8ae` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` |

The run recorded 38 results over 38 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
