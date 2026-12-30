# Actual engine results

Workflow `proper-study`, version 24, digest `a9ad3266dd87928c1db2cfdb7b4dee20cec7a5c07b8d1e20fe064190ef84d823`.
Run `7fee0ad035669186`; seed commit `3cd1ad8752c3ea666c8e93a307fe055f4301f888`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/claude-pc-s05-dawn-production-2026-12-23/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `ebe4a1df41ef500cc7694a331834271bb0a8d40d86b6253ccd3edea0e9b4acd3` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `75c2ac125e6c3e357c58369c8b18ed497093cac994f42a5a40355e44d953de78` | `52c59bd082c715b00c421bc3a2e0462edb79d04903c908ac9a7058089753ed3c` |
| research | 0 | PASS | `3b55587173a39f257bf8334a82c11eab2a7d0b51c428ccfb629e76dcab19a820` | `bc2a04bb911b95001fcd2d330ccbb1dfbdf6c42892e0648e347631e5a4dc8a9b` |
| source-registration | 0 | PASS | `954564cfd40888c09e26282d4e48bc664c4c5b192cac02d42540da6b8c6cbee2` | `76aa68238a677097ab12a4f5d44b8af63a8f8c0eb84d2ef2341b57dd736fd0de` |
| research-preflight | 0 | PASS | `42b06dc29d8bd079fb68d08e4c7025a69ad9f8d1c131280a021fc0a80891b335` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `e7afb3d6b255a17573e4e8d1f28abc08bf040e609a5a5a2ee2a42400043e8dd2` | `ec21a3c9da4f0d06a30530f0d32a900daa0ae25b72ab92a08572562d868fe36f` |
| research | 1 | PASS | `6f47093e9031d2c40fa3589b8593381f85ff255709ff6dd92a7fdc8d385222b4` | `a8d00efd97b1dfb0d0c9f1a960061af4df9fc3a9faf220e37855cf91e336a847` |
| source-registration | 1 | PASS | `5d69bf05000a31beba234ec3791cb4fa6b0223d3c0dd6d432e07670a47d2bf0e` | `fd6e5392467a7844d854bc45f611c3fd69ac117df9cb704a0b091b6114bb22ec` |
| research-preflight | 1 | PASS | `d099cd3c704e8fd22c29a0f26a86bdd5f2e83ff4808e363872f200971c1b2d63` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | PASS | `b09ae2151d36fda7024781d9e825096a440c40faa2973c5f5a7dd052cdae509f` | `2483dd3518bba11074fdc58a2968c5aeb9df7bc3ba09020bd72284eee727ec06` |
| author-study | 0 | PASS | `b65dbec10bfff1c32b8485f9bb9a35d4c002703871dc5c7d0587020f56a1bae3` | `e716f246a15ffdf67fc100f6cd53147919b9a905ccc1faf0c04c75596de9e7b0` |
| study-preflight | 0 | PASS | `0f40e873c7d98dfd02aee78142ec94408de0fb86cdeec596f57d24018218070c` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | CHANGES_REQUIRED | `91327e3cf629cc44dde9c1a687e73bbf2843e2904a79baf168adfb2c011b48bc` | `bef07e89a0b8fe148209fc2f7a1e1ff99122079ff4fbd8bcf76a180d56b1de50` |
| author-study | 1 | PASS | `8473d765e5a16cdbc16939dff451238c6d0475be0455cc3caa4c938ff95f4983` | `3694a4c2c2ecf9620824a8aa8864e76ff071af1f45919862ead1df06401592b7` |
| study-preflight | 1 | PASS | `c3e88e88a406dc57978eefb107034cbb27f051e4b6aff50b0431c68d51bb954e` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 1 | PASS | `61d6d80008daafd112305e0e75e522a148dad81afa343b49d50d1738449ea41d` | `a198ee39f4ca806f28c8221889d6271e47f94194f98cc83d8edb2fe874f407c5` |
| derive-synthesis | 0 | PASS | `26d9ec8131d761f33dab9973f3d6a861dc09a712821027d60cd3f1584232bf75` | `2333ce9dc7829191daec9738cf8d31cba19304f6b83d213d8bd7dedbe1ae7990` |
| synthesis-preflight | 0 | PASS | `954a5b263ecdb99dbeb7efc4131c455a625aef794b657038a1e1ba0bea24aeea` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | CHANGES_REQUIRED | `2bde9350c677caab6ddf28f5403be96c2713fe4984cf307f82154bdbc20665b3` | `0c678e28860f6e376cb8f6c6c0b905316f992c7c83b20373edadd9d239049f90` |
| derive-synthesis | 1 | PASS | `6714905739c05bb6e4631ef676b910ca029beb4ca56c7413c542dcf8f57341f2` | `54781df1890759bd0e751838d5c9b264afd62f861fadbf9bcbe01a525233b867` |
| synthesis-preflight | 1 | PASS | `b751b5573f89c4f3f6d813d153a502efcc3c8df7068bdf0a93af7a24371ce4cc` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | PASS | `cf25d37972d7ca8891e2c8ae7aa6bfffb30267cb0483952a864200991d17cb4a` | `77ea73f5e86f1915b59f5f0b74d38f8b47bbef6300306da420704844548284ad` |
| derive-homily | 0 | PASS | `7a4fcda1183151ebdeba40477050701cecc811d84f3c3eeee06ecb529d7c16f9` | `b53b70eda72e298490de397c9a5653b7ecd991e9810d0ee1c3015b4ab5d0507e` |
| homily-preflight | 0 | PASS | `32e7d71706950a1fe9ce80f2b2e46053f68b3e63d5c5c759f86dae1472e8970a` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | CHANGES_REQUIRED | `8ff2ca8b40d49259d627411bbed285f6cdec69d605719c80b952378a8da60888` | `b77535cfed84ef66717f046098ebef3e04830af1e1a94d498c53c48b9b8f1cb3` |
| derive-homily | 1 | PASS | `5ec2b1d6854cb34a1e2b79fd283681416d8e61f479af23824d1d44ccc8f7d62a` | `b7a1c98668fe988fc65510827ffe83a6b51bf978d8f9b25987ea11c932c95e29` |
| homily-preflight | 1 | PASS | `c1315b768aef4807d39d02c01645927170b4f45308d1be6c9c3252a858274622` | `dd64e18d636bf105c5b251444195d128462ca7f80ffb809f123598fc42bea5de` |
| homily-review | 1 | CHANGES_REQUIRED | `a7a662e8c3622802afda01fa2621e4dd897f1a36f8dab57f5bf9459e6b9132f9` | `12acc8d5589e2cb52dde40777948647eeb93f04783c3c420c6b13813aa7f7c20` |
| derive-homily | 2 | PASS | `9952cebf3aff22ae79cdd46931c81cdd897270f78bffaf9ae0538b731faf3316` | `20fcf867a497cd424ebd7492b1f48bf5b1c21f17dadf6b5140f52c2caed948ab` |
| homily-preflight | 2 | PASS | `09e5f9f70dcb51bb2b3666fdd806b452ee8772fd940d6dd3eb0fec4dc524510a` | `23f1c17e63456e714c79689645f3e2206f31fb96e970e1fd50342e8360141942` |
| homily-review | 2 | PASS | `81181048c0904c9f6dc4171e42142aaaf94d5250c2bc93fca59dec2cadb2d24e` | `636a7457eca0707ce58c10515db65542186bb69ddd6cca387f1e0cf33f5ffb31` |
| build-artifacts | 0 | PASS | `507da2af977bd6a65eeab2902e705d5da74741c53b3bb7cd1a311107667e85a9` | `4e21cc6debb57d0d03940afe824a6bec7514c4538e9479284c0438873ebc0d83` |
| artifact-gates | 0 | PASS | `1e57f643cff484f99efd2b7e9bed5820ffcef80ce5823223260162473aec9a5f` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `d99201582564a983709ec2a851ffa19f76ad3d78f981f5543edc18a172074499` | `e15bcdfa6e6f1859ec546fef80779d002ed0e2f0be2d3c793e3880e34d6b3c27` |
| web-review | 0 | CHANGES_REQUIRED | `0a5bc7116588b79dbda00624967d3abb53019a3230572b7230efb022db244355` | `21088e4112faac5fdef8e70ad90ee292e151b7ff302e601822ea3058c934872b` |
| author-study | 2 | PASS | `9afe26556dfa83f2fe62969a6350f8d03e72bc5bd619a71aa6dc6b65b6a9117b` | `d3b758d15fc243f17a4f7fd72777d3b69342e4d44796e7616a6d696701cd158d` |
| study-preflight | 2 | PASS | `84ea60a0c3a4aa02b1d674e76f02c2c8a3db6c6f495133039e2ff4e5cfc7fc93` | `fa1f37edf322caf9a8086d37c76932f39c21fd61b9e8cb561d319d286391c9bd` |
| study-review | 2 | PASS | `9db65edb42de251797238a80a07a2aac6b43c8a41797f52cf166846aff515ffa` | `83efc3035fd3d70ab547d97d6e5080d7a4bdec8dff023f117af89b4409366e14` |
| derive-synthesis | 2 | PASS | `a625fc67bc7d9654326b0f47ef7f76ebd287e52dc70f204502f8407917599038` | `f5be9fc7a473a297a8bd1c0e3f98d30e2cd84c0437ffb7108eb5c26e9499b3db` |
| synthesis-preflight | 2 | PASS | `cf89b7b15c603375fd2bc5277975ba3e12b82c814eb3c9ed948bfd13dbf6e2ab` | `42a2ff6eb1fbf1e3588bd868fb35cdfcf87527144fff18ceffdfdb4cefa15e04` |
| synthesis-review | 2 | PASS | `0c9e14e4eddffa42429cbbc2ed6f5942d0a5ebac1a60367c2ddb93c8eac8a225` | `c03abc78aaafc4e73417225399a6527d770add65d320a82238e7b0ce6f3ffa32` |
| derive-homily | 3 | PASS | `2fc2d789212425d766a69768b9924fb0c6e16c54b98e10796905170a643e75cf` | `c014f7a72092c09ca92f3b35ea5d9bb0ddb0644f753761c69b8ceb3a44c2691d` |
| homily-preflight | 3 | PASS | `b314f24d54b9e84500c30219540e6553db6989cc6c66577bb302deafbe9bd548` | `dc2361ae4eb46c773241ec094095528c61ac1ac30c6c9dacff0e6231a3c3e576` |
| homily-review | 3 | PASS | `77c74d366348f1e692b872ac3ecdfce37ede0c0b9595a95acbd13be2b54ada0e` | `c14e3cc308ff1d413f0b116788ce8c376917c815d990f628b22df8d876f7aff8` |
| build-artifacts | 1 | PASS | `52655db9d3c23b4f68ec9f2319b932836745373e72b1e203923b076f46e82f1a` | `a0ab6501bd84baa7373228a440245a91a9de1042faaf1ed4709557362e8027c4` |
| artifact-gates | 1 | PASS | `25cfabf5b0f36610edb5d246f7379e28c4b940715b12a7cfde5694caf5b907bd` | `8d6a7c139b783c8489d67a5012f7cc8e3099b15e615f90603c523961611646cd` |
| generate-web | 1 | PASS | `252b29743417c2a7d9b33392ec78ff39e235e35b541b0a70ed75b7d338b82777` | `f62f1c8ed1f352cf7092e453998c3bdf2a98d238f647527cdaca5348d1fe327d` |
| web-review | 1 | PASS | `6f9f3631cfcb995df158b5e01bc56623535ea654aa0902c790f3147f040acc25` | `30d6f46473c7af4ae5000eb58be71576e4224849b0feab53c7728d1f2ccc44fe` |
| install-publication | 0 | PASS | `b5a1e68b64ce3c97089f1dd62907189dcccd0241d96b44b49e707d05fee57e64` | `38bf4d18ac91eafd802456714eb8b162feb405e9666de46b82e0bafff616dd36` |
| publication-gates | 0 | PASS | `27fe502f1c8e56ce258229f2fcf99d923733020f56ec67fb3be86487b08048a4` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` |

The run recorded 50 results over 50 packets, all of which are preserved verbatim under `packets/`.

`interventions/` holds the 26 manual interventions this run recorded. They are unencoded workflow debt, not acceptances.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
