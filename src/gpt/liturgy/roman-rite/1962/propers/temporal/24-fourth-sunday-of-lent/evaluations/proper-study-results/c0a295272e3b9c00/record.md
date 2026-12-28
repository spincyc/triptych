# Actual engine results

Workflow `proper-study`, version 26, digest `3b524a6d19df5980ca690bb96ab62b16063d814580590c05f30f0272caea733b`.
Run `c0a295272e3b9c00`; seed commit `06029438b229b8fe3cec36f0bbd16ac538381596`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-lent-to-palm-2027/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `000027f200abbce01ae90db0c66d9ba2910d4d8c5be1619c597af3d1aa066a13` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `bcfb1ea6e9a0b97fb4c4356af2c93b94ef4214b872356058e47fe74667855fa7` | `a5b954b24337086bd98b209481666cbd533e2ddbdda919018e349cfd25cdcd0d` |
| research | 0 | PASS | `6a96a5ba73728de292e5402e25faa726de859bd09caf76cd51904e712e32a4fe` | `90f914599421ffe2a00df92f270fa6f88b9f30e0d2d5fbcfa6e92b093a8e63ae` |
| source-registration | 0 | PASS | `affe09d9d98d11898507bcb14e340b8c06edd89da34a4921dd7e04fd28573244` | `af090f0cc76f47ef5e332caf82e0eee24d495760fce50a4b169dfc9faec0fa5b` |
| research-preflight | 0 | PASS | `f305e536b1afe4886105acae0d9c6d8d1d3f9b0f3683f42ba471c15831417779` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `3a06aa40310db57b38465eaec7ebcabe7f3e0d2b194fe6fe31232f06b89c2ae3` | `60b5187b019d97ecfe9fe437412cd28b3caff0170907d252517b3fc2826855a5` |
| research | 1 | PASS | `2a94d7013e0e6e62641f165bc852aca11111b6d14e1a2eea2468ea13c258ec0f` | `2a9397778010e0db411b47e9e501b0d8ab9b72af9d9db67f63f251571994dd48` |
| source-registration | 1 | PASS | `1eb6f4fb2597d045daf1c8da439e1b9818b2769d7b63006c4f035bdc1333e962` | `6ef0827b50d440ca178d125a8547aa5710510ca56eca22781f1410c0a2e79efe` |
| research-preflight | 1 | PASS | `054f570620a0232b1863a59743d9b87a3753e5505287d80cf1ef342b7c70f5ce` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | PASS | `59d6df7869666ebb79db0563274651ec9aa028ec507453f91705d5f55d617f30` | `5fc060feff68735e33c9a715791ad86443900db96548605c7343246a10e8cb00` |
| author-study | 0 | PASS | `4d54ea5c75cd0ab6bbf7276bf8d67a8eda3635821994906f73d3f175765ce1fe` | `8287b06b7de765eecb2c5504f52f61d5ffb3e0dfc69caa10c0060956dc38b2a9` |
| study-preflight | 0 | PASS | `cf4b48dd09e871b52f8b403a934c907cc87e875e051c322a9f8b72a94b1a9e8d` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | CHANGES_REQUIRED | `dcc8440436577becb0561c0482b20a9ac7ada7d705895adefbaa9a1b9e191a94` | `c431a71702cd1bf6ba0d00b03f10380d2886369fb8fc0aecd6dffe28bb8253ce` |
| research | 2 | PASS | `e500791323d6574103fb16ee201dbf1f9658da676db506ae3b5dca8bcf3eb23f` | `f5870683bfac2a368dc9c73e6a4e7d70553be7d03eb9ada4e72c8f4ec51aa15d` |
| source-registration | 2 | PASS | `8e0b858da1168a1d3d643da368024bf0e778c593cf32abdd4f7bf41c6be04620` | `27c0353111da4576544eb54a106f9889256b2ce3eb526878dbbf53b82552da5b` |
| research-preflight | 2 | PASS | `c46cde0d4e9c72a0d7a67fa85e1995558fd973ff593ef099d012dad464031f2f` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 2 | PASS | `cddefee91c4bad956db7e151a3fb34dc9affd853b67397ed3b6ad423c481ac53` | `35e0be0937867234ef9d6dafe9a9ba859ec18ae7e7ba0b994bf9dc1e73425567` |
| author-study | 1 | PASS | `bde625d6e905b644982ac370522e3697f2bc8f29a9b8a124a238a2a3a519f922` | `8735ee1dfd583b7e4d7dccf106b47e460397827882a7a96867ca1cb672ff7d2e` |
| study-preflight | 1 | PASS | `a705368057eaccae9aa0066e72742dafdcf7157c2a6c03edb821c75988210f92` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 1 | PASS | `f2afc0908a36ac332a6557473cddc6807f9cd5bc1ffdf4460c30ac402b817d16` | `f67ce4187ea6da13572ae238eefa9b2ca9312883691d62edca91302296b1b678` |
| derive-synthesis | 0 | PASS | `ba6ee804e05ce6c543769b6c19744f9ca20ed52fe546f6128a872eb82bd47588` | `9c5ab25b65ee3db379acebf1b1b662a590738e5960d4794d589be94c0665ba6e` |
| synthesis-preflight | 0 | PASS | `23eaded5a888e177d8bb7e02478d8e437c6e02ea1012a160eb80fc91e068ce52` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | PASS | `ddb8b20565da823efc7a96d3e48a46bd4d8013614e2e893341ecd644ecdfdde4` | `be519864b3ee990eba0e099114d8c09b2f21d287bfe5d2c2de8704d89381e2d4` |
| derive-homily | 0 | PASS | `cddf281f00774cea213aea4b91031dbbbfbe25d8ca2ee9adb5340d18bd7ad669` | `d4ee32acc94b16d0b38edff6a63621afe1c71a95adc0f9e4a086d3d47dde2ddc` |
| homily-preflight | 0 | PASS | `b97bb14ab9fcfcbc97a26a0836a7e814a59b569be2ead06b348a112b355127ee` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `21fb0994db92a5fa357cb672e1a8098ea123128c8ecd2c97d2414716d91381f2` | `194e1ce5ccbf94540bb047eb6740717b8f9561e34e3357f08f5189c4f2681328` |
| build-artifacts | 0 | PASS | `b14963e7e6f7b127050b00e869fb38b04c26c8fe119c070a96320322a93b6be1` | `d2a7294f6ed7306a87b16dfad5fa519724191ad1d985010e2652fa77527d69ba` |
| artifact-gates | 0 | PASS | `9da3cf19ee2693a7fefa5d3c885f59456dd54110c8009fbd6779e6c7602b9f97` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `413100ea1ac7df96b5dc19abd76a5491a5e9d48fc69abbd3e63d6c66e64270c6` | `d7689ed1d07c1e9c2729290e7252afb3ac6920ba8cf213978bc0d8c0ddd8592b` |
| web-review | 0 | PASS | `ef53c5a5e0ebb07a69616a0f020477f4a231798211315df0b02eae27d4b4fbb2` | `c184832f5bf0051eeef0746f400672cff50c26e588cdeb0b4ccaed3e63254e55` |
| install-publication | 0 | PASS | `27fb789d7f6ea4391f708f71cef1d80c913b3bfe3a79c80879b360f236efd23b` | `ddef3245049143a6909ee7770e3eaed2902f9c834a6c74e50a857bf7da871182` |
| publication-gates | 0 | FAIL | `989663a2b640aab70509e18949d50e13562aa2253abbb1e9eb87c8656f7cd0cf` | `4e7a8bf156989f310459984c34739e3023c9278e025a72615d7a6da4af0675cb` |
| research | 3 | PASS | `bc3ad8bbf65fb788d1215fc0286e19399f8af59f0e63d733f659b038ff737edb` | `563c71fae45219a9bd20a55a0a1cf1ad4dc8ee08952ed5a09e59b926564b9e01` |
| source-registration | 3 | PASS | `3de16c40edef04e72f64885415a934a19094c0dd01db770fc93bdb1263e0c261` | `4a185fd323ab41ad3f24ebee50f3fdbc83fb69506500baaee01b460a92b2dd60` |
| research-preflight | 3 | PASS | `fc2f173c477a259549088a7be5bc3706e25d22b8046aa83db53ee7a7b7d85449` | `393e6dd007262b9fe6ed5110a41f98e20f390d80902c760e27d7615b35658411` |
| research-review | 3 | PASS | `147c2022c30a2e8a3c83bb3413d4632a4ca04c1b5309118324ad745c39bbf963` | `e87e81c645a6681a3dcc299450f057148fa8f127c9b8ea569bb6b4531fb444f6` |
| author-study | 2 | PASS | `89e992d119fe258bef740bc6c387f47ba4c2c9288cbd338c9aa7b8bc5d4f4949` | `3ba43d8d68d855456bb1de5d3cf2a239e170993c9d08e965470a6974747974b2` |
| study-preflight | 2 | PASS | `662e3c3a872b903da697d23016c12b6219d7a2a93eddce9dca4f8c463f91bdaf` | `fa1f37edf322caf9a8086d37c76932f39c21fd61b9e8cb561d319d286391c9bd` |
| study-review | 2 | PASS | `6b02c87af37e5f8d60162c650cfa95c0996b00f4090eb3cb4f8aa7200cce0323` | `9cbcd82f86a3e1e6bd6b3157df91d7660e6ab04cec73f6a1d73b95c2c490feaf` |
| derive-synthesis | 1 | PASS | `c99d5a5770b14219052e9dc34581060819b9d826deede5dc75745c65300470e7` | `ba0589f989c855b094491a27b468770fe247d7671fd2ed918b67716d89bd1853` |
| synthesis-preflight | 1 | PASS | `2f39fb217b6b9c83413ad4233aa63c1e1577691e5fc3203a3ac2f1a9ff128faf` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | PASS | `e7a43da9dfc9f584d85394bbacf58c09c23fd2744c9f13d464ca8194238c3500` | `6e38147d686219336b7a84c0c1882123524490085862d89fda3db40dd0f0fa52` |
| derive-homily | 1 | PASS | `4cc9618a3f55ab363b014b2b48bcab1ce3dd6b5cbe02162caa7a307790753d4e` | `5b2a917e51a17172dd9a1fc761324048e2e602d1983bdbd7f8c27cdd0df40974` |
| homily-preflight | 1 | PASS | `dc077ed3c41324b2e1f938eadf71d448c9c45cf65c0393884d1b4134307a57d2` | `dd64e18d636bf105c5b251444195d128462ca7f80ffb809f123598fc42bea5de` |
| homily-review | 1 | PASS | `0f1bfed975733f6a3095196beef37c42879fb649c4e64557e982a28e9e9a6a1b` | `1bd7cde020a16da17c96a0efee02cd169dcd30802868828ac33825a2e253e625` |
| build-artifacts | 1 | PASS | `f138d7701187ea77c31b5bee6b80ed69113e1c6c26f7187e0c64ce86a0e274cd` | `9762d02ba9050ae5a73ce433a6f9f08e32e800880f583396097ee82741290564` |
| artifact-gates | 1 | PASS | `90f2483621a73b2acff7c2dbf931d4f12d53b2663f4c56e74d0bcdee8a30ce85` | `8d6a7c139b783c8489d67a5012f7cc8e3099b15e615f90603c523961611646cd` |
| generate-web | 1 | PASS | `6eae80a34596284f34ea50696fdca050084d9197e6f97eb8155a66d5596c3fa9` | `665d429c7c84395d9435cd4d0c4042949beb16e0510819d257aee3ef37521afa` |
| web-review | 1 | PASS | `845502e07ef8fd04a79dca4745b130447f2a6756f23bd7db8ec0a72a9db45ace` | `aa5b807cae113a163fb3ee77f5740cb07e24d5d548365c9f4e28da325adaf7e8` |
| install-publication | 1 | PASS | `6cfe39344c3ef65340b1f010e5ec6082fb8d56a59e649f184bd59613ec5dba53` | `77e642dbdb3d9a987182e8f52dcdc1997531896042d1118749d6a99d24b0bf52` |
| publication-gates | 1 | PASS | `75420379da712c2fba740dc7b5e725e93070b5bbcc0e05ad194fd3da71152f8b` | `ce997de4ddf26681d85bd5133ef4aaeabdfe30dc81dac9bde2a3d404c28d9717` |

The run recorded 51 results over 51 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
