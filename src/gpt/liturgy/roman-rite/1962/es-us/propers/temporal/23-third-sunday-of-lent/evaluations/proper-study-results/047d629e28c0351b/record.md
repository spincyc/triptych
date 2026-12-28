# Actual engine results

Workflow `proper-study`, version 26, digest `3b524a6d19df5980ca690bb96ab62b16063d814580590c05f30f0272caea733b`.
Run `047d629e28c0351b`; seed commit `06029438b229b8fe3cec36f0bbd16ac538381596`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-lent-to-palm-2027/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `f7e085432a2271d29a3882ef8fcd5aac405b8a629eb2cb6a905a5a7a887f29ec` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `bb6ca4ea11efcd927a4748f232838ea0a419c1ddfad44ad466e697f0d625c29e` | `ebc7354d420afc45535962f6a54e0523d1d05d1b25a6222667f56f058201606c` |
| research | 0 | PASS | `84ef492ade7833115858d60c97d11db0d7aa9e202f8a8c5e016a8456223b7372` | `e1e9fb90ba8fa85496d6887d544351af32fa883f584e06ae2f507f0a215a083a` |
| source-registration | 0 | PASS | `6772aad177048554c389add6c2ed17c6494a70ef8d748d3ea0cd2414b7581626` | `1cff193817658e24ac1bd004e894f7a7af30f28ef545d5c643b49fd4e689c380` |
| research-preflight | 0 | PASS | `41c6d024283369ac422fb1466315dd647e7287182c173010a8639b68e8dacda8` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `7353a59c461a827cce61c48338388fa312864ca42e3071b9ad85ceb86c8eafac` | `a891990dbfa932f2e1d0f52f0b15871ffdc4b3e59f17c6899ec3d3de5a298381` |
| research | 1 | PASS | `6d3cb37390fa7a3c511c34a33613cc3e2c98e267c7292424bc7f1d3f2174d9fb` | `2b48b5b725034ad4d390e526ab7c421a7ec09747ab7e2e6e1c462f9076d27d16` |
| source-registration | 1 | PASS | `63d0df35648f95676353f5b9faf9c6abca46b3948e5ac95adc8aa31f6f9f2766` | `d2c03c38980f052827fe53820cb50e08ba28335bc7de00317cf7d29513a26f57` |
| research-preflight | 1 | PASS | `d4b53d69e2c11e951161700c58f6c3ed1328729628dc9b99fc773b91ec45d07d` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | PASS | `e0ed365f7fe16d106f5ffe8e40c629262fbe993d934d76d03dc31d84ae9d8919` | `2d6176c414332db1d8169e86491a7082ab694a84a13ff277e92659fc1ee48b0e` |
| author-study | 0 | PASS | `7c0aa63485715965505d45cf4609d2b0a6bc3976e538802b9895e94f7c486bce` | `822aae521946c8804395f02ecbab030092fe9dba0ab5bfeffbd4a216cfef4f9c` |
| study-preflight | 0 | FAIL | `a3b80705706d64226e71ca51fa9ba826b7ac796c2429c81665e0a3446a07e200` | `783513407d6fb65203cfe0867c8e10bb185c23151ddefdf8f59ba10620043954` |
| author-study | 1 | PASS | `fdf3fc765691677e8b22e17db2cc9d20c2e42335e17870235fc10dc316404631` | `6c892207b0bca9d43336d68bba668013ccae87eec9166310197f3d60244f4bf3` |
| study-preflight | 1 | PASS | `aaa0c335717c98960c0c5a7e384c7a0c966801882c5e782c8df9df1311b0c8e6` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 0 | CHANGES_REQUIRED | `240fc163c192bf6e3af2eace55b700ea50f47720368d325555e4ba96e7ab9742` | `ebc6129384424d2904ce18b78f492781e5dea019ebdd1dc9bcae4745dfd0f287` |
| research | 2 | PASS | `5afad10c5af0085ecf568bbef8d82b49d3ccf6ef54907d0505a41a07b719c4ec` | `bfc704ccb88def30766295bb8cbb76c7836af58bdd5cdb8362569e0a2ae226b4` |
| source-registration | 2 | PASS | `bf51b2e4eabb35860f29dbe03784b803128196dc5e71275be25e8d6ab66c9d5e` | `030b7bb9e404bd3fbd68892c0214d116a25b2fa8cf2357a65ffe2296160a5127` |
| research-preflight | 2 | PASS | `234edab1e993d88687360aadcea1a235a1d1472fc3998ada5e3ea0e2440adebb` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 2 | PASS | `56949b7ea1e54d84f71a93c0f0f5baa591507b9284595d000de8053594fb162a` | `0be81e5d7adae95acc0f53210a3dd42522fa0fafee8f51f97bdbf59a055d2012` |
| author-study | 2 | PASS | `1ee40c644d04952d8fe7982d4de96808242d5acc66747541992942994e300d7a` | `ce5667c7b6052049147fef0f8e397a0b95ef99fe395a3da2444b5f0b731ca101` |
| study-preflight | 2 | PASS | `cca704e75d811eb3ece04b730052fda6a8ea79a0ea6c8bfed0a812ab6198a963` | `fa1f37edf322caf9a8086d37c76932f39c21fd61b9e8cb561d319d286391c9bd` |
| study-review | 1 | PASS | `ee4e26062a7239242ad4c26e57ae4d01e7f1878f9477e3bb6a269cf4a885cca6` | `9f770b088bf311849e0b02afcaae9a3f9a7dd824abbdd17de11aeee11bee8dba` |
| derive-synthesis | 0 | PASS | `a2915cbdbeb4f2eee533c72e9b7db36585a258f4f407ec448a2923b11e715d6f` | `3b0e5aa2139f08f2c090b88d884b26df555f4542b950a626991bcb69fa252620` |
| synthesis-preflight | 0 | PASS | `3b2258815d033a8ee07375ee9a9c2291f0e9c67feb783343198ec1a14e254e64` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | CHANGES_REQUIRED | `8bb298a2feff8f6970850dedf7a9975afb67cdb8354365cad25154db7f139f32` | `418542d0d3f07eec4ecb12c79367f495846f1e49e8bd47f1960c2275ac5dff04` |
| derive-synthesis | 1 | PASS | `d43bc09b08d1fc6fec93aa29acf5879e3e3f7c2f83668602f1083822ff7a5b3f` | `1e916c5569c505fa2a7b98dfd86e8ecb31b7e3f105f7939eff63b815e351963a` |
| synthesis-preflight | 1 | PASS | `9a2164397dc18f44bf63402bcd2c78af739fdbb5b5166269b930740172d7475a` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | PASS | `76986d51f2ece3e975a5ee7982cee37f0955f587d960f76102770de574990d2c` | `4873d531984ee72c8ea3f20812acad517e9c5b50b983c5bdd73bc02b702040ed` |
| derive-homily | 0 | PASS | `ec43f6f6ada7fd85c4c2e34bbc0d7e88b75605d7e7f61a6c0c8f94d064ee7e04` | `6373448db67a963122d1659bcfb968bca975cb697b6ee40eaa1f8e2a62ce65e5` |
| homily-preflight | 0 | PASS | `78ea87ee3838e0ac076b81c5bb68e88007b81c1421a6498d907ec68d1dda10b4` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `c1f1252e145afc2d6e15b86e317637058437fbcb22570a6e9de3867517580362` | `01d89e6c7e9dc01895d2cf057106b9a1f5a5bde6091b76afaa805c1514d42989` |
| build-artifacts | 0 | PASS | `bcf9b0d758adf317b3b73c3042aa75c73255d2ba83444db80e89a108ebd5aa5f` | `0358b515894a8c28d9e78235c7cf7f45bde878d3c62b50a53e2c8cc1f6c4463e` |
| artifact-gates | 0 | PASS | `e0cd1e43218e3148adb06f00b5e66964553404698670ea718861cc7c0386fd82` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `35409bd147adbe4f0a8c45510d6861c03deccf9e244372c7cdb1e05e7a79b01e` | `f8a36fe56c84fdc834425b311f0f55cccb8df5db7a5f079312637fd7ed98fbce` |
| web-review | 0 | PASS | `b22084fa50b9458a4595f0adbdfdcdb1b6a14a3f586e4d6b9d714f378a9efa70` | `848be71ad84b7f24111d7c7e5394338438af8cf754422f512a0e23aeee4633eb` |
| install-publication | 0 | PASS | `18966a5ee40c725e8df6f0a159c54bbf2b1d435b5a2ea47dbaa646509cba9660` | `4dc9e2f85a2e558f5e3d86ca7ac307e6efe021712f065ff050c2af52f1da405a` |
| publication-gates | 0 | FAIL | `12596a21adc405e857ad167c716c01f00456d6ffd896c8176db47e63bb835c0a` | `4e7a8bf156989f310459984c34739e3023c9278e025a72615d7a6da4af0675cb` |
| research | 3 | PASS | `c93688f3f54bcee922c6e7f4dae99c7b329ae8d54e5afc045126c2804f67c887` | `b04a5553c2f699b8481548198602c2920936bceb4387df8b319f3ac4314c9e69` |
| source-registration | 3 | PASS | `3f8aad35d6932aa1897b6be017421b641f30332bb85f146df67e74f8a57807e7` | `7bc769d5a978724ba9414d2cfd3173fd1a5e04da93746c52966dcf8c2f296a2f` |
| research-preflight | 3 | PASS | `6f358f57914b28faaa4ff4b460ad1a3af9057e12d0f2b0445d42edb19a0de799` | `393e6dd007262b9fe6ed5110a41f98e20f390d80902c760e27d7615b35658411` |
| research-review | 3 | PASS | `08897facea3b8046359d9ce1b646b92a540155c0df97657507c657248362ebc6` | `a34ee4f149e449d6bd9a4ee859370e8c0befd48364390b5d7657451071c020c6` |
| author-study | 3 | PASS | `55cd1723562b7981ea85d40cf4a58c7322882c0978668470ec1e82323974b2b6` | `42d0a0f1d676a0b63001d2383f9263b67fb398c0e2ee505d3d76f1dcb5cd0c6e` |
| study-preflight | 3 | PASS | `85ba775108298669ffe61bb7686d8a5770f7865d1debd122c89427f7f04b3f80` | `d2e347b6068fe56c569ec03f02e85d8a024348a190dcc3b30b097603c418c8b8` |
| study-review | 2 | PASS | `2a0010fc9e6dff6040677fa930f4471400f6334d0af66286e66b9f0391d56c81` | `962a3edb9458050851ed336457ad33e16073b3d414a1e8e4f47617b99e92b1b7` |
| derive-synthesis | 2 | PASS | `bb99fb2ac400da0bf0c71fe82a343f4a605ab51749272bc71f36487cd05316b0` | `ea0950790f9345518c8d14fb481627ba4057c3333721b0f447716360bc4be01a` |
| synthesis-preflight | 2 | PASS | `c72fcd84b238c830c77e455143a329f312bb28e881cf0f51ac14c7dc84ad9b11` | `42a2ff6eb1fbf1e3588bd868fb35cdfcf87527144fff18ceffdfdb4cefa15e04` |
| synthesis-review | 2 | PASS | `d685483eea2d7412432613a2a39d047a8fdfd5cc986447284bfcb66c0d8d667b` | `fd389971653afa81511d425cd6b53ddae46d2fbe4bd117270c6fcff9bf5e3d73` |
| derive-homily | 1 | PASS | `da5d37e9d08918c6889d50ddd065c92892d4621bc091afc2fce8b6eb76a2fb64` | `cde835ae443ca273918b97e33394966929edfe9580d691512a8aff943a057854` |
| homily-preflight | 1 | PASS | `25c92f10b234386e4e5e5c99956efb810bab58717924076e52c19b06fa2241d9` | `dd64e18d636bf105c5b251444195d128462ca7f80ffb809f123598fc42bea5de` |
| homily-review | 1 | PASS | `f616fa05f59eefecf0c05ebc55f315e30d9582c41588b2fdbe4c795df8aecd4d` | `eb68950117ea651c3fdbcb8ff9d61a75a558e42a953c73c05c66360d35ddb138` |
| build-artifacts | 1 | PASS | `5359f4f62497d8cfa292d66806887be13af9fa4b32f68957e93e6270ac680c4f` | `6fbcc80d9b9a94d9329a6725e37f44aa36fbf3d48fc8e0b5eadebbe874731c11` |
| artifact-gates | 1 | PASS | `4a2875fdd40e154e02cc68d236266ef544c951a0fb4d7c1b57ce373922871525` | `8d6a7c139b783c8489d67a5012f7cc8e3099b15e615f90603c523961611646cd` |
| generate-web | 1 | PASS | `77a9e8d28480c009f622ccad228b862cc45abcce75f963ea914059353603f2d5` | `c6363dc985c1428ed1211855466761a46f0b4808aa7e1f685ab3fa8708100482` |
| web-review | 1 | PASS | `0398c86a40e402ddaf5ccafcefbd276788d736a8011ac7a1fcbbd32461e1cd09` | `08ede04f7ec125b0a7c69c60bf3b384b7423b9e3aaf0b0777a4fc8bd85eff2ed` |
| install-publication | 1 | PASS | `4d28936b832998bdd20eec83b51dd72c69ece95efc062f104e20c92bd1b86e41` | `88b69e292a81083d71ad47bcba4f69e11b76c658977ff62c061bd28f1bd50f35` |
| publication-gates | 1 | PASS | `6b840be779feb862ca8b96a8323bfcec00d84a43a85cc078a65f9cc168a35e34` | `ce997de4ddf26681d85bd5133ef4aaeabdfe30dc81dac9bde2a3d404c28d9717` |

The run recorded 56 results over 56 packets, all of which are preserved verbatim under `packets/`.

`interventions/` holds the 1 manual intervention this run recorded. It is unencoded workflow debt, not an acceptance.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
