# Actual engine results

Workflow `proper-study`, version 22, digest `bee5410c0b9839497ff043870bd587b2a5e50373b1ad427d4f5fc6ce9e518e47`.
Run `9dee3214bf585e68`; seed commit `bd277f878ee6ed47ba60c5b2042dea2227d03f31`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-sunday-propers-2027-01-17/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `7d2bbe182dd79de96761f26e6866b9bd831eeed33a0d4a011fd1ae2a86f9e843` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `2fd8fc63074e1a884d4c2ba4b6f8926951c34095d236bf819be26bd90e0a3c6f` | `fb7c37c932a3d21a0551c7d4fcae76446d2dcdb926b4b1a2880511524acb0560` |
| research | 0 | PASS | `a6c622fc391a5854580ef8643abcc5fc161fc09df970ad5d56456fed34d655ec` | `1b607f76f0fe103ed93a620f2b1e411f721d5bbf55db928422444067cb8613a3` |
| source-registration | 0 | PASS | `b785baeb3bd4493b471569f05d3e7119a594c1c3be5d39bbe8b61c5b58d272fb` | `fcf23f248c62b1a35a8228617d76474e410b0e21e3cb4968291ee5c5cb14dff2` |
| research-preflight | 0 | FAIL | `5e6f1ba729f9d296849663a7b7f071f5091996f8c6ede895e849882890341d51` | `603ce50b90f800eea46780744ca7d9299eb44cab6466d29e00ee435884af844a` |
| source-registration | 1 | PASS | `89ee39dcc3b56fb0fd50555b3bf7ef3b5ff486b504bdf9c2d134e2be0d415d26` | `bc96b473c3100732e7c05deb989312ff8f76a34bce86bdc23a04ecb267d888b5` |
| research-preflight | 1 | PASS | `0f2b089fffdd8c0a23eae14f20966a949ec15d4d7ceb16bd18b0eb96a1025e7b` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 0 | CHANGES_REQUIRED | `8ab412e3ea8bd9c1be306b43a06f0d1fe0ec83398b4f4c10a1fa3e8c54187ab6` | `fb2cb353260fb0796b8340fdf884d6c8dfd24df7b5f7962ccd81be246699fabd` |
| research | 1 | PASS | `cf18ab72b92e748ffcc3f778e18bcaf2bc5da7a0fb3c19d8c7702eb48171fb42` | `c10dd041d301faa866dc1b81281a8e92132f086a05aede5af940011fdd5de7b6` |
| source-registration | 2 | PASS | `4819c77d82af77be1258064b0748001454a18c2fc2fc27beb9fc78f42b47f52a` | `8f205b2892a231464792e81a34b2db3d2feaf17e25353553c65bc2ab45f2609f` |
| research-preflight | 2 | PASS | `577f5bfdc2b346d41d94ef4a4fd4fb14c12a18fd8f7d8a47973c8a5cf9bdba5f` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 1 | PASS | `f6fb5ab2b5a08fc68d38745a60af2d2e5af8af82873d93a37c7f82a5fb0a4ce6` | `0db2f1c3a0e05f728303ebfe279ade7ee210b5b5fffcfc8d3c973d0978da917e` |
| author-study | 0 | PASS | `a9f72ec9c2b464bd3c7105e7f7ce6d9dde3a04d987c441b6d004a7c21f2c7b70` | `c97821e610674ebbffff0da144853c0fd1f472bd0a04ea870870d3f7b13e3223` |
| study-preflight | 0 | FAIL | `e8774784ca2af8c058a4989ff17814212d25332cac78d2a4c60da389028cd8b2` | `d1d2a288b119689b1c1a43cf8cde3bc7bb80f884eb4bb94d8d4ad173aa9ee461` |
| author-study | 1 | PASS | `bc8661328a5b003758017536eff2f935f36caa3e213057b1403044b940b67e35` | `1ae35fcadbd650b55009ebdf656d79c636810967c4aba7dce5694444ac2088b8` |
| study-preflight | 1 | PASS | `6bb33f24dda5666336fa8611b2192783afb0647f24bbabdd1f157bc81b26e7e5` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 0 | CHANGES_REQUIRED | `3be88bcff3841c8c7bbd09ee44287fccbae0ceaa2f84ef14d20ffdb7d5118bd3` | `95ce85fee84028421e025b70930a5854db7882afd7130fc8c04f04560d71114f` |
| author-study | 2 | PASS | `60d4003687d8eb054231c9e8d5f398e39fe8f390ee56296a408e00b7063c5159` | `db601ed809f1a7d011ec545aa38878a094e610f0123c18552655dbf46f4a4aa3` |
| study-preflight | 2 | PASS | `aa73117a9eebcf5fa0bef5f33f85b6dec7a7ef9cd40bb431bec521aec31d1f25` | `fa1f37edf322caf9a8086d37c76932f39c21fd61b9e8cb561d319d286391c9bd` |
| study-review | 1 | PASS | `c2c420d4ff3f245b41783d373302edc312dd5fae50598124c2c40900989c3056` | `f07884b0ca0500c1de937f3276f0da5359148c9c62d07aab8254804d7325d0e2` |
| derive-synthesis | 0 | PASS | `332038620fe368fadc62ec580208b341517e4c1b8ee38305a83512b8123e8717` | `129d80434fb6c29bb8d3a29486040a79b3a967e6f7a63440c870a3140732b291` |
| synthesis-preflight | 0 | PASS | `8502904cb6fb1bda9db730106017da641be96486a7d393354b82b19db6bebc59` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | CHANGES_REQUIRED | `1f2ca47875bba502fbbcbebee4c711aa06dd5672bda5b6ed5e168ef327520e74` | `a421f73ad52cb3e6519edc99e6cede3c84ec7d666a6faef69a4599654c32c6eb` |
| derive-synthesis | 1 | PASS | `fcd248d87a8cf00a316644e2f034c7b1032f3302e5f85e6364d197e11e08215b` | `9f45fab1fcb47f91253b81de2d4c10ef3c277e6bbff0fa59730bf2cf1d9a47f4` |
| synthesis-preflight | 1 | PASS | `961ea9f824342fa85dc125df274aadc670c0e8f38fbdb443aeca969f7e316b49` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | PASS | `ecc9b222ccbf80c7d801285336d86eb5a9e5a2cbaed8f3e8b6c93c29e760084b` | `1678a9efa43c198a93ae99f8280833b2eca82494efdca1b63e2cd9cf0cf114fe` |
| derive-homily | 0 | PASS | `33a0bd81b057f431f9a6193547bc02f27950b19f9f1f4060502de265e913586b` | `8451265e464c0816014ba5494d226b8d510b690712c2c97398d7eac96bc1b3be` |
| homily-preflight | 0 | PASS | `96c9e7a1382b286da9c6f8c66a6016b2700353fec21d789784e0a4288fcb8319` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `db26d81e1d21a2932889bae0615ec57ad36ea97c14e3519988205ab47d73bc4f` | `3fcaa1121845cafdfb2348189af0f883a3e247e39288c3323a4d96e83449daff` |
| build-artifacts | 0 | PASS | `65a33e9706abce93a2043a72835a2bb7fdb010581f348f995271d30b06406a5b` | `f2c54c357ba70655ee7f5ce0242b98b95cc097638e5b04bbbfd5168a00fb525c` |
| artifact-gates | 0 | PASS | `f1e8d2412cda2474fb5ce4a71db17fa1de2f1649474fcec7f480ee13110c1a5f` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `00bfe991c868d6560bc8baeebf85b61898bfdfe888905a134246c0a2315565ce` | `c72355ab372df309d1479367c6307f516f1dc16e237a39f0ec1e6826cbef0f20` |
| web-review | 0 | PASS | `5b35d383b41dfeecf5601d19d3cf0969f40870c851203c59dc3e28b5bf4ebef8` | `af479d02ae40debff459410d0cd3c3d90379e2c959aee5864aacc013cd25e50f` |
| install-publication | 0 | PASS | `45680f7b914d7c6befaf22650476c2771eaca03c4c52c124ccac0fd55ba733ad` | `fc98dbcd5d09fe542c01b3595f6b8622b3b653ff5a7675b10af05093583b7f4a` |
| publication-gates | 0 | PASS | `d98d0d43e7df31e40e851fe3a307f6fa0ceffff9ff19c4a2c35af2f7529487e8` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` |

The run recorded 35 results over 35 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
