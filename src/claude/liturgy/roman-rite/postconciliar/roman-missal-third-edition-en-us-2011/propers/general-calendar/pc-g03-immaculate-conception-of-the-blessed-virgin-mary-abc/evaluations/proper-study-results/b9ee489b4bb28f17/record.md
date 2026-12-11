# Actual engine results

Workflow `proper-study`, version 21, digest `e49c29fd1786b5d6288c0497d85ac0abe0afb96d9508dca1824c68def1bd8eef`.
Run `b9ee489b4bb28f17`; seed commit `e34803e6b413e6a0c30ecc6c7be25757ed8d8253`. Terminal disposition **ACCEPTED**.

The result JSON files are explicitly declared public derivatives of the verified engine-retained bytes. The only permitted changes are removal of current-repository-root prefixes in top-level `notes` strings; removal of current-repository-root prefixes in canonical top-level `artifact_path` strings. The native run is unchanged; original and archived hashes and every changed JSON pointer/count are in `redaction-receipt.json`. All other input files remain exact. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/claude-pc-g03-revision-2026-12-10/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 | Archived result SHA-256 |
| --- | ---: | --- | --- | --- | --- |
| scope-gate | 0 | PASS | `db12bbdb46675ed2f72811e7336439b6636d4d7d2f1f77450f66b59359bfe8fd` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `5827a4d4ec8071a2653fcefab409c95d48ff75f756a5fe346091686377f7d814` | `2357383ab8800b364b12da64fdeb7af13de71c5af8fdeddc449a38ed145694c0` | `2357383ab8800b364b12da64fdeb7af13de71c5af8fdeddc449a38ed145694c0` |
| research | 0 | PASS | `89dd94aa2e7e3c3dcfd495e189d9c6ea0bedc98754c12d5cbdeabf51160df251` | `f2d55d46a3a4d862c32c32a1ec47b8bb135b1720f393a747a264bb83b5e8f20a` | `f2d55d46a3a4d862c32c32a1ec47b8bb135b1720f393a747a264bb83b5e8f20a` |
| source-registration | 0 | PASS | `f2f733ca184dd3ce0f6ef82fdbc9bf0250058641bb7572827fdfbea57bc6d12e` | `f4d70e130384c70f7bb96fbf52b94ea8237cfd876d713dd86be984f783527613` | `f4d70e130384c70f7bb96fbf52b94ea8237cfd876d713dd86be984f783527613` |
| research-preflight | 0 | PASS | `45c0ab9575df2163a600f551d37ddc3b47b0c177579f84889212d39493d59d75` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | PASS | `91afecc1ab8e327eae0ad1a38350d31aad0aff70ac003fa6b3f194875d1f1476` | `3c977a7037ec810099efb5d185fc936eba431e86286b57828982ab8aae78d653` | `3c977a7037ec810099efb5d185fc936eba431e86286b57828982ab8aae78d653` |
| author-study | 0 | PASS | `88b3ea05282074955f022b5cd7e20884269562b4b0caa6cab90615e863892433` | `b8fdad382ecd007b9ec4d94791bdf6cb5d59ff648c467553b433afe6092b3329` | `b8fdad382ecd007b9ec4d94791bdf6cb5d59ff648c467553b433afe6092b3329` |
| study-preflight | 0 | FAIL | `f86aefe4066820905dca9e3a59df3b9095e4b3257d31bd917b54412274680243` | `71dfcdfb9c47ad8b2e56b186ed51faee5f5826487aadaf11954d96ab7665468e` | `71dfcdfb9c47ad8b2e56b186ed51faee5f5826487aadaf11954d96ab7665468e` |
| author-study | 1 | PASS | `46e542e723ccf677aeda6f2f23f28788eb0edd6f15e489189a46e9abdb3aac02` | `fbb2d0ac62815d6dd1de7ba2b1ecf731640cd6def54dbdda0ebcfdc08d3d5dfd` | `fbb2d0ac62815d6dd1de7ba2b1ecf731640cd6def54dbdda0ebcfdc08d3d5dfd` |
| study-preflight | 1 | PASS | `f85e5c65826a7febc928231abbc54b811c8a43000acee54466fdaf4ae2150768` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 0 | CHANGES_REQUIRED | `f563ac10d0890424246cdb1dae604bcb4552840b9f06bdc425b98810b4625134` | `536113cd5caf49cbd698f79e3bd99187451f488c44e2eefbb2d6747f25a1f256` | `536113cd5caf49cbd698f79e3bd99187451f488c44e2eefbb2d6747f25a1f256` |
| research | 1 | PASS | `028bc461815f414523f9d97f6faee405d691241835031bdca7f7d378f1d38824` | `282f5e6efd89b52cdd5769a12a292539b4a12bea149e5017a3070245b9070f09` | `282f5e6efd89b52cdd5769a12a292539b4a12bea149e5017a3070245b9070f09` |
| source-registration | 1 | PASS | `1332620807dc1ab0d49826d0fbcaf54749d8e78088b0343c02d75fcb716dabc4` | `2f0603c65192f153b1bff505450dad09eb75505637bb2f17fcfc00bcab9687bf` | `2f0603c65192f153b1bff505450dad09eb75505637bb2f17fcfc00bcab9687bf` |
| research-preflight | 1 | PASS | `2ba38109cca35d6e185cb56179a6e0953fb88bdb49444739a6f5ea2ce9d587b3` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | PASS | `b480cd9e0d943c065ad98be5b84c9e67d85ff7a8cf9da5fdc95671019b8b4fd1` | `cee245737c8c882157cf5fcd9c4bfb835bcd6dc76642636747e8ae3d14b0b57e` | `cee245737c8c882157cf5fcd9c4bfb835bcd6dc76642636747e8ae3d14b0b57e` |
| author-study | 2 | PASS | `5a2f12734f903d046afb26424f76f4032b56b95bf6ae8a0c8a902bd140349d30` | `bbddb5342f2438eb82df5d3a1bea3913f36f4949b53dd9c90795f0725efcd94f` | `bbddb5342f2438eb82df5d3a1bea3913f36f4949b53dd9c90795f0725efcd94f` |
| study-preflight | 2 | PASS | `2477dbc2bec84a3a689a4fad57f10b00292a16a4d387aaee1a9bb960fb2d119d` | `fa1f37edf322caf9a8086d37c76932f39c21fd61b9e8cb561d319d286391c9bd` | `fa1f37edf322caf9a8086d37c76932f39c21fd61b9e8cb561d319d286391c9bd` |
| study-review | 1 | PASS | `071bd9bbda5a99992bc7fc45b9b2c80810ef0b109c4a9689b5f7a2c131e40ef8` | `96b09abbaba6d8a12663820f1014121a0d93ccc545c49e2a99100b20283a41b6` | `96b09abbaba6d8a12663820f1014121a0d93ccc545c49e2a99100b20283a41b6` |
| derive-synthesis | 0 | PASS | `4e277c4b947df7601031715583ff556bce1c84182c1dfd4bd9bb6b35250e4d9e` | `b22b53193b5d15e7fdb15c61c63476a0a62a0e4f2bd5c42d4ebd324ecc81aee7` | `b22b53193b5d15e7fdb15c61c63476a0a62a0e4f2bd5c42d4ebd324ecc81aee7` |
| synthesis-preflight | 0 | PASS | `f8e7f743b7d24481a8120f914550a52363e5bcc66eff1891aca10a7d9028a807` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | PASS | `d39c2c5fd5c9341ab633ba6dd3215284d5cd439dfc702df5525f2eb0fa603b64` | `069e7e880066ca451f5f002dc7bf7f8efcd1f11bfdceeb60536943b509f69bb0` | `069e7e880066ca451f5f002dc7bf7f8efcd1f11bfdceeb60536943b509f69bb0` |
| derive-homily | 0 | PASS | `a50031f80fcb5f9409310da4e7e606b5af52d8e8dfa89309c21f693de8425b19` | `911e13332a9de398b712ea76a40cc9c63125c8d4c9d892e2c65a3f7978624b30` | `911e13332a9de398b712ea76a40cc9c63125c8d4c9d892e2c65a3f7978624b30` |
| homily-preflight | 0 | PASS | `818da6626a2d6e98af5ea9d82b28d3948f00633f2884afce5973915e0e6e5160` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `83b91d47d7a2d18d64203a4f40efcd44c5b756bf9dc9ee42d88cbf27e5d80184` | `1aab2fa0445838de6da4895a190cfcb5e3758a83acf92b4ed72e726c9a659e05` | `1aab2fa0445838de6da4895a190cfcb5e3758a83acf92b4ed72e726c9a659e05` |
| build-artifacts | 0 | PASS | `f3dc97b99c30c823f7e7a7fd79237863abc8cda65848a1c3f20459f262043789` | `0f22f3363eb5ffe25bc9b201f1e66a092fb56061f609ca7943fac65496c062e9` | `0f22f3363eb5ffe25bc9b201f1e66a092fb56061f609ca7943fac65496c062e9` |
| artifact-gates | 0 | PASS | `752ae8c6abb14ff54e47931eb7ec24fb468594b429261206ccd9225a2bcaa52b` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `493976cd549547162cad217e9bd34f435bed4a3f33b03254084afc74382b38d6` | `e63d63d8a49b5dcbe9ef72b8d5ac4cd593ecba0d5e230057935a6d22277f8be3` | `e63d63d8a49b5dcbe9ef72b8d5ac4cd593ecba0d5e230057935a6d22277f8be3` |
| web-review | 0 | PASS | `70b664b83d7090bebcd245a4d7a203ad25e0f8d2d447f0ea0b6e69d30dcbefd1` | `70a3a9424907ebe4d9d998246a4934999a7aac46f23844eeb19ec08a71110e1d` | `70a3a9424907ebe4d9d998246a4934999a7aac46f23844eeb19ec08a71110e1d` |
| install-publication | 0 | PASS | `10cb60c1863f1fe0f5119e58687bb615742dc99be7163d639795c0a7668885cb` | `ae2a24ac63bd469b552bfc8133848ce825e4bf65d8588afaca1df182096e4e0f` | `ae2a24ac63bd469b552bfc8133848ce825e4bf65d8588afaca1df182096e4e0f` |
| publication-gates | 0 | PASS | `75b0688abe2dedc6211b390684a3e8df7c4324baf1a9ca228dddf107324e32d2` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` |

The run recorded 30 results over 30 packets, all of which are preserved verbatim under `packets/`.

`interventions/` holds the 4 manual interventions this run recorded. They are unencoded workflow debt, not acceptances.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
