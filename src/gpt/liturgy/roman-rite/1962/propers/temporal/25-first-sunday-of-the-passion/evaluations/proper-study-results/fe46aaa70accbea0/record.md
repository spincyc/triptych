# Actual engine results

Workflow `proper-study`, version 26, digest `3b524a6d19df5980ca690bb96ab62b16063d814580590c05f30f0272caea733b`.
Run `fe46aaa70accbea0`; seed commit `06029438b229b8fe3cec36f0bbd16ac538381596`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-lent-to-palm-2027/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `de7fd758184237c704deb660cb2b05f099b90ad087451a8e07d380fa0b92b38a` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `701cc4b44267819a2b5821c4f850261d82d653a1a0b8026594bb02661d46ec5d` | `602e4fe0aefc38f0c20c6720e4807542130510860a63695cc8ae7dfa4f353e79` |
| research | 0 | PASS | `9ff5c6af73d8fb79d59d1bb2acb0fb26463a33aed0525606de4709315e05513b` | `a9602adf030a87d3bd0646d9a8dd2899a9a763f58af7f26af6a0fa5c31c49647` |
| source-registration | 0 | PASS | `7981f2ceadde653d5f26d3582297bc5dc5b05767a9e462fb89bb2fbe5bf628d1` | `2032bcb8ad82c98f43f84d891a267f8715ae4f1c02748e695ecf159ae650d303` |
| research-preflight | 0 | PASS | `c62244abc3b66fdbf41b68f59c936e3493a81752c083dc434a2bad75440c8599` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `cd3463fb6a470346e7b73db4d6812aff332f6eb967eb819b7d1807203d64a848` | `45dc724c7065cac9381a78afce39a338c9c6ed451904e5d841b82cfe24850fc4` |
| research | 1 | PASS | `39898d71d6ff83a2f9713d0e9ec8b08c6bc07b0a78beef0b2c83f7d03b9529df` | `0c7ac7eb51ad4da49e5d9727cba8add56b6abd6b1cacbb3ec6995ad36293cece` |
| source-registration | 1 | PASS | `686d659f18f05f464e65733b3d6ff7c246a2aa6a5a5e55ec2e18324ce3524b9e` | `3dfad068c1fe2cd4617e5c913610e2413039c60e19662125cbd93a83efa9943f` |
| research-preflight | 1 | PASS | `4619eb4e05ff612e84b212ee0093edbaa822c29fa15dca827a2e0de203a4d2c2` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | PASS | `5699460a5aeea923605b8508983ee1b9bbca240436c93db1fad52aa4c70b9acd` | `da8bd5c0647f7f31b98359a1affff24247bfa8328a6bc291d8bf22880acdf954` |
| author-study | 0 | PASS | `14b7e5212cd8d076c1d3f91f6d1680070d857b620c486162d143f69f8f2a4697` | `a528d5fd83de376cb64076c45971f3d662e9a451a95e6703289e54a4b3f3de2a` |
| study-preflight | 0 | PASS | `0d439ebca555a39dc0f3e4ff9c39ea1a2bdb3ca0f94022f0873ac4d456f96847` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | CHANGES_REQUIRED | `50eb0c2526632356c70bc260bf79a4b277d506498edbe0af10de3cba79cd6548` | `060942397ecac4648bb22309ce82f1f06b6fa6821e4ea477a06e956ab6ddd715` |
| author-study | 1 | PASS | `2ffdeec6d87ca68817db03b92617fb079b8d1fb9d208bb932caa72c00ec25b4e` | `9cb850b660707e488cfb4acb7b0b4ae574b9711d76c7e5b210d21ea803fec5e1` |
| study-preflight | 1 | PASS | `45ac80e4a246aaee7c0410f0f3cbeec1863e29f2090632785fd7abbdefc5cde2` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 1 | CHANGES_REQUIRED | `c1f146fbe432f61cfcbee49cc501f97e14ad729b832196a07d500195b1ddce5e` | `44bf35f3c7329798d250144dae003415ab05db938c0ecec6dc64274d48bc0602` |
| author-study | 2 | PASS | `68834ad08b0de96674359ceed44d3c77a65654329a6a3aeab910eb65ca3f7de6` | `cebf3f91e2fdb1a6c43e05f538cdafa1140d7883d246f161039fa4477cd399f7` |
| study-preflight | 2 | PASS | `235a82abd8c8eff5d8ffef1f8c36a780d7ec98643ff79adb4202b2fdb371bf93` | `fa1f37edf322caf9a8086d37c76932f39c21fd61b9e8cb561d319d286391c9bd` |
| study-review | 2 | PASS | `0aff666f1b2a91bdb779d68496ad03329de0aaf37df63bf7b92468754aa1ca3e` | `480b6f2ff7b68af0a12e3f1d229114fb0ee1eeaee6ec31f228f05d8d8913168b` |
| derive-synthesis | 0 | PASS | `2539e2349f0aaccecb9e0ad5f3a1d611ef166c5080cd8ebf5fb6478405f29e27` | `ea81ba723ab8e7dfcf75726bd8546b55354d452088a81be38c95326792136387` |
| synthesis-preflight | 0 | PASS | `ed3bd7f5b256c62b34abcae0ed9ef83e020169df81a0c5aff106fba900193002` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | PASS | `42fcddfcefc150bfa007acd8128142ca0a37b1ddc398ec3fc7e9938a9e40703a` | `a8bf3834d29452b6704e299b15d3e4e1824a3eb22602e9186c95c63dac4dfc08` |
| derive-homily | 0 | PASS | `7897b356f2724e7481d6eaf303d63a1db8dd167c1aa6029857d886a23c2ca413` | `5e9157d906a705bc2fe58433edd0b70e46e8571d55bd3b9618e82602584071fc` |
| homily-preflight | 0 | PASS | `80a923c54c7ddbc40411fc3e4826b038e688abd75c210167d360ac72ab7b1b12` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `8fed1a0fea276bbb4b051acf248d98bb814c0008c24bbee281ea4f93cd40c888` | `e1f4d946fdd6eb3205ee1b577dc7c0463245a462697cd920dd7564a38fe3c882` |
| build-artifacts | 0 | PASS | `b38d7eed090a23c0483c35a6b9950d11514ff402c80d513eb4986c8ec1cec686` | `bdffa7e6ad62e5287c238fea850ec86f6941a5dc1368d16f96f8cd5c60ea48bd` |
| artifact-gates | 0 | PASS | `c6d501117f8aaf13347356fbc1cf27188693feeecf956a872c0c1d41458f6740` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `81ef60105e6e0cfa607dfe5716d291ac657513878ee43a7d23e54da8860cff1c` | `2a07c18aa9c6bf1bcb28b18338473d4c03c75e5341336acb88abcb90c9a7df51` |
| web-review | 0 | PASS | `d5f3399ecce82b3d8122f4a9f25aec235a769a5c787de51267da45fd33568256` | `dbc2d3ff5cf6a13633300e160c2bf15e679d6409471545e7f31782d581295de0` |
| install-publication | 0 | PASS | `9c0a0cefb816c98a9438365508e1d0b3fa663593a173d62ca0d463e3903575e1` | `e4078ddec0b3611b19c85248092f019158d2ae5636ca0737fd14a0f91561d542` |
| publication-gates | 0 | FAIL | `36a773d186d5135e8928ca4aaf6c641f112a8084c0238e69b0baf73c5e3841ea` | `4e7a8bf156989f310459984c34739e3023c9278e025a72615d7a6da4af0675cb` |
| research | 2 | PASS | `2461f143552609fb092863824ca41d5b66e9bc3918df80651c3dc6df73c29844` | `8e65409bfca45978929bdbde807da043e6e022faa8f6ce36efd8b6e4e771d223` |
| source-registration | 2 | PASS | `a1b0b441182177d0c5a56781af0bdb3dc0bf1d40707118c9d642c011d72fae08` | `50f07763e1a9965a7e29e98a0aa232bd7d1cd340b402d53b44695c8f1284dfd9` |
| research-preflight | 2 | PASS | `3e06f2b96b0305d5b4291eebce983135f8bd76b76b394449ac44be69428ff7b4` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 2 | PASS | `3ef168c61065a760b7a1a3353bdeb22e84a4a6a70aa3688e7e19db531f2f2925` | `a1f0f1b0d771dd90e1d600027d6993ba77a9208ecba63959d710e08bec9bb7a1` |
| author-study | 3 | PASS | `c3348535d40e31394bdc73bad14610d94a533312e574603ad9f78efe098aeb98` | `e1fd6f699a4ea008ec8fac8a268d8211ddd265e0e70dbc3213566ce9a3166ef7` |
| study-preflight | 3 | PASS | `241c10e031e8cff516d4d096c0367b63e47db514d03ee6e2adfe8ea59eaf52e1` | `d2e347b6068fe56c569ec03f02e85d8a024348a190dcc3b30b097603c418c8b8` |
| study-review | 3 | PASS | `a3bdece6a23406494a78e29d1ca3cf2d3b3281a04f5ce78076a0dc91986f203b` | `d7014ee837d3cdd7db1af39735cc148e4c9595e96ef2af66edff91eeb25a257a` |
| derive-synthesis | 1 | PASS | `2dc5fc02e1661ba0b03c78aa3c781c5b73e220d207559f763f5cc50ad6ea6554` | `b6a402a48c95e69130093c9b2a499bf645655c571f1f7f9b2dfc6b0aefba5f81` |
| synthesis-preflight | 1 | PASS | `1ab300472999eee8e84ae054f4161ced0c699467bd4e1363e5d362936c11b172` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | PASS | `1adf60d48fad6062681c94e838006ca4cc24a80a09d25d52c47712d51f2fda2e` | `bfb0f58244a8ce0fd3e5850237e7db7dc2b5b3c5c788e16fc3eb0e67665062ea` |
| derive-homily | 1 | PASS | `bcff148f8b56fcd21e2d0161c62dbc78530a2e92e72245f22f71161dd6dcec9b` | `f0492434af5a9dae0da1e841ea96d1e760dbc77ea3d9af57366817389c88788f` |
| homily-preflight | 1 | PASS | `3faccf925c8787cd09a9062139e1a7970881f13a3e6ea3d19d43b8bf72196ff6` | `dd64e18d636bf105c5b251444195d128462ca7f80ffb809f123598fc42bea5de` |
| homily-review | 1 | PASS | `ffb5edf4f1e716ec23facdd6bbcc56a57e45c2542e88e19acc47f78f8fbd3896` | `af49c5624776991d4c3ea688184014b689bd7a77f34837a0b6c6e2f00726625c` |
| build-artifacts | 1 | PASS | `294adb4fcfe4545a9a81720b9c32cb4676c819120ca96fc861c9cf23f2087a36` | `a4f24ba8a3b1c2130b8246a20ca6cfb7e24f57d855ab67579e4196d1cbaabbcd` |
| artifact-gates | 1 | PASS | `34c66145a557ae114c15db1f40ddfae419b6e1ced85d9fb2923eeddc42627258` | `8d6a7c139b783c8489d67a5012f7cc8e3099b15e615f90603c523961611646cd` |
| generate-web | 1 | PASS | `6899ed034d4ccbe2f7f7156a3837cee2100995db331ee15a234e7ae742a63832` | `475d26530be43a3f1eb772b9ef77e17768768586e1685fba8fe391170b35618e` |
| web-review | 1 | PASS | `305d6253a682ce10e5ff97ce3616308b9d93090224e08792722f7b34be41291e` | `921188659e5a3f68488d1fdfd43831227027ce7592e209252a8a8927ed95b6a3` |
| install-publication | 1 | PASS | `20f49df523505e1d08222c2570118a863444ecda33d1d8f40edf8a8495859856` | `ef2fdcfdd2bc765a735496209909d506b19db71ff98e61c424512025860891f8` |
| publication-gates | 1 | PASS | `5403c07be470ad2bc2e7ef55886e090bf4303b2b0f3f5b22a725c9a984b4cb04` | `ce997de4ddf26681d85bd5133ef4aaeabdfe30dc81dac9bde2a3d404c28d9717` |

The run recorded 50 results over 50 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
