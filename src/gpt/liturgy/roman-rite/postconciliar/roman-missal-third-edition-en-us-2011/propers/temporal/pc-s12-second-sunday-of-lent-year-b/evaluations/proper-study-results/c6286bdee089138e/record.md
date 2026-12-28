# Actual engine results

Workflow `proper-study`, version 26, digest `3b524a6d19df5980ca690bb96ab62b16063d814580590c05f30f0272caea733b`.
Run `c6286bdee089138e`; seed commit `06029438b229b8fe3cec36f0bbd16ac538381596`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-lent-to-palm-2027/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `a4ea52b267a9251415d9d8a3fcd124f6d6d8b16ad8468e9dbc76d95de64689b9` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `05f23aa35f02eedfe7b4e078582fbb8a77c578acddf2add9a44a4f08e27420c3` | `8716c1670cb073ed457fb9333933ad3e42971ed31a2fc95e1c470cec0c5b1ba5` |
| research | 0 | PASS | `3457a91d0d1e7f2cda1e0a1198fb3de90d51037ca66a340957595dc9a9ad1b53` | `eec7682b4e594a709d6eb79f2b6b920bf66203383c4309dc45b935e4263f23cd` |
| source-registration | 0 | PASS | `53342222ebc44c574d13a269b5bed5acfc473a731030e1d7a25d6fef4570cf27` | `8ae5e3073ed10526ded1522ed7c22d0f6427755204130591973e8bf9046a5270` |
| research-preflight | 0 | PASS | `66f7a4e7f3ff38416e39aaefa10ced4e4b631172510af3047ef8217902a0e0c2` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `3b07d7037f55762c4933cb31fa75cfbef097fdb87da075b8a2ea3d54f014f47c` | `2f7d782b27f8d642a72a743594bf058fae32e92fe2e67a9afa248ac600a9893d` |
| research | 1 | PASS | `92d40f63db7fbfa1c2dd83b78015f919874725d8a0864071722daa8c405cbfb0` | `419f0337f88f06a8a41a0b23fd57fba8614892aeffa09d16236f510dfb60e4a7` |
| source-registration | 1 | PASS | `2162c375c2671533f131f96cba8791b09769b27bf7a9fdfd9e455faaa6116ff2` | `5e4d1cfde8845c9fa07d7e4ec0c144ae7e35b42919bff1009e4ac980a997cc4b` |
| research-preflight | 1 | PASS | `1528c5578c53c4adda518e5b099050201cdb6ad14e5caff970c14b38d234ed08` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | PASS | `443f67260fc0a086d78481847ede8356cf38d0175fe0103238bf990b5f5f24e9` | `67bd6a12720a9b67d2762248dc4ec76f39feb1122a583759d277e6b532067b7f` |
| author-study | 0 | PASS | `aca0ff1ffc28b3f7a7e4ea1509965f404217731b69eb5c37885846727286c92d` | `9beaa07a36df5c5febb78130fc05ab7749ad380743057f4ebac2e1f5cf52956f` |
| study-preflight | 0 | PASS | `19bf04db5f7d3c4e188f25a4c00d554bd350b003a62556fa086d77b1d40541bc` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | PASS | `771f2f25c115bd9cab903b69874a8ccdcbe81febc538525549c1624b7de36361` | `d45910e9922645b2106477ad4b92cbffa76161bbb3f877a0704929d742643fdf` |
| derive-synthesis | 0 | PASS | `d9c1512b6c06f7b710641985756fb289ec8ab9851a5f83cf0c45a024dbcbf582` | `520cd1fa5023e5e3008fd1d53e5bd9db77df53a79b15174b1cda9c74b4123613` |
| synthesis-preflight | 0 | PASS | `9e9443747e346ef985050492445de22e73865415f45fdf784d90ca99b486ea69` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | PASS | `20253fae81facdce43bdb8cef0b3327651efd428ac2c5d67a7f2115deee0b450` | `44d83acac54f74cf1300de2152aafd53642edb375289d738cd977631cb233621` |
| derive-homily | 0 | PASS | `62e9c1cb0294dfbd9fb28f109a3465bc93259efc112a652d40f6cfb6ed26723f` | `3f51d3a0aa8ed168efca9a3e0aebb5a5c1d5905dca27bda07b8c71faf7f872ee` |
| homily-preflight | 0 | PASS | `cd31d21bf2790054a348d0957d36a55c7dce93331cd5216b4b150c96e1551bd1` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `dddc90d853151ec939a28b45cfed758ccc6869e6dded69c967dc1da64edd944a` | `040e5d0fb774c3240cff624d461293e6f1b01243f37d01cee214aed07b4d5d84` |
| build-artifacts | 0 | PASS | `bd62c62f171654c6c746ed4b1087fd9825e8a3264438c5aafd698c9a29318837` | `b41904fa8fdf5603356187669faaa38884ed518973afd0db6f2e6acf92aecce4` |
| artifact-gates | 0 | PASS | `98f67302ea8c1fc4fc68d8040603a4b06f7b83302da4cf4788844151dd0a2a5c` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `7bdd5ea517e6f6babad42dad3c1945c65a60ae73e5f870771c4b74e93f6f91f0` | `cded45ca2420103bc922fdb93621f23bb24e4782962874b87edcca00ffe3e371` |
| web-review | 0 | CHANGES_REQUIRED | `5cf0a155e4ac0011f3e53456c8a4df3f801b5e45c5f7841be3c435b6424202db` | `715b93320b082ea3714645d284b0d09c43ee11b9407f686504ccf81d8090265a` |
| author-study | 1 | PASS | `1b9ed4a5f7abcddb8dd2648ae1c7af359b4a335d6e5d48c1506894d3417325a9` | `002cc9cae39553f478db0a55d938f6e7241d545cc4374ce0c673c0edb6c28ba7` |
| study-preflight | 1 | PASS | `fe4739bde9b16eb6a458fd7c9089afab7a9989f479b988a9ff2316121103b677` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 1 | PASS | `d2051c07a6932c52264a0487106a0b820080c9e464ca03a7d7a910c2acd6e4db` | `f1e0a04282aa0aab3be758d7f990e89f20c9cb302884de600dde58fb49fc2051` |
| derive-synthesis | 1 | PASS | `2e4344fe3a6f655e81753d1ee3969fd4138db659d6914db05ff5a32ad18e96d2` | `da8b61a8c88b9c2bb70e98fb71f35c7109b87901ffbcdc63ee949706d1c24d1f` |
| synthesis-preflight | 1 | PASS | `4fec44b8640168e4219235e6b732a723d01f5181a00bff0ab7b96951b091941c` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | PASS | `b02a008c22ba9aee4d1d574d08d91e0f995b8214e5c756d52a2f3876be05afde` | `3520e6e52a0b2c1c4f53979251eee2fea65d5b1a0cab338f16d72ac2f00253ce` |
| derive-homily | 1 | PASS | `3bc1e3715fd9e4e4dc2b7ee959571e771ac830ab9a62b294d4178c4415b81a72` | `95619e9c713708118ded3a64f4342d3d432bebad476132057d00c7b451e4b76f` |
| homily-preflight | 1 | PASS | `53133021b5a0914c5f6bb34ca635b985e38dfe4df80928ecc3a95f53858d0ab2` | `dd64e18d636bf105c5b251444195d128462ca7f80ffb809f123598fc42bea5de` |
| homily-review | 1 | PASS | `c7e5f260285b8f17b33f813653632f145fe6a810e6caaf25117e12a78440cee8` | `44c7aa6f29139c4b25f89e88880e159aa0909da36578ed5a343e2d730f74939f` |
| build-artifacts | 1 | PASS | `499f4a4aabcc4649e54bf5c58a3e57229177110e6ce896db245484f80bcf6ffe` | `f6fe96b84f18f9196e1718554552a8f25dc4d09497b872e3c0f35f65b9072c73` |
| artifact-gates | 1 | PASS | `000f4a2fc29bdc3a02945cf39de31265fa44643070c663d77f49f1f9b783edac` | `8d6a7c139b783c8489d67a5012f7cc8e3099b15e615f90603c523961611646cd` |
| generate-web | 1 | PASS | `cd5977ac7a2d6433bd4f6daa2f6d242cfeea78f497ac9131785adeb5687c18b1` | `bc2eb7101ec7f81548acdb56c96085b1ba6d6efebc0608df97722688bb02f5e5` |
| web-review | 1 | PASS | `10122352a7296c8f6190084670cef700bba7cdaa558ff2b7936f622815c35fad` | `4889c1b63de4dfb9ba6386c8bc64fe002518055bf5717ff7f83dd81077245cfd` |
| install-publication | 0 | PASS | `7d8900f0185f5cf8aacbc9080f09aa185d89af4601dd5e7dd8d2b63d5fb8f972` | `2677ffb3d009d5f31931e1e79c7fcbaa710ac845f392170d4830457edafeee7b` |
| publication-gates | 0 | FAIL | `1f097a58e17da3174a7bf05d7a09b3a5d47822671e1451214c3cc60a63a48946` | `4e7a8bf156989f310459984c34739e3023c9278e025a72615d7a6da4af0675cb` |
| research | 2 | PASS | `3ce4f001136949cdff064200929b13abfa9167cbf1f79f667652810976b9642b` | `10f2ae0a0363a28249b32aad3271297c02b845fe234a2052c9afc833731b8a7a` |
| source-registration | 2 | PASS | `76c284d2c972e9983fc6c36803243ef9168c3fdad1e1b2a801308fcda453de5b` | `750589a9d307233a4b7be6dc44932964f4f92a41c5d188f611c6c9a48cdf5a13` |
| research-preflight | 2 | PASS | `7b26c8fe71fa1d12fec420bbb630ce5e0f9a307c287b85ed35748f32c8727b82` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 2 | PASS | `37f2c2ead6e44f92b0aca11baa65633946f12ae9be5e407dee5cc769887a686e` | `f70b6b10c333be74e2a7610abd28d535825beed430d4e43b14d3d9088297d3a9` |
| author-study | 2 | PASS | `085f9c51d11afdb069e70a5a92a1cb36cdeae9c5fabb37ba566b6df9dfd494f5` | `7d05a8341f83218225769086a78d9338f0b5328004f0fcf55c25f03e67437545` |
| study-preflight | 2 | PASS | `935bde330a37db4243f1ed3fcbdfda90552f3a1a5845feea2e43c3d9f1247916` | `fa1f37edf322caf9a8086d37c76932f39c21fd61b9e8cb561d319d286391c9bd` |
| study-review | 2 | PASS | `762569d865df11fdf3011048a335ad29cafa20714643862d53d7145cbe4f6088` | `479ae7e3d28e767c719350803ff75e8a99c9fd5fc5912dfb2b8e206a8639431e` |
| derive-synthesis | 2 | PASS | `9eeb100d9913db43b742a0e10f8638215811d5ddbb51cf984e5607359afa6509` | `04b3c87680f9839034fa944255a03803ae4b94b3a8b5bd3c2db61be170c82548` |
| synthesis-preflight | 2 | PASS | `29a58f9ebd496d49485bcac906ed4fd904efafa80f2d78d9c140c0d858756228` | `42a2ff6eb1fbf1e3588bd868fb35cdfcf87527144fff18ceffdfdb4cefa15e04` |
| synthesis-review | 2 | PASS | `266af8964c0cd0bd51f7513b4c7115a4bf2c2684fb0d1317ec5b5fbc0d22d7b1` | `158c88b9c520773bc9cbf8805b650f7fcb8603b833e96565c116ba34a8bb9d27` |
| derive-homily | 2 | PASS | `713a19e1ef5121209eabb0b73c14605a4d479a2fee054782b919361ee2cdbdda` | `e5916f4d6541759a9298d31707f31e815b2e8cff60d1234c59a0e8674600a3b7` |
| homily-preflight | 2 | PASS | `cf3f82ae15efaeca9522d8e1847a23d3d918fcd34ee93ec20566ce9b62d26c1a` | `23f1c17e63456e714c79689645f3e2206f31fb96e970e1fd50342e8360141942` |
| homily-review | 2 | PASS | `e93cf6a47fcab87d99f91fb0b8ba69247e3e7ed910f03ef71603a0ccf58990bc` | `fab8c6bf74f5ed464476fd60f1e61ca1abb0b37386edae2ad1cedb0ce31cbbeb` |
| build-artifacts | 2 | PASS | `f38adad4930edee3858f254ee5e2cde364afc76d99cec3ea10a49d98c24c8eaf` | `db8b0df6dea8b3a49efcce7e9ff08cb04e8ba5c83daa23989b0b5477654a74a5` |
| artifact-gates | 2 | PASS | `90937fe9a43d88e4c69dd6640e3a264c6c7a87e8faf1c1f33c4ca4bbea03cd8c` | `7981c4f2602b3b78a96c2e69320a92b1c660b9f5343e34f6f357f208e80283b5` |
| generate-web | 2 | PASS | `4677b76d463a91a64b587d4124c703a9eab3e46f41feb9d1dad4b4828ae770cf` | `5ac30e58f5e60211192c098f42da2673258cc29aaa2e8f249877ec0dd75bab71` |
| web-review | 2 | PASS | `2e4256de6d010f23bb886f1dceee1b2cf0c569131a1365a3862285cbed761d64` | `13e6cfc4a3162d2065a148f75e4430d52cd897384a262b6ad3e88bf457e50d4f` |
| install-publication | 1 | PASS | `9ee6cb1e68a58d3f3a3789340714331d9e3a73e31dbc88a5e9ce1e5a97f83688` | `7bad84754c0418ff1afd7f6c83ef5de3c87da654de8e2ef4bbb1529dadca47af` |
| publication-gates | 1 | FAIL | `b68a95db875a697248b5168964c51b5cb974e485d1be6570cf7b8b55889cddc0` | `8c3418c9c5862611e3c7deedd341343a681f74a8f12a015b26b7221f9ebc3523` |
| install-publication | 2 | PASS | `080c9c3d04ba41ec68cc85b74b78bd411597a5ef99c96ea14734a9d42737e18a` | `ff3ad9ae637649de262335895b21dc2e19875287c50b9cfbcfacb32777580f7a` |
| publication-gates | 2 | PASS | `89504272401cb47738d98432d0966206fc422091680895502e7dd04760d37450` | `cef66f911aa31dfbfa5d61b58ebf6282ef1eeb606192f127f25d491b812ed0ea` |

The run recorded 59 results over 59 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
