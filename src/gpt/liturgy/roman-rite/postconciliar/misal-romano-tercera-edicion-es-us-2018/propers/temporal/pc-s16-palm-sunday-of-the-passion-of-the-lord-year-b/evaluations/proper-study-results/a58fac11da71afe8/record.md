# Actual engine results

Workflow `proper-study`, version 26, digest `3b524a6d19df5980ca690bb96ab62b16063d814580590c05f30f0272caea733b`.
Run `a58fac11da71afe8`; seed commit `06029438b229b8fe3cec36f0bbd16ac538381596`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-lent-to-palm-2027/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `1cfb7ec00cb2e8aa994a05bae67731ebc0b10321ecc746659432ee71c69148b2` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `046d95997232f9f86a0b06f24104ee470170aeedd68f8a0073a79f4de5a3bcf0` | `df7d68beb8d90e75903a23a7933e6aa17a3b76d7f72fc8eb4acb6f0dff9ec9ea` |
| research | 0 | PASS | `1b036634e43e48f9193dad4149ab039913926b881d171bfee9ef426055eab291` | `5d6f4c0b26bf4b1154299acc89aafd4853a4a5427fb40983129473603b591297` |
| source-registration | 0 | PASS | `ebb34e75ded7471653712ac99e94ffdb2dfe832c72ecbec4691921a58130a6b8` | `8f853318f187e4f8df85c8d97936a52d8eba496935d2f0e18f9178c719a1b78b` |
| research-preflight | 0 | PASS | `d8e3543ac4ee0d0ba8f3d81d5f967fd5ad862d39ce511a3b26be14cc3eb28a2b` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `47b7ac85631c81603d86cd35db56403adf099f82a43a65ce91c908940568ea90` | `0885ad4a0e874991f175c78be8126774497022f1adaec7a6588c2443aa56101e` |
| research | 1 | PASS | `4fb3910772caee486a23a952135106a9dca1a9c34c2de1d86ee66d61a47e8bcd` | `9d54f7a655288075f3b3258bdcec4e57a89309d302d50891666fca2ee8da824e` |
| source-registration | 1 | PASS | `ea4a4c877992e1657132982f371357ddc8800509250283d265b5b1f16b853d36` | `9776291b531486d3156b56a358e8c04c45261f729949f6a19d14c5d7d438e262` |
| research-preflight | 1 | PASS | `6607ad86e9a5e4990728e9ad95e08df8311c50bc7a3a51a68b281a3355db2d08` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | PASS | `ab9e28d83cc18369e845431a3e12285407977e38dc1cada530d58eacb132ca2c` | `4584e48ecd7a756ca41853f942c52b5de9c914b418e27641b8195e14c5d5565a` |
| author-study | 0 | PASS | `c2693b45d179e64d6eb61377f3995f31bf526e1a525b6e05b04d4fd6869c51f5` | `7591bffabc705aabc906b2bda691d75bc942b4881f44993f57d66d7c856f7ea8` |
| study-preflight | 0 | PASS | `01b1015192212b1afcde6553d933e77e7471c8d2af433cc6d057f71b45888077` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | PASS | `8b55df2bb2e36d371df63053ca08d18279df990086fcd4dcda6239229a6124aa` | `52d183dbfe1391fb5eab9685575d1bf7561b8c37e9df255f0cba007e7325e31e` |
| derive-synthesis | 0 | PASS | `2ec36865c84c5fd0b6b0e14ae5d9780c862f2d00f3cfa5a23777ef84a6b3b754` | `0dc42fd363f8d2eb8efa61e214651e9fe358ce6fe66ec804b04fffdef36766fc` |
| synthesis-preflight | 0 | PASS | `67bc5c8398e3427fe1b7f6217204c41a978810c7a8b9080072a61ad287238fcd` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | CHANGES_REQUIRED | `19b8e2b70860529c0b5970ff1089f4da3b236134378638df6237888cb356262c` | `b2cabc8d6b40e4c20606a1c560aeca15bc212085fad9b3d0df39134a4f76d92b` |
| derive-synthesis | 1 | PASS | `3a68494cbb6cac93bdb5c127dedcf155bb56597b5a804ac9e0e3b938f5253b5a` | `5c09c7bb247b887d290b60dba8d5d179c4b0346314d850cab2d44e56b57cd68c` |
| synthesis-preflight | 1 | PASS | `c62423b9619c07ca3c396df119037b94c4ec3e0c99567885f9ef5c9c6a977184` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | PASS | `b9b764dc715889cf5fa5d109b8572cfa6823f03f9faf2197e522dbad841a443b` | `d96de04d9e9cd35af855802af95d0c636eee915d25226b36edb2e79191712c78` |
| derive-homily | 0 | PASS | `3ddd3a714e2f4c6d648a2d17cec0156a55a4acc14bc0786d3ce2489c0e35bfd2` | `232b77d5b96affd42fac0b543c5e64ac2b0f13f3cce6a0fbec1d91c95de8ba42` |
| homily-preflight | 0 | PASS | `99eca2bfb6ae46b8a88882dd21bfc12e7350fda0d45faac7506bad1573174671` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `51fe9871e55a8e623ee8eec0ca5b4bc1cb74a691562d74e5875857446cc4eb59` | `fed1fb8c312fb453621678e2fe8def7713114fd24f873f7ded551c2a5c672cc2` |
| build-artifacts | 0 | PASS | `d0ef46b038b364c7157954fbc56becafbbb1cd71f88f3e0c8b47d1a8854c77da` | `ce4dc9e1f1c3d3d0be12f276ea5507bbfdd7bfa3e5e15081099320b3ace262b1` |
| artifact-gates | 0 | PASS | `24fb90233870a7d91351d666aa5f58c9561fe5e8435dcf00da747559dbb3159e` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `bc59777011f3e4ad68ac0a369086c12316754a91eb703b1093fdb5a6f70d838d` | `cf504472985897f3aea1ee920076a91c34fd40e9eece6aef2329f0e43dd53922` |
| web-review | 0 | PASS | `71eedeccd33125ba86eb58be6a2dff4a791e4e83c850eac1fb49935d77e058e2` | `4c9e8460b87c419819b631113608fb9231cfc01453d4cbed8b4605a22b671a43` |
| install-publication | 0 | PASS | `53f137bc732cbd5e24ca8c75b809a7d53d6e9fbbd23dc23f3e43b918380bc279` | `e0abe4e89d9dda28c9573020c49e139e890e1568c8882da97bd42c35a16b7a56` |
| publication-gates | 0 | FAIL | `bcfbd709c993c87a4158a9738742e7e284f1bdd2e4e100722cb1dbd1096fb1fe` | `4e7a8bf156989f310459984c34739e3023c9278e025a72615d7a6da4af0675cb` |
| research | 2 | PASS | `bc5b2f91285728358240d33ea9fcbdec3bfea49a214d2f4041c36f13eeb62788` | `8600b88e574c891ba9d205345abe9918ed7e26476ec84d3a1f9e70db895e28f1` |
| source-registration | 2 | PASS | `6b08c7814c2e041a7307d6b017a54adca143405e01952bfd49abe4686664609a` | `109aa4ffcd6cea1cfba023c206720909177d31cb1e661b8f0593a0e1a36b343f` |
| research-preflight | 2 | PASS | `a2fd683f83e5323fa3aa99666fdd7c8db3a832c8c69d32b4587839d751e2dfca` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 2 | PASS | `ca92042c0302c45b82ecbbb490bc3f1f2924d3dce50ae2e9378fe503963a5d06` | `c93a5bac00e09dcd444080b7be07001dd808e9f45b0d99cbda1260afe57b9233` |
| author-study | 1 | PASS | `8c801f9a0f34d45be19ca05cc22bb567f0a592206d74bb9b2941d58481e2aaad` | `8c0deebcb0d8a8d5eeb3683c45e146969e945a6c74e9748409a6dd2cb322fc92` |
| study-preflight | 1 | PASS | `fe96c158d0578824f706cfe9d4c7d39ed24a264f61fcba8124bbc1d3f4f12a6b` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 1 | PASS | `3c17b8f19116710557d7d5e53efa41f6a25cb10e7be981c73916def0324c7dfd` | `148c77f698db9a380eae31f3af30c7eed9e017f89af9538917fe5de4535118f8` |
| derive-synthesis | 2 | PASS | `73f159fa478094b41b5c455e55eab979313d15e88fffb35b7539a4042a39a1c9` | `8321b9d8769c1a7bfc8f84cb64522dff1a55b911b4a46a7e9c703006db272bf4` |
| synthesis-preflight | 2 | PASS | `f9fce149964cc2cc5b2b6f2b02acd242b0e7ec699b2ff5f177378b9e801224c4` | `42a2ff6eb1fbf1e3588bd868fb35cdfcf87527144fff18ceffdfdb4cefa15e04` |
| synthesis-review | 2 | PASS | `1fab29a72980d8f64c0c6fdf2149ec775702508ca46d2417b821a46a5339d3f1` | `9ab87d10e25633503a25fa3c376a3343d772e99baee346eab74783e151cbbeb1` |
| derive-homily | 1 | PASS | `eeeb6188cb6b20bec078d851f14c85291004ed3640cc49f21e5fe9e3b59b23d3` | `adf0833311862e76bd8ce4967a05053fd027fc0f4afe626ddb68304bf458e330` |
| homily-preflight | 1 | PASS | `b464c15a2b6c88c381e1f91e39b0f438d6ddb795d875e61a713ee6f878d16c9d` | `dd64e18d636bf105c5b251444195d128462ca7f80ffb809f123598fc42bea5de` |
| homily-review | 1 | PASS | `bc1305b2c12605f3d17b487fc3e4ff428fdef138fb270ed43e22c347192215a9` | `1bb416712c700e5e804b6682b6733c275dae75b4f8457e0836dfdf085f95914b` |
| build-artifacts | 1 | PASS | `37dee28022f3b62b18931b83a1e2bfe369dd4e1f44f77319a908e0151a77c2a1` | `5c444b189d532dc1b3755f3148b28aff01fd253d775475dcd29d8db2d2c44943` |
| artifact-gates | 1 | PASS | `809e764a4690cf47bbfda8c5a2c47acd5cc9d5cc9083b9749b5b74c2624b2ddf` | `8d6a7c139b783c8489d67a5012f7cc8e3099b15e615f90603c523961611646cd` |
| generate-web | 1 | PASS | `93c04de74e75271e2857b68838fadd4dce4f347383e53abd4a94180140b0288e` | `469525bdd3e94aa2fbba2a216b9c464aa69c743f0d5b53584cec0f4f5e04b436` |
| web-review | 1 | CHANGES_REQUIRED | `409a92e9206d54d7e1e4d7c72c58b692048b18df2e404df4c2d64fc7caca5f88` | `edbd8f4815fe7138076a4d8d6ffdfbd0e3009b305a6046bcc5d6bc595937c5c0` |
| generate-web | 2 | PASS | `6fd109d6b22bddf8218694b4738a93ab438cef2d49c9f9f0e4de9cbde162d5cd` | `e512f3ca290837be6cf919a50ee7e8edfd718ec16968cef315034acf01450cb5` |
| web-review | 2 | PASS | `ca305562b5429b490e09ea9e2ec3d34cabf052a405ccaf0d57b8ab096767eead` | `afae3530ec2eb5ecb56a6171608b4d9ce57cbb0592c0998d6a56b5a6e003918e` |
| install-publication | 1 | PASS | `aabe3d01af18f0719ac56e3b67b72328a907af2e64da5bdb570c0040f4c75d86` | `c2e35ca828f7446231ce7bedfed6c814bbece8c4fcafaf3aa8544535652f29d8` |
| publication-gates | 1 | PASS | `1ebe03a752ae233835f8f313697f5b98d853fbafb7dbf7115631d6389bae6002` | `ce997de4ddf26681d85bd5133ef4aaeabdfe30dc81dac9bde2a3d404c28d9717` |

The run recorded 49 results over 49 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
