# Actual engine results

Workflow `proper-study`, version 22, digest `bee5410c0b9839497ff043870bd587b2a5e50373b1ad427d4f5fc6ce9e518e47`.
Run `d3e95b1e15c1086a`; seed commit `a03044d4597f76e10fd981314c6e4d6485a4da93`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-epiphany-to-lent-2027/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `6ceeea9b82c9d8b67f2d220881cb634a60b9b31d8463e11e2bf7168983d421b1` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `235985eb45f4b868d455d1b43c5f3ac33359022363a1f97057c47961c01866e8` | `ca00ef252733de53ac76d3c8845ab75c7cd8de2d7b56dc1f4410e81b251b6e43` |
| research | 0 | PASS | `ab0a5353476c36474df63c95c56ead4e755b485276398f3abd21510d10659f2e` | `fb7b19d1d0ec6297680665dfc9839c97fd1835d06d69f6ded3eb6a90db74d104` |
| source-registration | 0 | PASS | `3fd5c7149dcb008aa42e9d2abe769454a6d85fcb0dcbb318e60e318928ba0603` | `3328fb362bf6ea287ce23fa0a997f5adbb05ffe29db9a8be18943ef75c4cff98` |
| research-preflight | 0 | FAIL | `1748d92e607ba0bb0023f3df3590f6b1fca5113829035b3fa940371ee19bf1d3` | `3b37daee972ae1d0e71db75ed3cb211ab3f353496981a7fc55348e9d34fdabde` |
| source-registration | 1 | PASS | `0c720744a3499187c034f7957a24807e03f87c9f399436fb3ca907d86f5c4bf7` | `ba0dd219b0a72cb3b945da0b5cfd9a114a1ae8793a5e0782aca0a02ac560a515` |
| research-preflight | 1 | PASS | `a9bdcc0a02f7c5107d440e3843a175780eb595e257e86642364f4db35e25347c` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 0 | CHANGES_REQUIRED | `42f26f44321a7ef0951db03bceb0661a0bb8b79437cde358cab50dd6b494caea` | `31e5785d3c676e6cd2149295f665958e7b6634860c2ca705e6841b154e266128` |
| research | 1 | PASS | `a3788187baf48c7320fcdc1afaab6f6585e71a531bf99ea4586d492f09fe97e1` | `4f274ec218fc9107dccf181e5ea6e2f1d5ec44693cccec6c124bda25ce7befa4` |
| source-registration | 2 | PASS | `6eae671e86e5c197d3cf2dca418743742c695669216581f1ca5f207b65a69796` | `7b97c44468ed9dcb4e914cff7e21e16aa7afbe5335877c4b7b12b073e4d6b9f9` |
| research-preflight | 2 | PASS | `bcd9fc2ea727ec760c8c7f42aaf21a613c3e2e2df272d57281b2e5307aa13fe1` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 1 | CHANGES_REQUIRED | `3e77c597104f1b719b2762a0ecf7755be346f677113b1a7b0e59954478ecb3a2` | `a6bc613c506960b1b183b9accc8a80763db5f62fd7d4a5f39de3ceace7b6d71c` |
| research | 2 | PASS | `29eb4b17c166309f50585e51c968db6a6f9c950cf21644d96500f5d47de34e36` | `48186447bf58bce57e89f4f2f9c08c50194ba2e9155e408546f7d8b49653f5ea` |
| source-registration | 3 | PASS | `36bbe8a629f2feea94b4ac104b2dda259076fafad59246e501c5f595e86c4eb8` | `384c3746c26eab24d4fbbb313af3c859f7784ffe0c4b31eccaa7c3ff5ff6a50f` |
| research-preflight | 3 | PASS | `a2c4f4d7f1cf26891c64dd367fb3475f6168270f63866dec505c55bd6b746be7` | `393e6dd007262b9fe6ed5110a41f98e20f390d80902c760e27d7615b35658411` |
| research-review | 2 | CHANGES_REQUIRED | `2efe1c30fb1d75ece26f5864f1b919bbf5f98e48b702ca2b1e27e83d3bfc4d48` | `2524a99f77030f5c17ecd416df37e39c42dab3dcbebf48b1f5f41015adec9c70` |
| research | 3 | PASS | `ce766ba4a14cb64f08c1d5cb41bd5de2c24b0a30916d85ef8ad64f47e7ee57fa` | `2db3d2d77b318de11c59f7f81832d3793c8b8d8a300ae8c3bad4a256590f027c` |
| source-registration | 4 | PASS | `21994b013b96d024733f3e6b48cd03f48e25c088c1a963320da9c320572875d7` | `96b392bc93c66d697ab435e0ced70dd56771d0c3c25cddd4939f40bdeac57ed3` |
| research-preflight | 4 | PASS | `7d60cd96b89da6b7f21547a4bbce602fa2a5d61f36fa3e28f83e4a730095ba76` | `e382c2437a356bac8bb1e7bbe2abb89025f1f1778ef020b24b0d340e52d90be4` |
| research-review | 3 | PASS | `b8cfd9a4c437e8276464c4758301b177602095bbf5ae99b9f30343dc4cf9b3d2` | `5cd24d58ac84781bd825793cb691b35a877fd76f64a2652868a31bb2fecc1120` |
| author-study | 0 | PASS | `43939b352d865625a7904ba5f5414f9dc1321a4829b4c3fe733c8eb5c3b18d90` | `d2ae6f210cd57825fbf4aa27aa2b7e114c7ec0102bfe5d95ec8c931eefc96c88` |
| study-preflight | 0 | PASS | `6a8b99195124ba81b527d6f31ef17bd64bc5a442e3a85d5a03a4b8fc7d541b35` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | PASS | `4ea057199d006abe6696f1e3a48607671e767f7738923dd6d0de06452245209c` | `4b176c77e51f93cd42906648d922735537150fad406ba398cae40e498ea91cb8` |
| derive-synthesis | 0 | PASS | `88a69ac4215f012906fac69a616435da1fa50e96afd4ee7d3a0ed4725e73179f` | `c858ab10833da6cc8702a452f9be22e5905f07623ebc81e94450cd1516712587` |
| synthesis-preflight | 0 | PASS | `70a6d45fa9670050b87916e1cadf26a44ce880b5710c041759f37b0115820b02` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | CHANGES_REQUIRED | `f49534dc093a98a60095db6ff8ec6caba6b67f5aa185658fd1156e2d6a6528ed` | `e7334691a510a3259c639ce0d5116e393585f0243fbb0135d4e4722e6245aff7` |
| derive-synthesis | 1 | PASS | `1c11b0585d845adf3f8bc3bef5877c54e60bcb50ecb8c82e6acce29f70e6e65e` | `a476b1475ac1c05a30909042a44ba2645233490e2d100f0b44d6b8aee5cdb766` |
| synthesis-preflight | 1 | PASS | `396869bad9cf03161f1001bb8dbe048ad66eb3c73c2982b0206e651a2b4d4ac3` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | PASS | `7edb42b8134900f79b8426998271bd2e7f196e27f01f483c767fc0a429c49114` | `790e921a868de9a4dd3af9791a9b10c096869b86b53377e934c1dbbd3eca895f` |
| derive-homily | 0 | PASS | `4d8291f7b306652c9f02894c9bf07befc65f1616c6aa6ba6159c71ef69499180` | `2632ea989203b23653344b8fc22ac1c934fe141817d082a713e9af3409b65271` |
| homily-preflight | 0 | PASS | `f90b2509315d54e8830b4a61f11e7416110da0a8ebf979c851e40286c52e4f03` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `ba32fdfece01079c12eaf6f2e73aaa24f8d54d15c63fe87a0e7c59f2bde04630` | `c641f6e2f2a2b4b339c6f03049ae165ec37fcd1cc08d8731e17393628a8c6ca1` |
| build-artifacts | 0 | PASS | `338f5263281588e8b04df4ac907e5ca178f2d96eabf14633ac3b15689e8cd048` | `428f208ae59ad3c1de9b3bf0869b87287c31bdc7c7d3d15ee1f77ca246965cdd` |
| artifact-gates | 0 | PASS | `712ea501415aaf4355a042603a5a25490eda4d08a035b284582dc1bb2034656e` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `8f8f1b61791fecbc291d88025616293066a987cfac46f6b14707766c485bf6b5` | `8e21e768c2a6b5982feab5d71a5110d93e35d4269403265de28e5e5c26e0eef4` |
| web-review | 0 | PASS | `401cb01e64a0cb08b19f3c63520eba48a60d1a2522ad9ce553fa7a21d2e9ed5a` | `d218be75e93edcdc3cdbbaf3f83d7fe0828f0aca2d70112badc2f8a75a34c898` |
| install-publication | 0 | PASS | `735acaacc4e47f15a7d52ae47d1354017ac54212740278058742c76468090108` | `62917abf6e4374c2bdc23b2b0acfb0d437acf748cedefbc421f1e37d54c3c21c` |
| publication-gates | 0 | PASS | `4894287bd9774e66ee4af493ef453120fd5caf6d22b72e2cba8aa3b6e56a35dc` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` |

The run recorded 38 results over 38 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
