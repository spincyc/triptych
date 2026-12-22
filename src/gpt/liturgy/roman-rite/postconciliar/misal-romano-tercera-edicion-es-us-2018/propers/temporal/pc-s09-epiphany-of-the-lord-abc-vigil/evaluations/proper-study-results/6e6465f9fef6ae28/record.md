# Actual engine results

Workflow `proper-study`, version 22, digest `bee5410c0b9839497ff043870bd587b2a5e50373b1ad427d4f5fc6ce9e518e47`.
Run `6e6465f9fef6ae28`; seed commit `a03044d4597f76e10fd981314c6e4d6485a4da93`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-epiphany-to-lent-2027/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `e5842d65c98e9f0cc1877b9deedb17a29dd96346b944430e5a3b3db033aa4fbb` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `d27e58ea7042bac5550de7690c677a40f858bbb2353d9fcb11a16101f165c346` | `d1f65050b15a5265a8d529bbe6b55f59b091e8c96f2eedc0f236efaef6b1a119` |
| research | 0 | PASS | `950410f290f9f9368575d632dfe13f0c376fca9ecd1a4df945f13765f1305eab` | `80a6d59142a64373447f7c82a9cf7fad4e4b3f7e3241754949efa98b9fea0b6d` |
| source-registration | 0 | PASS | `ca2fe17cc4508be92ddc5daab125ce2e1142418d5225d2a35c02ba37cc2e4a1d` | `23e08fe664405c038cb4cfa4a8c9dc789295ef4c9f80aed1bc6eedaa43b3b2dd` |
| research-preflight | 0 | FAIL | `008ea257539c1ee74406f58a4958ada0b6d173ff4ad1c989661574af68ceba6f` | `46b51c5a8441e51ee3974b6037a4f015b5ea1ff8a30127164fb6fff6871072c4` |
| source-registration | 1 | PASS | `0b0b1ffdad554f66a61f30d9f62241e53dd79314368cf8b446119e46aa4f27d9` | `6cd2a4c66bbfdf43eb57fb69922cdb5036c0562cd40ec9dc3b4d19ad8a735439` |
| research-preflight | 1 | PASS | `aeec15a6985cb1d4d4831a6275d62c8c9ca2e43edd5546bbc11c273d3635673f` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 0 | CHANGES_REQUIRED | `0cf60cc3b7b40f956859d032639d06d0153923c7e6fc421126cdb4a59d46b96b` | `848c46e306d2f7a2f11cbfad3db986deeabe068260c66084989847a11d84e8b3` |
| research | 1 | PASS | `035a897414e762abc4c8d8ccc16e08f7e553d23e0207f1709909503f55ed74a8` | `484ea1582b786d4db07775a0c2b20f201d33506a41174ea836681404855fa7ff` |
| source-registration | 2 | PASS | `09ba07c926dc9a8bba7ada3d2cbdbf96ab92ebf8fdc745724a5e7764f1edab16` | `e7373a296a0e315829798708e6d81140f5c7fe861c92b8f84d1249db3175fe63` |
| research-preflight | 2 | PASS | `4ffccd1863705896982c8b18385a56b201c52f2af6acd1a23f76b988904d930a` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 1 | CHANGES_REQUIRED | `b3e0d1d7eda2f7f01fc21d79a2c3a1d27d11c42a664f30dd7973b12c8cebb317` | `738b12e080d9f9a25159fa5052422b48336f8ada9e7f1265e9a43e45ac593c16` |
| research | 2 | PASS | `4921a7cae9af1b0d7f42d050fd03a90afcaaa0d05abc5402236437ee636c7185` | `292e0a41e4d7069cf3fe5980b3838c2823835d5e562c4110babdf1057c796127` |
| source-registration | 3 | PASS | `e0dd49f340b4b85061b16e20f86ba8a7a9f5c067e65897aab02388f916b7ab42` | `9c4315e4318d73ef56024486c98ef66952641656dba6e9b491019b242f4ed99d` |
| research-preflight | 3 | PASS | `1650d271f59489d7e5a8c00ee8ec32d3f480f341dc07323dd0b8c33e75533a22` | `393e6dd007262b9fe6ed5110a41f98e20f390d80902c760e27d7615b35658411` |
| research-review | 2 | CHANGES_REQUIRED | `0a4839ecbbbd51bab94fd2ab1f7a46b6fddb5d0a733c295a2af8a1fbc26c972a` | `ab09d2b562338ff4552fa875de2378ff36489f64d9eb0c3d48517f67c067d620` |
| research | 3 | PASS | `21ac967b0c9aaf9b3ee3b073b8f98c9ec3f661011a296d93c3b0b658c93dcaab` | `6016f15c7dbc3b2fb497af561a908cb39880b30caedac51a67970f3c801c4d8b` |
| source-registration | 4 | PASS | `f6df4622210014b9df37ae9937b9165d7442ebc1867d00efafdde2b139390d4d` | `043d804345c5b8ae8e8df260629aa47ba91e410ebe5ecdb3304eb854d18a3359` |
| research-preflight | 4 | PASS | `ddc46446b62505233d3e12a3a9b7a2e7823ad0304b749997d5e67777eddb05ea` | `e382c2437a356bac8bb1e7bbe2abb89025f1f1778ef020b24b0d340e52d90be4` |
| research-review | 3 | PASS | `df2c653a64322a479abf4ff1b81014b894ea894634b2b1a7975325954a8eac04` | `8ac97f13ea8cc4503857ef2d874446bd0f6ba1e5e91f175f07857cf0c4bbdaa3` |
| author-study | 0 | PASS | `ac15739f6c9c1aa07dc57b5f6ae2ea110e937ac2ca429abfc18c825a1cc33981` | `51c6f311eb32bd24bb4dc6521e6b1e744d1c7f26db8901e81fb4176d383485ea` |
| study-preflight | 0 | PASS | `2598fd7f6a855bcd2e72ba9cf1caf5f87f7dc29c9c7c1da62dc37a3aad9d1f6e` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | PASS | `a7fdc71ae975b108eb8dfe68da77d765a5fc9824cd07f46aa3e27d17e99a4a1f` | `fb1f77be844071cd707ac05cedcf4291949bd63405bca521042a5137c6eaa685` |
| derive-synthesis | 0 | PASS | `a047f9e1b1edffe2516e3d06f30208d14c024f527b7c18c93ecd763256f2b12a` | `15ce617d0998c2428aebd7a111507861b97fb25162e2cfc351e3c6e29525b376` |
| synthesis-preflight | 0 | PASS | `0da07f7a4f675c5476345754771d1e46e6980f0478d8bdd5d1139c0c3b507acf` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | CHANGES_REQUIRED | `aefd7c7893ad411e472ac756c51461ed45c349da1848ee60aeca161ee437b1eb` | `c01ae9ca83c3a8d22e35e824f6aab90f75908cca044d247bebb7c15e76894231` |
| derive-synthesis | 1 | PASS | `33ce9f44d56ce373237bcdae7a95f76544091ac68701f3caaefd389ead39571b` | `3634feeaef7444f5392f0d87611622b2cd445f84aa1fb011ed02952b99074efd` |
| synthesis-preflight | 1 | PASS | `3af87762cc205106dc51b3b185ae408876ae1262f1e09e9b515dd9e3c98d2ea7` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | CHANGES_REQUIRED | `a0e5a5486681679b5bf08e374edd08b66de08f0b9a5b8623cc79814532caf80c` | `f54a05af4d8ca3538b440d65f3679d8e08ed9b7fc0847370122b408306402236` |
| derive-synthesis | 2 | PASS | `0f8975b22201f30c29e21ac297ee3893fb7900960a7dd84d591bd943278a396d` | `daa8989dc3e92d1d8dbacd983df3ab277379482c6545f95c22e2cf2a9ace5c88` |
| synthesis-preflight | 2 | PASS | `427e0412c736f59fd8c1bd8a3aca15011c7314021ce73dd2b24311cfcd4306f5` | `42a2ff6eb1fbf1e3588bd868fb35cdfcf87527144fff18ceffdfdb4cefa15e04` |
| synthesis-review | 2 | CHANGES_REQUIRED | `bb7f628273ae7eda493ff85a6d72c3195be8eff09f9a399868b84fa6a77f3616` | `0c2fdd70998a84a275e7becb45bff6821d7d75c6a50028725650e2f45b9a4f0a` |
| derive-synthesis | 3 | PASS | `702c68dcaa7609b4dcf480fa74a4da0decca65d18648e4e504a49d853e65a40b` | `c736c989df041fcd9228036fed1a363eba98c593b047b3640845bcf45aa1f30e` |
| synthesis-preflight | 3 | PASS | `5951702063c15a3b05336dd7ef06a0b8b1ab85214665472a26cc22a3fa422c8b` | `66d3490d62161845be2c67fe2e00298669ead41ac54a2372ab5a71dce0627b02` |
| synthesis-review | 3 | PASS | `a9b9ae070b5e22c5926caf3a168853297bba4f0405bf7d847c803f918b8c13d6` | `f015353b1c2817d89afbc42b4e02407fc04d7fb6152e7ec089011c24fada0f83` |
| derive-homily | 0 | PASS | `b630b590e31554182df3d0ef8514d732552523af14717a1130f024b4b5fffe87` | `357956934ad154188e39b011a12172ec10c02599e3caa41bf309151917c72a8c` |
| homily-preflight | 0 | PASS | `3e4b22d9e4120baa27286033a252f80e2d373d3b21c6cf790b49be892d4087e9` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `d1c6a368fc924a807f3b5f6a5c6dced9d3384ef92d52e8d25c98b5c517158e92` | `cc6f4b093d97b055535a4146a506fad927eba23fd082f14144cfe4b9a35a36a2` |
| build-artifacts | 0 | PASS | `305256fcb33c18a191b16e9b2565a9eb28caae9dce10db204df65b283453d5c7` | `1af3b996200997d520abbd8f06eec0a36e8fcef1027c165ef8b77353f1fe972b` |
| artifact-gates | 0 | PASS | `2a4143078988e4036c66da45aedd0163b59ff614153193316763c52e20565b9f` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `07ddba962cb7f284a9b41e2f68f91aba00fb15ffda6066677e6b85f89dbbee65` | `83b65779680d03a0d452d2f1691d190a1ed8d71856fe48c8e8b86c8233add713` |
| web-review | 0 | PASS | `112b4ed50fb7c61cacfdf31f193e5cbb45f28423c8ea431882059e85aa0a1598` | `fa6a34c5544ea94a8cad630f6e47152c7bce82a7f761e659913751ecbe299975` |
| install-publication | 0 | PASS | `e5f95b17d687bd9527d3f0d089ef5e7e5075202fa45c825e4a24f62bf1bc994c` | `1f86edb66cd653a3ec2e2f19b6ba06a46ce1b9cbc1ffeea6b92af4744473ff47` |
| publication-gates | 0 | PASS | `ddced36a9bbfc22f3658c3bb4b62fd16c3fe58453a2f49a899826c075e5122d1` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` |

The run recorded 44 results over 44 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
