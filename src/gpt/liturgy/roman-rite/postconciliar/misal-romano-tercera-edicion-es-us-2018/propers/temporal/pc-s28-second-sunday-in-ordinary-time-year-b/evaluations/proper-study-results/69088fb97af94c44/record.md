# Actual engine results

Workflow `proper-study`, version 22, digest `bee5410c0b9839497ff043870bd587b2a5e50373b1ad427d4f5fc6ce9e518e47`.
Run `69088fb97af94c44`; seed commit `bd277f878ee6ed47ba60c5b2042dea2227d03f31`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-sunday-propers-2027-01-17/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `5ea944f387ef16af82ff716ccb6a55fcf5938e87e15b9dcd29830503d89a13fc` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `468c7b7084363159f59e1d9926252138901d071c9ed84bc7f6d579c1f118d4b1` | `a4e2503ff13ca99c79af247f4658bc41e60ae99315601ec78d4c1674d689f701` |
| research | 0 | PASS | `47de5582b33692a95864d01451cd4477f43f2e2dd3e5f2cf6d2f2edbba0b77a7` | `e2b2ee7f97b7005d2720f99df885717f6a32fb5a19ccbff05b8e355f369e672e` |
| source-registration | 0 | PASS | `423dc774e1ec80a8c4068ca9f20921276f59228380154bdf78df672faa89c524` | `0d74a20c70934806116de719c63d86b74ea14a28c0ffcaf76aa18bb464d31fb1` |
| research-preflight | 0 | FAIL | `192a723c8c05e6fa9e6020fe081fbdcd38bb2b1cc07d01352211960b16d870d4` | `603ce50b90f800eea46780744ca7d9299eb44cab6466d29e00ee435884af844a` |
| source-registration | 1 | PASS | `c988cfb1048e628a1e3dd945a3087c2d2f7ca42bcd0c3436913fa6870eb23a26` | `bc6469b028065e33b87628546409de5f0897a3645961aa6916b860993d24d4ea` |
| research-preflight | 1 | PASS | `93acc3d39f951b9df2f4d96f4de26f37fd628d7251fcb06e40e4b29cec7e76af` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 0 | CHANGES_REQUIRED | `def0642fa9d73a2e3220d9e4c75bddc2ac08610879e7e0db088c3d1a0820bbe1` | `c9e01a1cd53d64185e3398ae6bc98b79c6e4b6abcf7e8597b01d814274d2185b` |
| research | 1 | PASS | `5d7975f4623825d85466769513528c4cb64903eb9216b4af1ed15c5741c7a0f7` | `4f95fc7152bdc4364fe6876ff3a4f20aeacad02a91549fdc66ad45f57d442e38` |
| source-registration | 2 | PASS | `4217100092bf8c4db1552f6201f5f4b8210d93f78f8d280ef358d4198f4fd301` | `eec501d54b372d0fbe8834f91ba5e714c4b084f813b4b4f9de1b77fc10d2dc0d` |
| research-preflight | 2 | PASS | `965b950ef5541c50484d25b240e80976decf17fc1899e763114d0a3aebca69bc` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 1 | CHANGES_REQUIRED | `818dc0a0b016b3b10802c6ae98321c69de4d6494431cbcaa901d66564c1966c2` | `5c236116167ffb8d20e83ac90eb67ad062676f6ef5ef130c8bde281f78a420ac` |
| research | 2 | PASS | `494834644307002198f68edde35970c581ebc0961b526e8b2e13b89473aea0dd` | `5b7be48b9778dc95ae07b1e01e452bb8f3e41453d1fb7806665f91e9c051e705` |
| source-registration | 3 | PASS | `ac2d5320bc6df90bf41d6733b501c2a3ca029f3c31ab350502cdd9e31f8aecd8` | `c16a89499bff2c2f00d70dd097d243dcaf89287e6ac3ae0764966be6b792807e` |
| research-preflight | 3 | PASS | `aa6fcdb9223813a6935868490e2304a1c0958aa6c2a6d824c1c4ac639b3a91b4` | `393e6dd007262b9fe6ed5110a41f98e20f390d80902c760e27d7615b35658411` |
| research-review | 2 | PASS | `eb7091395fe5147172380a99d5f346f16fc589c567f74f57e250d9bb66add5ad` | `639e45a9b8b57a6038337e82f4e6cc40317d158ee363773a9b3a516f594a3a1e` |
| author-study | 0 | PASS | `1b4e202fd613a791504f9c04895d164b70d747ef4b0a59ce3e0db7f677a43017` | `32f19f3dc442a15b2fab079ecb4546443a201df78046ce4c65eb92e99c720bbd` |
| study-preflight | 0 | PASS | `ef0f32281d7968a905de8cf0cad5b14e36821aba4a097c7cb3497ec49461dc3d` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | CHANGES_REQUIRED | `4b581b1a2a4e653ae96ce747c5976344237d6ed3939d45b2d0828ef8c695e3d6` | `f0aeca998abc57fe91c10b50c22f7c0a59db41ef8e56a1e341430c358bf59011` |
| author-study | 1 | PASS | `55a31df23bb70a36d4e4e68d46fae661234869214d0b15cc895e6d3561afd11c` | `2b3bec6fdee9d80ee809f101ac8ba11eddb9967bc2dfd352cc1ce65a235399b2` |
| study-preflight | 1 | PASS | `05f194380e049aa33064ffc323b3691b218f3e9b2243a0f26ca6a60dba7f8f23` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 1 | PASS | `d67027936c118623df627279598012bc34cad4805cfc5bcc170d04d1e59b2ae7` | `c48c1d0a72b0ec1a6c103744f80bf05b3abd28b805fb5f43bc9d6a9998a4cd6b` |
| derive-synthesis | 0 | PASS | `46a839e80308f637cf92f9d698131a63c5131422d9e60e4d7d364ad89f002ea1` | `923d9a7b792867e216a122d12cac5b837893d0aa6fe96791b3cc905117e1c81a` |
| synthesis-preflight | 0 | PASS | `99b86c9e2a62b7867413e777fca48b92308859f4bc5b1b268eac7758a7d51fab` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | PASS | `e1dd17abe42d8603ada5ea6009be2455c444b8322352d183f1187ff98c66845e` | `2bed070ab415e936726c47863794aae5e068221a0ee277b16a2e10bde9b6e715` |
| derive-homily | 0 | PASS | `8900428b884cebf2c0878b249086c8591d04dffa52341700ecfbbb79ec525043` | `e3ea1eb94d61fdc6bc5cc217fdd1423efefcb3b1809f41f54a8d42edf2429fdc` |
| homily-preflight | 0 | PASS | `9358054259a680f1947203d3b07b37c9825d06fa08ebdc3d9978f7db4090d5bc` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `70ce510f6527560d282b1edbb91c15b1fe2bc766ffe0f3783e36d12ca48a4e4e` | `4e0a7378371dbcaa9dcb1d72e90170a172cefe6a6552b7d257c92bd6ad445798` |
| build-artifacts | 0 | PASS | `c070d6ecd4f6462d44bee08b0bbc852165500bfb5c45c8662bd18bcd7cbff4ed` | `9c8e4a6b91a6d8866154d2c14a3a190147e6b0149a75f9939451554be1d5d53c` |
| artifact-gates | 0 | PASS | `7d5cbe3198aeaafe4a4d633e476ce24e1928257ea64cb393cbf93b7424e43c0d` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `066ba931e02b90bc38842fbb52875348099cdf96596b00bba01030b79ddde182` | `0208e26ec8ac68a31b5993345d4a13c64776ebd2e82ea6777717b1dc8eb78086` |
| web-review | 0 | CHANGES_REQUIRED | `4b7d2ca842dfc0e0da7285078a3aeaaea5f4386028569e5d726c35bc387e6b64` | `dde131211caf3a10ef9db1ca6b7879400d031696ec09d008e41ec60e86f13d17` |
| generate-web | 1 | PASS | `e93922c17344a0e33b73d2718955a94e05a485bdd3af65ec66c79033624637f3` | `48765a90a15c61e979a8a7ace81e2bd586a605cc521c500c7485e888647037a9` |
| web-review | 1 | PASS | `4bde0157f761162522a8884ad2c6077ced53131d94b7c1326e166d424eafb8b9` | `84734e93cfced06409552e29fc127e8618591f72047fa54822e32df48b9a3241` |
| install-publication | 0 | PASS | `4a29ba44f2a2a536f200d47f981fa0314e947cba99c9df0c157eec8405bcf9da` | `ebce19332bd17058bf6d849457bbfbca04a77d154b62dac11bb8d49e063fc3af` |
| publication-gates | 0 | PASS | `6716dd029e64bdb59b9511dbb72d41dd19a84ead2b28d429373b5f3e663376de` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` |

The run recorded 36 results over 36 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
