# Actual engine results

Workflow `proper-study`, version 22, digest `bee5410c0b9839497ff043870bd587b2a5e50373b1ad427d4f5fc6ce9e518e47`.
Run `e30a64c71ce13234`; seed commit `a03044d4597f76e10fd981314c6e4d6485a4da93`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-epiphany-to-lent-2027/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `79f9a4204ef175007b23df5980d5b732bfd93f78535920c82c5a6b1dd563a0aa` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `444c41c76e22121a290747868c69b7c8b4ca166064a26a582b9180f92bf636c4` | `dd1963e4855dbd1e7a0652f9c1c436e56d09bfdd7e0c6b9c3d419fa00938a125` |
| research | 0 | PASS | `7b959110cc1fe1c3202c1dd4374d1fd144b8254479b960da730ece98b3aa3429` | `cbed7c0202db87606f3d272fa39073a26713c2e0f9c5de98de79f2c73d04b1ad` |
| source-registration | 0 | PASS | `bc3401063883b41e47fb39becfac462d205ec5d3d72c77d39a783aab1fd98035` | `58836ecf308dcca1e168a1a66231d68b50f3f66111a858147ef296dd34599605` |
| research-preflight | 0 | FAIL | `f4a31b39d472541fe22436aac1af324e3f76978979b9c8fa6c4ffae857d3693b` | `2b122bbc019ff1ae9c8c8db5ee2b7478df01d94ad2033ea403f0946a52bf557d` |
| source-registration | 1 | PASS | `dd60def526d3e889af70f28088fd0126ecfebccd40f9704f1b2c33f1d265e4de` | `800863c98672eab7eb4080936356c11def62de56722fda5b8acbd6811816de56` |
| research-preflight | 1 | PASS | `cbeefdb4c253390b204ac2b68b54db2b6326774f36dfc2c6c0bf3a52271d2b9a` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 0 | CHANGES_REQUIRED | `ef2f4efa84c8c99d0e4eddbc15aeef9a4cef7afe0b0da1fb23fc83c1b9906689` | `97f519f5ab6abeb6552cc23caf380d6fcf8031059af8106cbf337e5a65a79246` |
| research | 1 | PASS | `7acdf163dc512acf3375c1d539ce2aeccc6dbe434428964d311efd10c2b9358d` | `76f92efcee130812c73a85f53967a54ab405682c69416890e1227f297710c72e` |
| source-registration | 2 | PASS | `addf93e5ba7cb4a35905fd2fe8c0b2a1c07100b6a6de224ad469b060d4cdf357` | `94eca3951b8de0afbc99c43eb418c715fd7ae4adbd7eb2c649b733011886606f` |
| research-preflight | 2 | PASS | `70e1aef04008182fdb93a60f066e3900728e05c9e179ab724052843aaa1997be` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 1 | PASS | `71e671a425b3aa8fc57f3e021d0c279a11a67d137af36957e35f2b7ea16b2a2b` | `ea13177e24ecba634930c1c5dfee0d9cbd9db87742574bdb18c7d51cdebc6814` |
| author-study | 0 | PASS | `83517ba71af446f13032e4c8893f71bb87a85c7ba629fafedb05165d5918825a` | `179fb9cb913855179adc9180a8ed1b997582384c0ce44c2bdf554ade8d4da61c` |
| study-preflight | 0 | PASS | `547c522ef6280de8375fbdfcb5130619d4753cfaf147269fd9eeb0a664fd9713` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | CHANGES_REQUIRED | `c6c2c02300ade96e64041922a7b5886fadbd2da3ca942b966210bf371b52f018` | `d6c55f1dabe6967b9e92909d6363e24def4d78819ab16fd20a64c9bb21a2b790` |
| research | 2 | PASS | `a2045479889cf3c2ba55217ca234f274d649bd3f87a531e81ca2f6a40991f0f0` | `9cfdb736c251e806338ba7fd61d687bc9ddf0a86f56c8aaf2b037e39f0de4c5e` |
| source-registration | 3 | PASS | `1852b026e94359607087848b453756555852982cd5d6d8321f588c4897eac650` | `6bdb15ec9fca6f102ae547da18f2270350a690ebf38e78cdac53d1e545922805` |
| research-preflight | 3 | PASS | `4223243d8f27fd6f936649d20b01a488e4320a689efc969ee495d0d700f6c35d` | `393e6dd007262b9fe6ed5110a41f98e20f390d80902c760e27d7615b35658411` |
| research-review | 2 | PASS | `78530e1637d87cba1edf438525d16413b759607c48d70c7c6b7eec1171e6b87a` | `9249866533f3a74299664dc136fdf293079232b733b7548323f370dbf04310fe` |
| author-study | 1 | PASS | `88893833a81c775262ffeec3c2eeb48d1df20fe6e09d9bacf95415eecbcc91a9` | `980fe0830e1e949fc0a524c3683111d20dc01cd0c7d66edd9adfd2f62a9e2052` |
| study-preflight | 1 | PASS | `1807ea18b39ea6ddf19bb197cf8c02722c42a2c34afba372f604cd084b6c0e62` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 1 | PASS | `249563b2fa45df68683246f670c078a95a9e7e9ffc2b4776def6ea433ba7b535` | `5671a427dff9865394a23574ee3958e11f51c052ec7e876f0420c46aa62546ed` |
| derive-synthesis | 0 | PASS | `fff623ec0a01811c1df9f5168fb8491c5b0d746f119b1e2f3029357c9abff1ef` | `d750d34964fbc0deebb3f8b15dbc4471769477eda0a84edfc8941f3a62860f36` |
| synthesis-preflight | 0 | PASS | `850aff8d33f1c2846cd4810d08e0c0733f8ef4ec94bdef16186d5d60f182faaa` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | CHANGES_REQUIRED | `260c6eccf4a81ec8bc3d5711942454fb268abc4825adc16634dc8a1ad8d2dd3d` | `3ce8a6d5cf45e1f26fd12c81d8584ca883618ef4f704648071040aed2fa25262` |
| derive-synthesis | 1 | PASS | `6742e91f8d88f3c1471a2156e302a828e17e6dd1ba48e56788598cb3329584a1` | `16dc38788c5780c90cfe1266f22dd5c7b8921254d49266c9f10a723219bca988` |
| synthesis-preflight | 1 | PASS | `6243ff7620717f8f8d74523bf329801874a4dda25f97e87a29509907611592bf` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | PASS | `799aeb6a6d4d3345c7de38b792585eaac3b1247b4da5331d0cc8eabfd089babf` | `87e72463e4497c019cf51c4234f984caded15af0e1c559621273d3e7bbb038ad` |
| derive-homily | 0 | PASS | `45cfdffaa3c03b3ec6df0440198124c3e440692c9cab4af970654adb51de8787` | `f2eb5469a0507d36831fd8dac971e182093b005852797d6db4f5147a54a3674f` |
| homily-preflight | 0 | PASS | `1d240b105f0b6a0a1906801aaf8c6f001a22915068b449ab97c04b32ff104a56` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `cf434ddace8190ff9cf5fda40c1f4c4680fdcd5f9fdcc2254ae76b9991452408` | `1ebdf68bc26b536c37889c4b4ca3cfd70db91b5a5b1f0d16ce18d3a55a274f53` |
| build-artifacts | 0 | PASS | `6a421cf9ba6bb032011896bc339d3c8ef7bde6afb4a9b68d54d2b46b7a8ce624` | `bdbc3a40cdbaeb4c5d27c44a77f2fdf3348e283046ca4f39d02c10e7fd2d3057` |
| artifact-gates | 0 | PASS | `2eba5426e69006f67cc597f007493fe6e09a6e70951b85e1b4cc8a23aab6315f` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `813d237e4de313aa26943236b7f178a82444520cf3dbfc91039b57c88ca99ae0` | `29c212d4901da7c574bf8045e78a62bf78b9880d7f9915fb867b8d4049f8699f` |
| web-review | 0 | PASS | `7121273cffb37c51cc18d7584991ea6fd58d1f856f25a68a8cd052e545b3dadc` | `ac9dbcb90428f7528acb6954e65b1149d395ba7cacf3f4635a4860aef95b136a` |
| install-publication | 0 | PASS | `76500892618799667b4dd855ab224023a23e4a165b8092913ff92c9c8701f5fa` | `d1f06d51fac0f468b7754e9ed281953db2942eaa09eb42c131d55e4ba00c8f26` |
| publication-gates | 0 | PASS | `2621d52fd0aa516dfa1c9ada54199765892438f73f5ccb4d1c3cb9a8056652a6` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` |

The run recorded 37 results over 37 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
