# Actual engine results

Workflow `proper-study`, version 26, digest `3b524a6d19df5980ca690bb96ab62b16063d814580590c05f30f0272caea733b`.
Run `1a89b7e467e30160`; seed commit `06029438b229b8fe3cec36f0bbd16ac538381596`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-lent-to-palm-2027/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `2e5bd0d0a280ac9474d6bf5cf8cb471fc9fe4c1a6d05b697428a870abfcdb57f` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `2a27fab9fcb9dc345c8ad4a70bec2efd3fd846b028f83deb6a420aab8b471dc7` | `9e402c2fd560b8658d7911df642ec58fa205f4d6d7af4c85bc2fd4e872b41a69` |
| research | 0 | PASS | `b1a15249407d43bf1cc7e59f6dc511f70f9da81e29a5a883a453cd5abbcb215e` | `ea58754e17153d3b99d6a540c75f587ce214b9329cc47b792d3e524f5bff63e3` |
| source-registration | 0 | PASS | `04ca62e33633cd2940c6e3f69a34754183ba557d873a79571e12e053ebfc5f2b` | `1f077f503be5a1dee6671eeb3104d4d45b2dcc66d76e6e01391b958055e9fedc` |
| research-preflight | 0 | PASS | `80f18ef8363f02f44efb6efa865cc6038c841347f75bf3ebaa966f7641aa2323` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `6f2f53be478a23ef53da5a3d6f9e18245279b749710827540032c2a12bf944bc` | `4585fa1e04fd2f296391a8b4daa61ec0dbe745e5a24745d0a9d9b50e839e24f2` |
| research | 1 | PASS | `8b67e99dfaf4ce12f3a72d6c199f9d600372ee89a54de1f2a91e5adc675921f3` | `75fbde08f3cee5d5054830441b3304e706fac0071d2627db60f3580a79daf45b` |
| source-registration | 1 | PASS | `53e3bdaedd52d0e2dbbb26301eb1c36d12be4f41c7842c214b1f396840593e79` | `4c220aa4ba91c64327e35709bab4cd8f6c936245b03caf8a431c2bcce327782d` |
| research-preflight | 1 | PASS | `90a0fa609a6b059a4abe1a70c36dea97d29af265eb30a2fefc3964ddf9ef89b2` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | PASS | `b588ed8d45dc1dce2610feabae4dd11462a42141e24e4cbd703a75af9d1d1bdf` | `9445c125b5e62db5232280d30149c5701e6620e0a4dcd495b590f3da05ea82de` |
| author-study | 0 | PASS | `cd2ec9d68fe79d59a8a93ff882a75f36635db78a832efabbccfa4648029136ed` | `2c307ba527a4a76447ed120fc492a5bf5281acc80e38eefce8ab4c41b1385ce7` |
| study-preflight | 0 | PASS | `f51bcddb69fd6b33d7b59ffa0a591e4f2223c0458807d35898e6f3cc80777f32` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | PASS | `b0f6fd91264e41e4062c2a58bac1deca23cc871545c8de667127126056425759` | `6d29fb901be903c8f653fb06f8f9230bde026b5a2529c43d61437375097c48c8` |
| derive-synthesis | 0 | PASS | `4fec0889ce276a80cbdd61603c65f672ee26a0d2c2415c2438ffecb136179603` | `e6dbb5e36578ca264bf177ab01e1036f14ea059b5b035bcb8139c9a1b6e883bf` |
| synthesis-preflight | 0 | PASS | `3dfaccc52b2860e42b55f5cc1a62719d5c68a2dc0613133002b2ca0d2b38f22e` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | CHANGES_REQUIRED | `ba1db4af869ccc48c0ff84e0627132310723b64fc23ce904c18da656935308a0` | `d4a0422525732393fbaf683f5e1da3f0db646e8d2260b03f784f97e7020f18bf` |
| derive-synthesis | 1 | PASS | `fe66c24ea9d434773dab1ddca4181f47d07c6fdf8a129d18716eacdd8449e01f` | `dc2f692f53329e5f28900b9a134be28f56630727131c39cda11f33b7b6bf859f` |
| synthesis-preflight | 1 | PASS | `5eaceb2b8def7d23ca01564b5a900ea87900191280ec5d82718741ddc4ab6f49` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | PASS | `a1a65940933970a65f79fd2661e21dd5a999b88cf2ee0c456ffad47e988e12e9` | `4665a31dd8d8ca35c4741805209c744a2a1ad73b1ebc794aba0979975c924468` |
| derive-homily | 0 | PASS | `07ec8732d9bec9612de27f744e6706dd5333a06c3a1d9d09f4e8e0295494316f` | `40d19fecab0de1c0e9fa3ffe09a8fb49bbd337c4fd99b0bc3ed19bdc32b845aa` |
| homily-preflight | 0 | PASS | `d0b5cd8e97c263b10c8a6cfe5a15313cdafacc0adc5709d56ecf9a54d7d75f98` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `2e10db294936e44061e2684a476013cfc1543e887fc4de82dd9dcb92ebbbb97e` | `52e0220defde1188eab76e442e288b6e2d3a5903a53caff62f076ebac34afd93` |
| build-artifacts | 0 | PASS | `dce3a69b7c3ea54dca428d73514d6a0885fbdd910d69a7c16532c759c3d70c5c` | `9a536e6fcfba9634317da20daf22ec4aa960030297163c169ec0cbbace1dd772` |
| artifact-gates | 0 | PASS | `ec2bf6de8565ad74d5bcd90c8dbaeb3bd4fb6f74fec40d323ca05374b9b2256c` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `9bc0da626cc91551ba989a1b96558724438a7671b207533bbea9cf01272e4fc4` | `8b1e5c4c59e2eca2707966f91676c0f67500666f4d061f229cc7d01adb7ac49d` |
| web-review | 0 | PASS | `cbdb2517083600d7a16a0e885491d178be9aa831b9eebb2bd83701d7233ab9e0` | `646509dcf8c41090c434bc310aaf7b482272bddc77e9879fe1b552c5896ce24b` |
| install-publication | 0 | PASS | `e647b277b28ffe84865ef4f80e90af1a639c97d8b3ae86281d10bff9dd7f2c54` | `2cab750849b4da96fccc34c2394b184d1c8e083717623e7adb515c61474922c4` |
| publication-gates | 0 | FAIL | `55f0f0b212dfc0fa32703dad88abbdba00280af79393820962aea17df91e05e6` | `4e7a8bf156989f310459984c34739e3023c9278e025a72615d7a6da4af0675cb` |
| research | 2 | PASS | `cfce921dbf34d5145a3ecf0632f37106a28cf3e14c08db2751c482a115b49c13` | `34a98d8e8340e4d3021f4d996021b273d2bf7b952645200df3ce6feae0916c43` |
| source-registration | 2 | PASS | `18bb05fb6fdc170dedc8d7edf1a549fe93b318d712beef741c97ac8110cdbad8` | `31cdeb5db5c888aab83a3c1689c955c5ee2cab33e1af7185ea39f83a6eea7889` |
| research-preflight | 2 | PASS | `08821cf5945c8fd192d57a898016198b16bdb877036ff58a4745b102c0522a9c` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 2 | PASS | `159adff9074215a9693ec9992af69de30f3a0f84b1627c5d869011d741e0b810` | `f7e2a02f3b53f540dfbe6ad8102938e4226663b585254e57550722558fd7f2e9` |
| author-study | 1 | PASS | `5d69020f98f16c84f8f82377c65a853990a52defbb9653cbc812b65e72c17f66` | `1a25d3b349fc8ac024e213bcbe9b16570e3d5c7147c4b42c8c11c685c302f73e` |
| study-preflight | 1 | PASS | `59eec86e919d5d2ed34d7fd70d1dbf715b6f6107962c307dac7cc9ef48155736` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 1 | PASS | `53ead68be749395cb7a80c62874230cbad91b0b6bdb98ff709dbd64cef721720` | `e42262f3daeffe15324ea74c5e47309d2322ca331bf61f8e54aa4277e4cb6878` |
| derive-synthesis | 2 | PASS | `3b1b8142d2429ecf630ce46fbf9dac3be08cc773f96a4c4ec66049cadde5988a` | `1c5c332db56d51e3b70346fcdd80424339551e0bc5bbded66b2e5ef8d8b655a1` |
| synthesis-preflight | 2 | PASS | `ccdbb63d0fe065ef987a9b55b01113ec3d57a7588156a6c8388e7224d3ee9ca3` | `42a2ff6eb1fbf1e3588bd868fb35cdfcf87527144fff18ceffdfdb4cefa15e04` |
| synthesis-review | 2 | PASS | `d3fbe02f1c9ed37be23daad0a54845de62e03f45ae8c431a7dcf4fdb30bdc854` | `62278f6ba602729e8c11701c9f08ee3b92d5753ec842e0705b9191ace27b595b` |
| derive-homily | 1 | PASS | `808e8b220c302394121f949c089645747d66bddc00615839944afea4364a0ba2` | `c2a34fd45184f5a8732408745cc6aca26b002efec6346f4e5683ba32947a3f29` |
| homily-preflight | 1 | PASS | `6b19cea7f03ffc4746105ed6422042df54667d160e60f57c6b6b1a34422f98a8` | `dd64e18d636bf105c5b251444195d128462ca7f80ffb809f123598fc42bea5de` |
| homily-review | 1 | PASS | `0d7d0bee9f4bfed0d00d60d828d74d863c37f6f2c6959ac57484764a36b4ed85` | `954e36b1d8fb26b05b3b25c24d55a6d828f37e3a3095e6a9ac36718531a8574a` |
| build-artifacts | 1 | PASS | `d6ca1da2db85fe42a73f1846360a66a66b9361228f988bb93e5c53307442ea65` | `85821cbc528ed1cf45c28ae1f2aa23c6c7bc466f8bb69263205f4153511ad6c3` |
| artifact-gates | 1 | PASS | `39bb8a5b3b4c89a00effd8112bdd481f8925a00fa5d3380e1aa905f7c052cccb` | `8d6a7c139b783c8489d67a5012f7cc8e3099b15e615f90603c523961611646cd` |
| generate-web | 1 | PASS | `2d5b54b0b33c2e2423ee8b7400b864c07615be76845a04827e6574aaad6bfb2d` | `0af81f3a6dfd22faa7b08d2d471ee069d6dd825b86d8b43d77f6f293787cb438` |
| web-review | 1 | PASS | `b0653e57039343aaba31a4fe9e1ce44bff533b05952a8e65decf46c5a768dee6` | `62c2d2a62186c96356cf0cec819a281309f22fd9f77d2f4d216a6618ed14b3aa` |
| install-publication | 1 | PASS | `2ba673be4d754c4988b5428ee9cfe78cd5b7672c2e0357ed397ca849f60646dc` | `758d99ccd08cbaa13d0f5d281fd09e1a86a132569aa3e00771d7453aacb611ed` |
| publication-gates | 1 | FAIL | `acd413b3ed30a2f35608909f3ed20c5bf53baa488ad4885d723369ab15484b17` | `8c3418c9c5862611e3c7deedd341343a681f74a8f12a015b26b7221f9ebc3523` |
| install-publication | 2 | PASS | `c2799fba0ab3f46694adbe085562ad5ca7288a75022da964e0edf1b28ca62836` | `83e69d280a80a1603aa27a77fe66a5a3c671b2e8b70afed00ff143d5f147f127` |
| publication-gates | 2 | PASS | `e126c42f0ee8b3867b3eb5913dc4f2ba2e17c6a8a7ee524ce515d241a7bdbe03` | `cef66f911aa31dfbfa5d61b58ebf6282ef1eeb606192f127f25d491b812ed0ea` |

The run recorded 49 results over 49 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
