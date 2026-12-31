# Actual engine results

Workflow `proper-study`, version 26, digest `3b524a6d19df5980ca690bb96ab62b16063d814580590c05f30f0272caea733b`.
Run `a189111654698929`; seed commit `aebb0bf7338833ec2d65165dabd62c6e09fc3f53`. Terminal disposition **BLOCKED**.

The result JSON files are explicitly declared public derivatives of the verified engine-retained bytes. The only permitted changes are removal of current-repository-root prefixes in top-level `notes` strings; replacement of the driver's declared worker scratch directory, outside the repository, with `<worker-scratch>` where it begins a path in any result string; replacement of the same declared worker scratch directory with `<worker-scratch>` where it begins a path in a recorded driver intervention, which makes the intervention files the receipt names public derivatives too. The native run is unchanged; original and archived hashes and every changed JSON pointer/count are in `redaction-receipt.json`. All other input files remain exact. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/claude-1962-11-production-2027-01-10/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 | Archived result SHA-256 |
| --- | ---: | --- | --- | --- | --- |
| scope-gate | 0 | PASS | `3df69e3e8981782e79cf13f65346904edfa88e2eac243087e45fdb44038a9c03` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `7c5c9e8402185271b1143878af719b715f86239e98b606603ba81be869bd1c3b` | `facb78a1f36ddd4f24bc8263236b7411c73599989cc538b8b9c9edd9b4d89c0e` | `facb78a1f36ddd4f24bc8263236b7411c73599989cc538b8b9c9edd9b4d89c0e` |
| research | 0 | PASS | `182d7347530991c105457d1d74fe8066479b69828a25d397a3288dd9bd69571b` | `0fd27dce7b7444ebe080a90f878aea1c691c9fb8726f2734b78f58ffe4190309` | `972c774f110a1d42572bbca0e3048d87af95a3c289f8716f26fc9a1fb3b2f8f2` |
| source-registration | 0 | PASS | `b0bc11369166c37aee9fdeef8b4ff6f207fe926cc4f993b6d5abd0e38c7f98da` | `4377d313700a5883df446af61a43fab6ebc024b59c946a1dace58faa802f93ed` | `4377d313700a5883df446af61a43fab6ebc024b59c946a1dace58faa802f93ed` |
| research-preflight | 0 | PASS | `c4f9c0f121d18dcd8aa243141ea4aa86db3c2eef4abef533de5a9b8cf7651c94` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `151092e9b43e482fba1958beb47eab9bf45168edebe8cff4590a5bdba56459d6` | `e75aa661f99dd545884e2751b48dec36404b9c7f792d3cb596994a597347c2f7` | `e75aa661f99dd545884e2751b48dec36404b9c7f792d3cb596994a597347c2f7` |
| research | 1 | PASS | `e8006cc8ac1103e8e4162896f0cd8104821928a53aaf308d82b0abb9927c684d` | `8e1c637dd492d13abf4f773c4644e1e667f0d2be67038acba3fe395e4dd4fa16` | `8e1c637dd492d13abf4f773c4644e1e667f0d2be67038acba3fe395e4dd4fa16` |
| source-registration | 1 | PASS | `353a8672147b24ae6ce6f3988b8d9304f98413540b025b5967697fdaeb76e832` | `a5e1a1f0e54f5aa1e8f458ab5fb5e3db131174296a614ebec190d2b1c2c16b54` | `a5e1a1f0e54f5aa1e8f458ab5fb5e3db131174296a614ebec190d2b1c2c16b54` |
| research-preflight | 1 | PASS | `7ede9a86523170b5816a36f163f243b3e22e3986e161e2fb532474894470015d` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | CHANGES_REQUIRED | `37de14690f22f8bd93506024bbe805bee287443ef82a4624b2923c1f4e56a1c2` | `0880cf570d7ec6b08cb2845a825c95684b239c6b44d7f8a14af182b4ff26536d` | `0880cf570d7ec6b08cb2845a825c95684b239c6b44d7f8a14af182b4ff26536d` |
| research | 2 | PASS | `be214c6c2aaaffc66837aec2d3709c9c059d9c1bc53e46b25ae22c837283b2f8` | `1712e6e37b54e297d18d6d6765426cda2d810960d96747ab190f5e9680f613ab` | `ab6821e5ff55ba50a787546ae19670b72ca443f697102f2c4ab95bc7bb8bf1e8` |
| source-registration | 2 | PASS | `d0cf739bda4a08ef2a71e8cf31601e00e707886bd546190c495f3d609039ce94` | `df86af8ca0cbcfec8af8c67bb7ba456fa3e93403312c13635f8387fad7fa4e45` | `df86af8ca0cbcfec8af8c67bb7ba456fa3e93403312c13635f8387fad7fa4e45` |
| research-preflight | 2 | PASS | `1e3e035b90faa26dda9d7808ba94b5c4e6bc236bd60fced93377d720a89073cc` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 2 | CHANGES_REQUIRED | `7466f321ef2741ab21ef03091b3f124073361237f92d8d6b370a4033d59c17d4` | `3ed2bf83698191a7c5bdbbb5a2527278b1c3b3a60d36792d56502e5b6650f1b6` | `3ed2bf83698191a7c5bdbbb5a2527278b1c3b3a60d36792d56502e5b6650f1b6` |
| research | 3 | PASS | `914ddec0125d9f9ae1d4e2e27967c04dcab0e94e5d2e9748ce701a9e31f41b3d` | `555b2f844cc0dfc1beaa7dad3b689bc9e03f128327d6e5ad6a1d18233158f635` | `cfae1734882ecce1f6616465bd41f1bc8f1480e067f123016086a25dfd6ffaf4` |
| source-registration | 3 | PASS | `300c84ee17a245c8922310834c08392dcabebee1ec8c6b5ff8c4d5ebfd1c21e3` | `7874b1517611d2dd3f6907456100988bcf7561535e0b8d3bcc62e60d09716142` | `7874b1517611d2dd3f6907456100988bcf7561535e0b8d3bcc62e60d09716142` |
| research-preflight | 3 | PASS | `536961a54386f47dd6855806c43faf9d3c7c688fffa2249b22996fe289dffe71` | `393e6dd007262b9fe6ed5110a41f98e20f390d80902c760e27d7615b35658411` | `393e6dd007262b9fe6ed5110a41f98e20f390d80902c760e27d7615b35658411` |
| research-review | 3 | CHANGES_REQUIRED | `b0ac228a091605b04f292f0fdff68bce70997a561350950643d625c416540bfe` | `f802229634475e378818b93bfc4a27bd90122f934c8c93009cfea5cb7f98e1fa` | `f802229634475e378818b93bfc4a27bd90122f934c8c93009cfea5cb7f98e1fa` |
| research | 4 | PASS | `5b1a12811d6d3653c097350a29e1cf6891d0aa52923f70b75ed468c13301f7a7` | `849bbb18510e38cff3d14d06289249533b5ff7e65b1b470d5128e3017a9c489b` | `849bbb18510e38cff3d14d06289249533b5ff7e65b1b470d5128e3017a9c489b` |
| source-registration | 4 | PASS | `8135bfdc44221a481d6fc01f0f0f4497ce7f4b30d99ff2797f3f1b61016c1b21` | `45adf7aba6c980fcb1c39fddbfeb21a071b330ba197f1276fc6df9a528ecf6c6` | `45adf7aba6c980fcb1c39fddbfeb21a071b330ba197f1276fc6df9a528ecf6c6` |
| research-preflight | 4 | PASS | `a570169e0f3b485f59fc4cad5269476e4cbffcfbb392e9bab1570cbe622ed18a` | `e382c2437a356bac8bb1e7bbe2abb89025f1f1778ef020b24b0d340e52d90be4` | `e382c2437a356bac8bb1e7bbe2abb89025f1f1778ef020b24b0d340e52d90be4` |
| research-review | 4 | CHANGES_REQUIRED | `2af429dd1407e43db8caec003edd761cf4ed5813b03efef6178340a8409230ea` | `14406f6739fd087ba3fc0d1d87f723ace8cb461da849779635514023e051c535` | `14406f6739fd087ba3fc0d1d87f723ace8cb461da849779635514023e051c535` |

The run recorded 22 results over 22 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
