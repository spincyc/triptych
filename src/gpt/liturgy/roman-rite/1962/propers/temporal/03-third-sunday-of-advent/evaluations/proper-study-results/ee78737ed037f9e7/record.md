# Actual engine results

Workflow `proper-study`, version 20, digest `81d5ea24d5b46f918fcf703ca2c7f13dd9b7154fa34b674219fac23785449f64`.
Run `ee78737ed037f9e7`; seed commit `b198ad76d6b473e129bc023086099fc347003ec1`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-1962-03-advent-2026-12-13/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `ca5a36373382e41b839fe1e871d27cc82facc1806951d6d4eb75a63344c06960` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `1467a8f75f23f48dcae3b2e4a85e266197b79051f9d4e801ae44e7ad8d522251` | `dd48305791382d5557fb9b2cf68f7225bd411b4c8a36c367f0d4db7e97d1ed3a` |
| research | 0 | PASS | `db722a5b30bc2be4a80cd0b616a4c5424e18b42b3e30ed4ab6096d0db1168f60` | `3c477b1aa83c43e464249412e770887f375baafbab2c286472c53d401e0cb166` |
| source-registration | 0 | PASS | `620d99ccb80758332bca646797d722677641df0c96b703c804a331c45ef3bd56` | `fb76ea001fcb95a253b08f3520484def63fa6f67f1045b6a2c3f599415aec326` |
| research-preflight | 0 | FAIL | `36d2f30699d46ae8a85adc41a50c241ba72d6b6e937c9a0215e51f757e78caa6` | `2b122bbc019ff1ae9c8c8db5ee2b7478df01d94ad2033ea403f0946a52bf557d` |
| source-registration | 1 | PASS | `85d34532cbac2d34f5c4bf48ff3bb21cf45a55806547f99f46348d1133039185` | `cd33416b6f8bcab215a6438a579079058b727f42f9657f2ecae9ed40d65ffc97` |
| research-preflight | 1 | PASS | `2bd8df441d807a28f9e6f590b2362b419d20488ead8fc3a461c813baca82fb92` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 0 | CHANGES_REQUIRED | `34f46dd4b7867254f480236d362c452db5661e2aa7ab86203edbc53f00037499` | `3238d16e39e9771d8b21e0e6471cc00426bd4af2b1fee98e34baf796a6b16ecc` |
| research | 1 | PASS | `d61a3830ec08c9c6a74d9e06939a9d201fd9d4fbabf6ebadacab69e17030b3ec` | `cc2fd7ec47c8d8f4153f2a5dc6e67efeb12551ef376ac7656bc3c636594b30bb` |
| source-registration | 2 | PASS | `8642b3a551c8fdd54845d3e2af44c6f777b371581bbd926ff768c9d407cca38e` | `d512c010088176907e89f502a9bd4df9018a30036dd917f6845b8ef7fec31e4d` |
| research-preflight | 2 | PASS | `66295ed627ef5ab605b426acb042408335abc6b4724d653948bea969a964d203` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 1 | CHANGES_REQUIRED | `c9276be71d5564d99fa1b807a0565bee3586f542a000d9d46afb226a38858604` | `8408598d723c169076d372c06efa170e1730ab296d6939b6c1a9ff7da000f6a7` |
| research | 2 | PASS | `c0352a50da8bd8cb8beb97c3d981a75b25439e7c6837d7367be1002f4fc675c8` | `8de6367ed92c8a1c11622fc9e7a545d0e8f365120b3fe66e1d9b0aa2219945fc` |
| source-registration | 3 | PASS | `364ce35e4b97922bbe3fa6a1328e9c444d63f2fd1043ccf8ef4aed09054b742c` | `e4b383bc205c3d5d39cc0f8e1f04615a18bc2655a3c2a223b1cf4c62d7b321b0` |
| research-preflight | 3 | PASS | `e91f5a7c8114a1d6e6758b080f19ee60f969bc51c9aa06533d89fa447b80b4e8` | `393e6dd007262b9fe6ed5110a41f98e20f390d80902c760e27d7615b35658411` |
| research-review | 2 | PASS | `97265c63897d73ac599089ecb0950411506de41d9e97cb40b26016063a4b8e89` | `da9b91d62574f67c5e23d2e5f2ab7a8fb6d55fd2688ee5ac1f812369632d6421` |
| author-study | 0 | PASS | `a430c9075d0f10ef315691bc16a074cc82891f103ee140b788ad37a9ffa9a66d` | `55fa6c1921b27d2ca98b622a6a9c72f0b3de57e3398119b9a29f9b4723cb0d3c` |
| study-preflight | 0 | PASS | `f1ab0b9a7a06976aaf225050ec137e5c5a8754b78bcfe12479bc838d128c8643` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | CHANGES_REQUIRED | `89c9f65a97e2a19901c20719009c9cb48c14a5e03cb3d30d83d524ec6927fa9c` | `08222588e1e0d48248bef5ef1173255478d509e1edcfd1fa4b5d877495831697` |
| author-study | 1 | PASS | `fe793d11fbd0e922a882976866ce35ec4d28ab91630cf29be811cb20276c4d55` | `434f5fb6c71bd86b4db40a766ad8051d83a77e0da7ab6f361cf1dcbc998a7a7f` |
| study-preflight | 1 | PASS | `21b1269a46fc5dab4a2f4dd87b33c62d0e9b6c902b5db6aa2f300adf960bf01b` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 1 | PASS | `00f21b69e8efc9811a5b4de7de27607648df9f8acea044036c459f192313a709` | `a27ddc60edeeff7dc7cd5d3ca0e70e7e01370880413f860909650fdc104c6465` |
| derive-synthesis | 0 | PASS | `620092ffd093932b32e30c3db061ccc070c399b75437e815bed54192da7eaefb` | `daddaa08f3f7d1a8ddb459b0540caffbc83a7098f7652914009eead5e50b3f19` |
| synthesis-preflight | 0 | PASS | `a70320b6c79f7c3bd46cd373e84551db8a6661910df4b5e154adbeb05602c5d4` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | CHANGES_REQUIRED | `ec9c671a9101e5d5afd97b75b7c6d4203a667c95b98373da405190c85e5854b4` | `8516f2b3b8329e85499f978b0b3007afec1a690c8f9aef9ba37196d3cd7d20f0` |
| derive-synthesis | 1 | PASS | `b8abfb2dbe95887f497ae528226c11455422ffe2d7ac54b593e4e3fbd30d481e` | `f530fa59654842b457f85fa96b8c6a806ffda713c410891a8d89db5ff3b9e0f7` |
| synthesis-preflight | 1 | PASS | `7cb4057a367859076e5e995436afcd951032dc84769562fc718d62710bf2985b` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | PASS | `adc22c2e7099e7237075a78b47d3350b11de4814598f73ac9997d334f9d07197` | `bf484e8d6f5e8df53d74c3101f8e0e31b4a75c858a81fa39bf6ef26533a4c3d5` |
| derive-homily | 0 | PASS | `f7c10186057f25c3963552b6921b8ee0c21f82946d5ede06eea953544ff7cd30` | `0f81812b17df7a5be561a0a8f02f6d010106b36d5256790d74c397b399e0cfad` |
| homily-preflight | 0 | PASS | `412bc98c6b5964eea5f57ed749fd45c2c40c737233e5278b2ffe40af645eac62` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | CHANGES_REQUIRED | `55c0ef98262d0ee1e92164c775482f917be8de90f98580e12dfa96904409407a` | `6f3875375a0d3bd2055e7c899652efe228148a2ce24d271983239d7d06b5ae4d` |
| derive-homily | 1 | PASS | `65b4ac65458d9e4314ce925e73c48388312621a4fb2bb561e17027d0da8ad1f9` | `157d178bbb1a4f9122348a507e1e8d2dfe77a1af5778c3036689d8dd708caa38` |
| homily-preflight | 1 | PASS | `c2d43d527a36e83fb570e1a6973cc080805103166ff7e8dcaf7c396b7f40db9b` | `dd64e18d636bf105c5b251444195d128462ca7f80ffb809f123598fc42bea5de` |
| homily-review | 1 | PASS | `165e87feaf647fa28039db7be99d3586614d33e65e3fda34b3e70d27cb3d7041` | `e6ce177ee4a86b9bdc948c9b32bda82cc8dd163be9e983985240fe492940433b` |
| build-artifacts | 0 | PASS | `5052219bff91b0b40baf7a8670278a9fbbe0d1e87b153ea14715e83904050663` | `e1e25871d9b71cea69b83a60db05cca8a35dcaa514c65d7b1ee8dc72b99378ce` |
| artifact-gates | 0 | PASS | `bd9e18b1b442b45009252f60179231750d0ffb5f69ffc2a3554a39ce95e1253c` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `df697edf9351eb6c5598f5b783e1750f13b335e643708d10f879a6cdec1984b4` | `5dcc064f99118bfb284528fe4c5c859fbd4d6032880afc68ec60fb37094b5ce9` |
| web-review | 0 | PASS | `b21c7b9fa11b89f7e15e0a98175cafff354914640fa994985678afbb6c84128e` | `aa380c59c801039f1dfb72ad7cb9878a1f0cbd623106a4d22b0c5828be19aef7` |
| install-publication | 0 | PASS | `46f065681631cd04f7d73a8f4cabab450a0a162c97513131941912d140b3e42d` | `43bd1a0f54930846636d3f1a8f6f46a4fc463696ef4e416e08ab7cc9e1d136c5` |
| publication-gates | 0 | PASS | `d4d5042199aab254b4b1ef16c26d2cf5fc1d7d8fa031d21fe2e9057401753ba8` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` |

The run recorded 40 results over 40 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
