# Actual engine results

Workflow `proper-study`, version 22, digest `bee5410c0b9839497ff043870bd587b2a5e50373b1ad427d4f5fc6ce9e518e47`.
Run `58c8a1d13d5ad9e4`; seed commit `29c24a392273a35d9a1f3ce8b1aa2caee4148395`. Terminal disposition **BLOCKED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-nativity-propers-2026-12-16/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `bffeab4f5fea2b1b17beda21cd3f1edf5f1727a7621c5ebd18e1faa769a93721` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `247f666081ca25d5caf23615bb480b8029d3c2871ca212e87e6a43a489ec822d` | `99ee4b6b2ac0d57a95661e4e55836f7f7fe1dcaa9bfde100372b4593babda39e` |
| research | 0 | PASS | `2002e834b425b084d4c5fa85e36b9fc7ef616dafd7087ecb3f913f2fcbbe2237` | `3964df40e47e6bdead9de1abb3480941af9c042416acb0b02fcaf9f01ead1e48` |
| source-registration | 0 | PASS | `d1c753da05efefdceac199aa09bfe254b0d7858e6c24c0b1d6db0a4226abbca7` | `e7b3d09f97e4343b77df9aacb173d0be7f03937a2c2327000f05f1e061c7c3d9` |
| research-preflight | 0 | PASS | `ef92beb8b542f3d2ddb8b4d3e9a7597bdbaa468a980dffbf9acb7f5da689dc3b` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `5c77e204f1d6f005c5a0fd89374fc0abe8f288473b735d9108d266f67f7340d7` | `b0b0c4974bd4803aa0da939721f0521e36ba79e9151d910f3f0b7b8dc5a825fe` |
| research | 1 | PASS | `658e65c4279da5a5ddcd618e7127c51d18dbbee572e93abcefb7cbe419dc1ddf` | `0b7ab3c644a46063f16cedca6c8d8388b8e7a7301188d7f180b033e7b697aef0` |
| source-registration | 1 | PASS | `8e69f89dbaffd5c68d5e69dcd898094aca3c0d58479bc51ed203fe20a43743c1` | `f7a366e85015fa7e2092c715c1e18b4c8dcc4773eac28e2860fb572b1d134429` |
| research-preflight | 1 | FAIL | `a25cf3a135efebd6f72f6ed27f710e8f9f4c8f011271a827c6af52e13e87ebd5` | `7d9a18d94f28863b86de60852fe091071d10d42c62b00f07f2d42034f676009e` |
| source-registration | 2 | PASS | `432ca5791dfdee3e3ef615be75ea25c472da2576411bd39a6968631962438f18` | `055672c0e4f5de3d821ee11a102c73edc80c1a281b0a72cdb26154c6fddb3839` |
| research-preflight | 2 | PASS | `6d5f285c4de1c510979258016145a205f2d1bb83d81bba2c2feffa268a9158df` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 1 | CHANGES_REQUIRED | `347ec47cdeb9853eb172b5fa977465ffa24507d51937a886a5b83c747dc4b396` | `3f95bf089cd36c56705cfa16757dcbf0c5ca19c51b2f47e81c2bb94f665b0bbb` |
| research | 2 | PASS | `aac0f41c7114d3f416a315a79b8d07d78919dda92af6cbbf9d908b1a965535e1` | `bd51d1cd5d3f3fa17cfd2fd50f83c381bdd1c310c30b81fe4a09e53eff6925ef` |
| source-registration | 3 | PASS | `53054d5fca02b6a0936dde2b0773c6321c0b3c77a147bb767bde9be924cfe7a0` | `e22331b20a6be556c7ef5a108be16862db62b859c5058024de69e15d4599b31f` |
| research-preflight | 3 | PASS | `1f0ed3f2f77877819df899e62575d8f2009e841b801331fb67ab147f633ae0a0` | `393e6dd007262b9fe6ed5110a41f98e20f390d80902c760e27d7615b35658411` |
| research-review | 2 | CHANGES_REQUIRED | `fed1cf48ae8a04b039a3b5e9633802009c84e03e4cec74951562728a6c614215` | `cd049d969b2abb92bc9737f8024b4c7468d4573c6dd950dd248f1b83c24b5f9c` |
| research | 3 | PASS | `fae2605d9bc780d640932d25c110462aafdf4e3f481869711b7b45a6dba5033a` | `259ca66ae60e7d7c8840616c30b2672c8c0b1bfd78d082f1b992182db2adfc30` |
| source-registration | 4 | PASS | `280afdcca1375a351e2d31bc9cdd508caa4f7b46938a6b25dd79a4d5211ba18a` | `bdc340459b3f2e23ba7d4e2831b907b8c0b77ec8f134cbeb563be2a97c55e606` |
| research-preflight | 4 | PASS | `ef7f038ffdcb6e1f529a5f75d8fa4d9985253ecc0ea1db40daee08f34a7f6901` | `e382c2437a356bac8bb1e7bbe2abb89025f1f1778ef020b24b0d340e52d90be4` |
| research-review | 3 | CHANGES_REQUIRED | `a6acb07358e9e9fb21c226f4e9db844a97d0a5f4f178b70f92983060b5aade7a` | `ce71e69bc6bfbac1dcd186609396a0185d9cbdaf2e9de52d3da984f1a3987b51` |
| research | 4 | PASS | `08c0bcb2560093d119757bd6a8f679a9f909f98a94a09f3aa9ac704da1d7ca00` | `04096778f10a89bda2f4bc1acba1a9b9a3c3dba990a79441228a2815f103e92a` |
| source-registration | 5 | PASS | `6c4c063b107df4b8cb262e8541538117647be38bc9e14c97548d80f501cd361a` | `96fce27d2c76c5e33b425067a718854a038d8696e70ab1c7bb9bb7a483fc4151` |
| research-preflight | 5 | PASS | `78372fdf1a3902308fff67d2d014e3d277ae7405cf3dd31f2ab90efa2d9e966a` | `769a66e16d28e40df0a0ca78672fea9ff1b89c00983acdbd6462bb42368eaf02` |
| research-review | 4 | CHANGES_REQUIRED | `3c1b3b051f964dcf88975a38d03a30e8b21c13e6dced9131e0a9dcc56424a9f8` | `f06946ee280aeb1314bb4cf4cc379d2bf71d66ae5871866f3c087d0e487beb35` |

The run recorded 24 results over 24 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
