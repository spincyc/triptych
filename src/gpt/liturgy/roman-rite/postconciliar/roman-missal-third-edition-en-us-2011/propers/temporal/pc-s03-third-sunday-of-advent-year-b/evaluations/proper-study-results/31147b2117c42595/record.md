# Actual engine results

Workflow `proper-study`, version 20, digest `81d5ea24d5b46f918fcf703ca2c7f13dd9b7154fa34b674219fac23785449f64`.
Run `31147b2117c42595`; seed commit `2814a0bc01126b31684e72ff8b32fce048da606a`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-pc-s03-b-advent-2026-12-13/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `3361d09296d324a18c55ba6172e9ea7bb8afc3809937d8c707292cc7200017c2` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `203e07078117ff10646a2403771da98209795df4fe618e17b688c5c78432f511` | `93abe9dc7ed6b8e8c6c535bacbcd5804f4961149d51d08f86343d43d7937e30a` |
| research | 0 | PASS | `8ac5ad15c7c8402ef03aa0ba09cb3d051911bd7dc72450c1e698d5282ff12b91` | `b62395b091d196a373c157fa17c424894d814ba1bced0c8ffd0b64df297a0591` |
| source-registration | 0 | PASS | `16db6cc45c772260a4f0d1d8dad91d58a3e93198946d50832a29d00cd34d4448` | `614fbc39e6122c0e82b3c948d09ffae2536d2f019307877da33df182a9f0f37c` |
| research-preflight | 0 | PASS | `4d8139d2589c95f5ee7ee1163c3e73c207ae81c24759279c9ab29d35cf6bea8b` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `0f0b2bf378bb495a67ed19b8bd018039a426a5176f95b6f748d59041fdb95237` | `45e584024167b0f236d04f6f897825acbeba1f158b7ccbf38888fd3471056a35` |
| research | 1 | PASS | `9e2a566f2d8377cab5880fe4732ad3a5cb890ff05670d9eafb2cf96f105d1ae5` | `821446e98e78dd16998c1ad30f4355d2e8df5775f2c7d981c3b631f2ecaa0056` |
| source-registration | 1 | PASS | `f068d5481f9e1e28de6f2e776e171c24d9b1cb1c8b1e22d232e8fe0b2f1b2a2d` | `244684ebf44129f1027eb95ef93a25e78de58bf4e19ece5bb1d362df0bd333d5` |
| research-preflight | 1 | PASS | `9fefa5c1d07141c50cec200ffba27f93d85c2fbe97e36e1fc5c1850f3ed3c81b` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | CHANGES_REQUIRED | `185c42f0b9d36c775ad0a1b79b439751729afd9160b27c8e103d7e1d10ef7686` | `0bb07fece1614dbcf888e2d7021a503b1e0405c03c9ea61418dbe4b1dbbabedf` |
| research | 2 | PASS | `83b0941c0833d5ca7f5fd10e60d05f9b4a158056bca1283b2d46799bc553997c` | `2c11a0a4945096156be55e9eb412f1743217af0329f90666e48a4e0566f8cb0b` |
| source-registration | 2 | PASS | `f4c9b35b8c284623011da11beba28cdb422d9e24ba2f969397ba438ef148ffcf` | `26e5d6dd699b95ad37416c241833eb9569deb15c565166b6f0347cbea5e9ba2d` |
| research-preflight | 2 | PASS | `72fd17eebeeb13baddc00ad1ab7480d35d43869070dee8d64c4a4a9e1037efe0` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 2 | PASS | `609d788422878d134e6f768a2e0c0c6e385463fd84789ecac0cf7d85410d4e0e` | `855e86b8f2cc01ce7d0817ce6dd1a826ba0c3058e738326ac9f5e5a37ae5964b` |
| author-study | 0 | PASS | `bc1d8f827ab0920b6b4b412a9f371ad7dd4f52461f17fb0c572b0497369266e0` | `c88a12cb1e72061634090cd808120aafb7bdf204ed54c40fd422df1028e7046a` |
| study-preflight | 0 | FAIL | `ee8959c76e6bf74d8dc3ab8f73fca39d945ed7373f4dbe97b53016aede480db5` | `acb43bdb4b3c46bed6ad2cb64d834a5878d614544450a15270077c34f190bb3e` |
| author-study | 1 | PASS | `31b4fa66dea72d137cd71463645ca6bcd0836396e97a05a0d6f509775fb94f71` | `565370e0eeba9c812652d807777b5cc9ca822513977c08b8918df3a84a4b8825` |
| study-preflight | 1 | PASS | `645212f22954ecf59e112515beb95e22a4607ad3172e85e15323505b063d42cf` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 0 | CHANGES_REQUIRED | `33d10a50b1c0402ac307168aa11bc50ed06b81bd8d47e7c60080fa67787c4931` | `91d8f7b70f12f866cb4a0f188d1760f79f5db10cbfeb2d9b235cbb6e18816ece` |
| author-study | 2 | PASS | `39f4f3627550f4f9013950f66c8ac94b6c1fe07656591c59fe3f82bdb3d3c9c1` | `cba739c5d4b39ed6df6d396f8793b2841f9c462ffe4504969843b3f8c9ffeeaa` |
| study-preflight | 2 | PASS | `e266dddf4282a4a2d5c26375e098445ab5cb86fd437c20327d9196f1cbd9dacc` | `fa1f37edf322caf9a8086d37c76932f39c21fd61b9e8cb561d319d286391c9bd` |
| study-review | 1 | PASS | `67af938694015645ec038c24a85fef2d49277114ad731d6d0c53f9cddf293f7c` | `a8c8b6651fa6d17f469ca65aa8d42e6dd1494954b96028b4a365f389138566c6` |
| derive-synthesis | 0 | PASS | `8a591d2c051e3d64296823cba47c5f50cbae4cd3190c1d98c67a401579c2f955` | `d4acd78c4ad0fe00273a747579e8ebc5ea60d50472bf7a1a9f5adc15ffe1f949` |
| synthesis-preflight | 0 | PASS | `07bb5d094326d5e35baf4ead17d9eef64158d06006d8f5af472f0cf91de86b1c` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | CHANGES_REQUIRED | `235a9931f9b4860d42476fa1a620c324dbf076fd5918305475f84fa1562b7a0a` | `9e028edbc79faac786f78cf89ffdb3f69a166a75cb17261b37ee627025d232e8` |
| derive-synthesis | 1 | PASS | `d2f6cecc2dbc74addf919b69d390add01503547fa9f71b54a0313fb3c297d71b` | `92023ec160157afeee63d590714e524fdf95ed3ae90f232347fb1af5341289b7` |
| synthesis-preflight | 1 | PASS | `52dcf22a518f6b90d2b771e6c3e392779bbf75d30c5aca66ea691ddc0510e83e` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | PASS | `fb2240978a6de5d2bb54088ed22ba9496a3db7614642ddaf10c74d422f3d2354` | `9731650090e16915037808973981f1103073040e9209d5ec599639d078aa54b2` |
| derive-homily | 0 | PASS | `c5ef69d64c71f808277a0510c81c1c25817414ae09fcb1b6d617b59e2f664d58` | `0b6938ac2ce96423bacd5f9a06c0a06b426b6596ac1905747bc052af4c0410fe` |
| homily-preflight | 0 | PASS | `86d96d3b2fbf32450867d51088f92d79fca1901cb093160ef74ebc9d29afe388` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `d8db72b0af88e71684539a8205317618c0a78f5c994fad91e1553021ea3e3d55` | `5aa364cbe1351c337f22491262f54a8a58b8c7a57070b8810039045feff04e80` |
| build-artifacts | 0 | PASS | `edbb7fd5bee5b166ad90e684ced3c2be04e0b9e8ff541391c01082f86b2c7d44` | `69903970afe6e0f7619f2f491f3c95b4221cb62040e02d4b290fa9c955d9c379` |
| artifact-gates | 0 | FAIL | `7a5f6f4e98b6c8ff3d41b255436367482ac89226362b957b66769e1be82cab75` | `7938e62ce435340b532ec78f8ecec92817dd420196c33150e2562e794d425283` |
| research | 3 | PASS | `b7964fc0f2dc5782ae8d1fcc26adbf67d44dc2ad96f395200bbfef375b9ff5ff` | `63a6bcbcc33d93d056c12729a36a1dc0feee0bf87897e275b4d22216c8a15087` |
| source-registration | 3 | PASS | `3c2059f04122646f8f2a43286789a3ca524abdfc0b68bbd108b580b763b58e9c` | `80adf6d9af42f638a2891ff726fdd8a23ae0706cd3a4fe9629e2e2d942615d13` |
| research-preflight | 3 | PASS | `d68995fedfb1ad9feb26c30f67ffb3390f50d83575a29801d37eada33d86e99c` | `393e6dd007262b9fe6ed5110a41f98e20f390d80902c760e27d7615b35658411` |
| research-review | 3 | CHANGES_REQUIRED | `33fde04bbedaf88b2b7bb94320b22ae63ef58eb7bc3e9a023f5c3daa7d4ae397` | `08208f0ac08f5e0bedee4ba5ede15f17d258213bd99183102f9a85253064e46e` |
| research | 4 | PASS | `a8a75fff2de8eb714e8ee23577e2900fad1a0608455f649fa63aa2bed91f33ce` | `be71488de5e2656a8e0c4535e9df2525e3e258a1c248839f3467933a9a9bcc63` |
| source-registration | 4 | PASS | `b3c6110bbbb77e73df0ff162a320252408dea4c0d2598cf21ad436def43b25bd` | `9481e8ce63d318a1e907e15becfb4ff54aa225af58a86b7c5f70c2e142cbf0da` |
| research-preflight | 4 | PASS | `419b2df249e91beaf8f8da327cd7b15c4668ae1d1bc0617fe5ddb0c437402256` | `e382c2437a356bac8bb1e7bbe2abb89025f1f1778ef020b24b0d340e52d90be4` |
| research-review | 4 | CHANGES_REQUIRED | `59b6dfc52f3bbcdc7185b19a8a77a8191183ba2bd3f8363caf9b02f291ddb49a` | `d9a1969aa99345b72ef890314e05df00389e755485ee33f8d9151239a6822647` |
| research | 5 | PASS | `1ea1633cdc27912b13ceb070e4f38bd9c70a8da798e7a3b6690c533fdd7fbc2e` | `76e003c7baf51013fb8eadcb9ff5b7932790c63d32a78e8c4a02a37bfee000f9` |
| source-registration | 5 | PASS | `e1ff094792dca5ee348bc9fd9bd6d2134d932d9b6fb232e296bd5a7ba212a63d` | `e0af1c70d93ef2a5b7f27efe2e3e71bfc372c933d2cef6bc1375c7889c76642d` |
| research-preflight | 5 | PASS | `22591ca9e7571ae5b400ae7cdb36e4ae2df4e5ee6e7e13ca4ad6519fccd70d6c` | `769a66e16d28e40df0a0ca78672fea9ff1b89c00983acdbd6462bb42368eaf02` |
| research-review | 5 | PASS | `7b681949e321578b9d9070e53790db1bfa47a61483f89b5e3b9d8dd44d1a8b31` | `e3c8d49bca6b6c000a25338769efece7775081a4aadaec31c59fc452b6312d2c` |
| author-study | 3 | PASS | `32535224bf980db6ba6b0f92b86516bc00f06160cb4f8e9727750c8bd10835c4` | `89e6202d9b3ab88393e0467577756c9ec0ce73697023f143351a234ec4dcaa32` |
| study-preflight | 3 | PASS | `4cacb133db4bc863e17455e276291c76a52669b74b026de9eff3eacf77bf06c6` | `d2e347b6068fe56c569ec03f02e85d8a024348a190dcc3b30b097603c418c8b8` |
| study-review | 2 | PASS | `ba900121d677f573e8257ee2ee6d109e352388ebea154b70cb11572ea851716e` | `0e43f41eae7b14ed316ca7e4a552b0495cedcb4d70e5eb9535e24dc8efe75595` |
| derive-synthesis | 2 | PASS | `4dd5979f224d66392ae2be299cdb44980ce1c15732bbbf1e94ae062b63559b0b` | `e0f677cdab96166e6df4dda40d92e8bf28ff068f2d63a50ebd1dc2b5099064b3` |
| synthesis-preflight | 2 | PASS | `89ae9f8f2ef8e3f1cb5d04ea5a5e9f8faff8560b3b4e58b7bd785eb9602f1e15` | `42a2ff6eb1fbf1e3588bd868fb35cdfcf87527144fff18ceffdfdb4cefa15e04` |
| synthesis-review | 2 | PASS | `7d1cac692a072b981279888fa32b41d94dd5cdddac5fac6fddbed0a1029c99bc` | `761e948350638b25f713f006354dcfbc1e8dc9c3c4449ad6da50e2f5da821e88` |
| derive-homily | 1 | PASS | `ad6cedce2af1f99e4c94e3ec3c0d026233272cdeb6b55b485fbea78d1d5a39a8` | `d1a8033ef744c8f0a4b0b9ac8fec0fdf949b7af04fcc0a50f724a87ea952e7ab` |
| homily-preflight | 1 | PASS | `72b763cc9bcd20ab600f4e921e55134a973efddca498baec95743f3e533ba9af` | `dd64e18d636bf105c5b251444195d128462ca7f80ffb809f123598fc42bea5de` |
| homily-review | 1 | PASS | `1a405192fa4498db29cfb6217fc972d41b264b5f39f09eb2681778052e3d28b1` | `2e01e9dd6bda187d05c7d3cc80d54e779e08a6bea1dc7d6e2d22c935dc364c25` |
| build-artifacts | 1 | PASS | `a6e4f6902157b5b45eeb27360dcef8a835e63ec25061de8b369821f3b5339fa9` | `53ee0e54707c86369519d7fff9d5802bb58c8a7d3668737d10e9e14d834975f1` |
| artifact-gates | 1 | PASS | `0c170c83152077a2b36a85ad97b8ee5862441e2642ebbd9a53749bc48d4a3f78` | `8d6a7c139b783c8489d67a5012f7cc8e3099b15e615f90603c523961611646cd` |
| generate-web | 0 | PASS | `9d2398a7dcf636791efd69e5321068d35fc58c04965df94eaad34931b7d325fe` | `a5e90b49b40f3feed93e8ce18e681e1bc549a4526a98d1786abc3319a9ffc811` |
| web-review | 0 | PASS | `f1b3422b788b1cee75b9bf9e6aa3a0eeab837965e56906624f2a8d8d22352cc6` | `f66a99d6fd3cf6dc172ccd70c1b07bde4ee6de437fe332b1b7415abd7496f9bb` |
| install-publication | 0 | PASS | `313609c6521364c32b742649e4b04598601ee073d2a37a21945fd8954e4b14ce` | `d39e73f0233915cf5b8e8b8b1333065297a93722714544f012bf92cb2e7a3c84` |
| publication-gates | 0 | PASS | `d1a76f71fe6390339ebe37f6862ce3bc8ef119cd8ca26775e10615d135a32973` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` |

The run recorded 60 results over 60 packets, all of which are preserved verbatim under `packets/`.

`interventions/` holds the 2 manual interventions this run recorded. They are unencoded workflow debt, not acceptances.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
