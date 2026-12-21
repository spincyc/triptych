# Actual engine results

Workflow `proper-study`, version 22, digest `bee5410c0b9839497ff043870bd587b2a5e50373b1ad427d4f5fc6ce9e518e47`.
Run `5bc16b425e0d5d33`; seed commit `c4e81621bdf576e35ed365f398c829b81a8ac9e0`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-sunday-propers-2027-01-17/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `7cdee728e99967eec8ed67f70ac9967bc67a6a05e22428be9c04c6b535975d89` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `ba4ad67bbf69ff46cc996d498032198dd82e5bf5725ab0fbc96b93d17ee8cf0f` | `09c36d8ad3b89184a54c74ad2fd9847dd02e8e5085f5ed523bff46161c948f9d` |
| research | 0 | PASS | `491790dfbda5a4b633c49dd90ab1ae9a1c7f21ab3c1e46e7570b17d4ba860a52` | `4e7203bd2fdbfd51683e400270bee51d1d7eaa7515cdf44c102e2e2cd5a966f8` |
| source-registration | 0 | PASS | `670bd30ae151b05f628e83ffa78739dab47aafecc18b5ad84aa3952da6ddf4e1` | `ca08642372be7cf54c8b6bb0a551b6814defe7de0ffc0f2e51ab48918e953a28` |
| research-preflight | 0 | PASS | `e7fdf90650cc05942323d2cb59210d6eac10e6e750110ae67901f3245a740ecc` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `0bab8967aa761e28cc8c0983d6ecda2ff2c4f8f0d41d99ce0b7d09eec6a80bc7` | `3533fa10756e2b0a8b57bf1be5f33ade7860d3fffcb74a5e836cca9326f5fbeb` |
| research | 1 | PASS | `e6e5c5aee99be87c57929f088c3b016e5dcb676c4069ea6186784708b1cfdd3c` | `b0f51105ce32543d8292943c70d26eae168ddfa5371afd45eecd345f2a7cc98b` |
| source-registration | 1 | PASS | `8d2c197b42b73bf879593422db3a1f16212cb7072c44b27b29f6db225d2b1587` | `504c50ae2e129c8a3cd11da04f72eef1a754de0d1ebd9f0ba4e06bc57c296ea1` |
| research-preflight | 1 | PASS | `7a76e5fb979fb792368fec6558be7b600782a35a6080734a07d50aa23c26e05b` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | PASS | `a03acab31fb263a96bfef0f17859b7d62477f470f8c8299e65ddb4b8491f14e7` | `3e33a4a637731e7e9c0fe50d5308337d26299a6e85c1a1d7eb2cd01fcdef47dd` |
| author-study | 0 | PASS | `7b3125df871d20e68ab477225b5d5c514843c03eccbb74c723214b64d0208430` | `b1cf89d43c16569f5cd18f18279231491a4483d05537d75c9fea8608cf6bb93f` |
| study-preflight | 0 | PASS | `dbe0926b287eb80f2bd2801e5fb1ef4a6c3631c4b03673246f8a98639e6433c4` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | CHANGES_REQUIRED | `70975c9f48d06c04b6105c5d34dee83c93333028701ccbd2164228800c308c59` | `56e9c743b89d861161bfe53dba75709ded89f45c37cd80b6b5b8c4366b999f19` |
| research | 2 | PASS | `169bac10fe159ee76172283a1d847d3271ca4586dd548874cf5e951d8ab06e53` | `4ccc0fae47d43affc6bdfbb403ade9f534e6fe86f4bfa48d4d3c7c9fcfa63985` |
| source-registration | 2 | PASS | `eeb24be52bf4e066db64b0af2bbf2ff90273952d65db6532411dd03cbe0dfb3c` | `6e492f8c1189190491f8b45ea16c95e82b20a897d4d1b9796c0f7e1058de2920` |
| research-preflight | 2 | PASS | `8d1c83da84394c35fea92ce146144dc50d3f20256f7981c9dae21ea2620e0c99` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 2 | PASS | `53b96ea2514ec5b604f776f64e8bd95e07b3e4f3db70bd6ff80b93154a14f4f7` | `803c96a47b517ca52d36d4eb89691abe53832f93570759225e344b952d453837` |
| author-study | 1 | PASS | `1181b9b19b3dd59d46635c3e91e9df311f4a8509bc7290e614314e66a35ed190` | `3bf725fb6663ee3536af559d2c34200bfce1e5b558b2758c8149d6dcdc8d4af0` |
| study-preflight | 1 | PASS | `d95962df945698eb1ceb14576c592c54dd0b9b9ded45436ee0f789999abf636f` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 1 | CHANGES_REQUIRED | `cad8b204b3549dd9f9d22ac219cedd15434bc40a300b1ba7651607c5b9967341` | `b5eb25a22d47933a71378774480ab279541a712cafb89b64eff48d4eb6e7c71a` |
| author-study | 2 | PASS | `04429852f48abaac024ca82f11c7500e70c55d9c3d1723e912138a14cdb4e937` | `4f41b581c7b587956c4f081fcf17d5b9eb9e4627aaf0f87a71991bb85939ad5b` |
| study-preflight | 2 | PASS | `d6a00d2c16a86b0a7b33652c3eaa822f67fccf545796d9b3150c6d45d9a2bf28` | `fa1f37edf322caf9a8086d37c76932f39c21fd61b9e8cb561d319d286391c9bd` |
| study-review | 2 | PASS | `53b20f7d5d7df14f156b1679cb45b4fdfc702cf377690cf4521d225c9acf5960` | `d299911512a2c2600a9d28bc1fa4f1375b83730d4006a93bcd3319ae417db002` |
| derive-synthesis | 0 | PASS | `aedd702b4119f9cea511745579b4aaa7cb854be1ce3ee7ceba2219313cdbe9b4` | `c2f17cde5d13d0249c4855bcb9e12d4466fe07e16eac4ecfd24299d5a21e79e4` |
| synthesis-preflight | 0 | PASS | `2575adb5db130a01a4d33f1a17e06a73723c4ef39735f9f52b3f5594724c63eb` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | CHANGES_REQUIRED | `6f7fde35b3ba67515af92828ec649d61e71bd41bc9e2490cd47916ae5a8cca34` | `7e0f8ef2cff2b6ae8dd574906296d21ab5fd9f6fdbc134d3db1620e874da4e07` |
| research | 3 | PASS | `222539d5098c90124f65d553e9666ead9339c94193bdc0a1aa3a1a62af4ab987` | `7ede2173981d6d03bc43669cf0cf7c8da407d09e9392d8c22cad9342a7260808` |
| source-registration | 3 | PASS | `1a9d071390de961b7d46340b4fa9a3508eabf37bb0c29618d36eeae51cbd85a5` | `7706b12b93e8f3ee7f4163c90607fb1e02be94151fc49d02664b77b4a0d1d4ae` |
| research-preflight | 3 | PASS | `b3dffcbcb2f7545816ec4bde71e463dda7d6c52678eb7cc425e29c9d15b6a0a9` | `393e6dd007262b9fe6ed5110a41f98e20f390d80902c760e27d7615b35658411` |
| research-review | 3 | PASS | `c5f06e0c2e21605ab397f1d0921be78fbe339ac7555e09a1e8125bac7b3b2c87` | `ff8ebb178636794a88f63bbbd0fcad3a7726e21275ef26490b330df7fbd7349d` |
| author-study | 3 | PASS | `7523ee52bb22244d4d5456b2fe96be5d50e6b0a7d0e4e180d92aeb0d9d58f529` | `ce9e0f410f21ec11fe2aa2a86f14c5942af43505e236de986dd49640432ea969` |
| study-preflight | 3 | PASS | `e20cf5445360c97f98fcbaf6b42ad8ba39ea407001cf0a37246e5e90764a2f6d` | `d2e347b6068fe56c569ec03f02e85d8a024348a190dcc3b30b097603c418c8b8` |
| study-review | 3 | PASS | `b5b7085b7f1f6441cc4d72dae8a259f47fabab2bacc1b10bcb05d0f300e30453` | `886ce4f5bdadf26e14ba06e0c0bdd503acfbb5af914ceb3987dc25c1d604aced` |
| derive-synthesis | 1 | PASS | `8bc5f8509ca8f7808bf0587eff3bb57601c63549f7151678733c625bb752cd89` | `229d603bda025640b1556fe5fc39e2aca7cd514bb3de062101284884cf56cb06` |
| synthesis-preflight | 1 | PASS | `4120df8fb5d3bf8105bd1988e5a961baeb5555467f424baa5ce7a8a1579d9108` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | CHANGES_REQUIRED | `6fae7ed38234173c5a86ba7155992d6a3b1df9831b50575b2d2c10f7419b7698` | `d4a217e7a9e6143cc3d1d2b0783729af67823724d283e3ca6e6659d04ac6a427` |
| derive-synthesis | 2 | PASS | `490a53bc8149e370e015f12d60e32ff81a52616fdcf34378c40ce5eda40fc3a6` | `e1a8d083e00f4427c1e0a2fe983892fe2f456b7345a5cc0a8b3e922e9cff6146` |
| synthesis-preflight | 2 | PASS | `5f7eda6d8f4c3b75ff2f41178901bce094c78f0340c8365ad1936ce39993339a` | `42a2ff6eb1fbf1e3588bd868fb35cdfcf87527144fff18ceffdfdb4cefa15e04` |
| synthesis-review | 2 | PASS | `293b5e4c5f175b5da80b72e6342bd479c1697e8b613553451bd4b3aaf96cab22` | `adea1fc20fdd79fd0f348d8fcdb33c1ae9d4c5b5c0b58bb219fc6f60580b18e2` |
| derive-homily | 0 | PASS | `0114851b7966447bde435a3542d3604680051696785e7b309066ba2e65702e86` | `4cd37d2b81f4b375804f2eb7ed3a97f063beff7854b7781cda8715e6ba9673bc` |
| homily-preflight | 0 | PASS | `f91d8ec3b797948ae2c0e8537b1f330d7dcc34fffaa72123d6ade4bdc2753e3d` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `87e1e6cc19a9009de6c75f6472feeebc4edffc1d973774ac365d4210fc2496f3` | `d5120b57ba96c13f0cff00edc9a08d38424e16d457dbb15992abd1a4923dacf0` |
| build-artifacts | 0 | PASS | `d1ed0aad93b06596e75b0f122d294d03e25cde60d71ebdc841b82db41901ad5f` | `d3eb13efbd153a6d110af6e99733fef96114fa3453487a4d1e38717832798738` |
| artifact-gates | 0 | PASS | `c9922a71c84238bd2433a38eefc5377b3021e9f30b952deb68d1624924d98e65` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `6b666a8fe19745b331fef7379f1952cbebe2a30de8efd4b25bdf81768fb17519` | `a6aa7562704ed9cd5483dc0beb58bedc35148b75ca275df40059ded14082142f` |
| web-review | 0 | PASS | `37c2c12da0bf1615acb684699043d9bebe03f1b0075d0e72e36868c2b5381049` | `ad7cad6d85a13253dc9d69da155d878006ad45e386e374b2bc4d2c0fc9db437f` |
| install-publication | 0 | PASS | `132ec6226b84faa1ec94f7334cd927e74d724f791b18a5efa447e1f497319ac8` | `92b8c10ba9bc396f98eb269f4e05411ba31df7e4c5c2bc779e0ffe41d93fe98e` |
| publication-gates | 0 | PASS | `f14dd9593baadf89510cdd06a4bd3380eefb34e3b26550f69c8f882e7dbb068a` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` |

The run recorded 48 results over 48 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
