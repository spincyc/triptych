# Actual engine results

Workflow `proper-study`, version 26, digest `3b524a6d19df5980ca690bb96ab62b16063d814580590c05f30f0272caea733b`.
Run `f423630f3cafcf55`; seed commit `1c3b9f48283e2e046d31877cf87e61ccb520ae33`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-epiphany-to-lent-2027/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `28af81d9cdef84561e9e0f88bb8b692a128bb9b5ead68b0f805fd8f2212da46c` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `471f426b862bdf3a7739009d0f93eed4d79a032003063800cf9a853dddfa7e73` | `717be604a23da6b935291d42f3921e4fe311851f58fe20e576cda69f074fd16b` |
| research | 0 | PASS | `0e9e3127f27afe7d4b8e429347c7baa24419e1852ee02acbad1c56d93478405d` | `1b87f7b15b02a1c28b3c584c5119efd4ec7a40b34f2dbac7db191512ea9dcb41` |
| source-registration | 0 | PASS | `841807b20a071775a296c5153c1eb70e9c76950a5cdb7af238fab6c5b611be11` | `cbcb9c0e528826778e80e32cab1b6f483297a648c1f2c20984d308c1ccd8f65d` |
| research-preflight | 0 | FAIL | `f6ae3edda80b0e22d4e97b0234adb5e5209fa0e9cb533beca84b1eaa2457b6d5` | `300b0ea815a1a6021fee3f1ac6b57d9831c450bae84e1872c49ef07dd0ec51b6` |
| source-registration | 1 | PASS | `236f41b640e21c87e49877f3a3fee436c2873c959d0fdd618c7f45875db0ace6` | `866e35df1c27028dfbeb9607f5bd337c735c1207e947a222282675a2920f94ab` |
| research-preflight | 1 | PASS | `926f3265ebc2efd96b54ac404ad4ba431da3be88963f7cad09759f520d980967` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 0 | PASS | `c6ae0062d53f961e435508da96bcf853a50cb19f52b810b5b4180164dd4afc32` | `06de903abf1e60aafbf9f60df6ade2d6bbf3e0c48ec8c3ff41667a07cd8aef27` |
| author-study | 0 | PASS | `dde0efd8dff0b13fff9b0a11c8584c91f841eeafd21991f6ded9042958599071` | `a17c473642a21af1570eae31afa99d7ea97d51d5ea1d9bd1557b8970492ee493` |
| study-preflight | 0 | PASS | `06f771f5d4373ae314794385e12dff96e5fc169b7062be6a629fd3f7b012ab8b` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | CHANGES_REQUIRED | `89291ad379230e2823e97c56763bccb0ddb7d84650a580ca5fefbeadb160cabd` | `5d45b8977f1ddd37cf301b0c2c976de476a2708cb78bf39e73cdfd3101d44093` |
| author-study | 1 | PASS | `8ae72eb7957799d442872d69d7734435a1cb00022a69b75de0b0b1fd5c2cafc1` | `084a6e8a6809c5dd26e5b61bc4c4a0c2633f28eac3d6937529db295c1804d56c` |
| study-preflight | 1 | PASS | `df20d85d6e48c2448565e1e7fc09f1a3ebf28225a3c4251b20f067c2c30f28b6` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 1 | PASS | `61c1c5f90784699c9f6ee07ece5b1a0df028e84d8ca70a7fd94ecce920231d4c` | `0fff36c33bf08910b93b9c39582a199b76639a723d450a4962b499ce6f015cad` |
| derive-synthesis | 0 | PASS | `96a0411d3d46861e40ea720f57f7935db8865ae4483cdc8f9011bfca65ab4a1b` | `b531af4800e44fc09dc65454e28a428d9dbbe1d685f2e797f6e2a4812916a588` |
| synthesis-preflight | 0 | PASS | `986ce8b86078092191b2cb82a4a907cccb1704f307b2f74311a00a2b408b4a39` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | CHANGES_REQUIRED | `3db4fc19c0b93a39a421255cdd4a2d9ec8787d1bd82cf606eae613e01ba80618` | `d4f29b4ad38da71d328c9c8ea0b2fce7314d8a48dc58da6e8010edc4804fe837` |
| derive-synthesis | 1 | PASS | `e552d4d53e3bf5d564fbe347a61cb4a520db385a21c24e18b739994b0e1d424c` | `3cce18cd2003bdabae30f9563f38b62722bab6f50f466f185fbff4d37edf70b7` |
| synthesis-preflight | 1 | PASS | `898013ba78442992c4780f4735dc3d2ad473edd8bc3d2b82993f81e714756f1c` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | PASS | `ac05c05b4254dd47466dd6b9f1c08527a1d336a8361106b5832e921cac663ada` | `99853c54509bef4344694c00177eb3597816054bcc420bc7076fdf10f48facaf` |
| derive-homily | 0 | PASS | `8a0858b249a85c356b2817fb9c6b6cb9a1b0f14aced06ee3a421e01c903e70e5` | `e149daf921925967949e18c0b84384795669f780e610c7ff3d70f04dab5ef577` |
| homily-preflight | 0 | PASS | `66ae985add3240bf01ebf9e2275308b63a4d573fb54da40081eb5e81493e3710` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | CHANGES_REQUIRED | `a32e15a03ab6f60abc3b9cb05533c7686494e5d0d4d5006ca810a233f0086bed` | `15c711d3314a49fbbc0d4fca4c82a39eea0f443e67815a36cbad1e0a51ff80c4` |
| derive-homily | 1 | PASS | `f4cd4feb8cb8f9714186aacb0ca98a58b165d585bf4946e4261afa6bb9edbd26` | `7dd7b8134a7ab6600b3c10080370afcdaeb2f1b99d9832fc0acc6b92ab0c11fc` |
| homily-preflight | 1 | PASS | `0af8935f88f4d4c4598b982850ea8025dc8a1ce6eb4c2cbb8eb8c43b803e4ac0` | `dd64e18d636bf105c5b251444195d128462ca7f80ffb809f123598fc42bea5de` |
| homily-review | 1 | PASS | `b4762e55c97ff301715dbaa723d54d87cbc4d26517759520171d972d3255e83a` | `ec6cc0b1ee09799268505b4ec13736d53b2fadf57ddf109247e3637c006a9d62` |
| build-artifacts | 0 | PASS | `ddc4137f65e09a734f23d6759f3b015aaf4a5230498381c236c022e38c80dcd7` | `5b0e88772800162f92b7a9ce9c379bada145a7c166fb43c821906d0927851c16` |
| artifact-gates | 0 | PASS | `533925801008fb0b6c8be3de2771e6292b74da54bb3b253f8ed322d6c01c2b56` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `3314ea17d0a176425fc5dc464a3117f3de2ecfde8969035c804b331e8e61c7f4` | `d47173b74871a0f6db472f23643da0a26bb1e63310284beb40c8af980998c433` |
| web-review | 0 | PASS | `bc745fea6de35492b5a2aa08f9cf6e1efd463ae8fae994d72cae61b7e660d054` | `9ed496b09b6591fca125bc7b8e5d351bb5dd0b79f78620e96182fda719857626` |
| install-publication | 0 | PASS | `6017c8ae004801e3fae9563d5d4ecc6cae6b492ea97501f325c9424caf3ff7fb` | `aa8556375568de144f3b562027366f7c365cec786c369aff8a1168b4cefb8625` |
| publication-gates | 0 | FAIL | `1350035fa1919d651d133b8625e570aa5447b99491c958859c8edfca03dea3c5` | `2632ae370b7f4c599dc679957920f980ccadd910296308f563f2741e8a49c5a6` |
| install-publication | 1 | PASS | `50dc80a37818a1f66af75ddfb04a24bbe185c5bb6fc608b2f9dd23d4d70722ea` | `9d027253285dd7517881c2d433f5ec258b26757ade426695f80392271bd45ff3` |
| publication-gates | 1 | PASS | `08d915f85565ffbfa78eea9133402cdf5a239ca40164791feca06873b714e7ac` | `ce997de4ddf26681d85bd5133ef4aaeabdfe30dc81dac9bde2a3d404c28d9717` |

The run recorded 34 results over 34 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
