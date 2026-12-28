# Actual engine results

Workflow `proper-study`, version 26, digest `3b524a6d19df5980ca690bb96ab62b16063d814580590c05f30f0272caea733b`.
Run `30fc2257f40b0fbd`; seed commit `06029438b229b8fe3cec36f0bbd16ac538381596`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-lent-to-palm-2027/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `8d201d8f241c2df6a01ff12710bf9edf21f8b9797de16b4a091aa38f36133aec` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `2c34783995c0ad6541410e054b4850e05c09f19efcecea60d773ee17bf47a74b` | `0d862f7bb04c9cf73f7960b2beb5612f6780a10ec3972a21dd57514b315576a9` |
| research | 0 | PASS | `e9577c8644cf87216dae972f1e28e465b70806570bf4a137bd9e1fedab6cc751` | `972cf6d1ae1c28149f2425b95c72950fab71384ddc7ff4603a150fffc48adf57` |
| source-registration | 0 | PASS | `a747781dc6b485341377f089a5bf1a0305a85a87c52608d3f988c813b9e66e07` | `b8a94c68dd14d5f3cf6944810ed0689f76ce9964b3d72cba250fb1fb36482bb7` |
| research-preflight | 0 | PASS | `da7d543fc606fe9d9f7b79246b8d746bcdf41cdedbec567e8c0d82c3b5b7c0d5` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `cbd324fab6e19c80d8deddc5fa4e8668d5832b44d5388186a9489fe2f8984357` | `754b213a2427c769b0bd0eeccde053362dfcd2601d15cba25d66a826f662b80f` |
| research | 1 | PASS | `85c162a7cb3cefb16a5b555a0e8b47148eff994842d57be7a8342d372f541ae4` | `baf200659487824899cd6dc5475ffa6fd012ad80db690bda93e178ba659f192d` |
| source-registration | 1 | PASS | `fa22a911cdb0789f725efbb5871495eeb46f5b4276ab5063b54f70b0b1b067e7` | `e2084d24dd3a7c8dafebc8ed3baf2b78251bc0c2b36a4d9a1911b5d89d69cf66` |
| research-preflight | 1 | PASS | `6d0db615c282a9fd60c847c992a750db80a5ede2af68cfe36e0a7e271ff2d2e0` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | PASS | `300c2a82cb0061c18a010fc63488c00a53b32ca2bd1ee1914bec21c0f768df42` | `9b956c5374bfe1eb9559c12827093129a2df7d02c4a760a87d40b2dfd389f070` |
| author-study | 0 | PASS | `64b4e6732c948c694ccf011787c6ad1e8a5740f321cd0b82ace71f56d797513c` | `d0f4957cf1eae55cbc6bb028bede575bbc78d2f585948e65fdc691c31946837a` |
| study-preflight | 0 | PASS | `41ec1919f8d85bb383797c6911b4ec49adf1e31f7044fb9d86d6b89d2cbfa827` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | CHANGES_REQUIRED | `ee7f137e270c51975e7b01b903c814edf6d45b6b4402a5bf497c1d50a11569b2` | `55e09b23013d4826b5b8dfb6d995d281da6d60c01d31acb0d026ce6e08a26b88` |
| author-study | 1 | PASS | `448b49fa466f90d0bae02693db1dbe3c764df27b406dc5a1a3373e71374b0842` | `b0ec0915fa3840188f4687fd2f89d62a5ec9f7856d8e0fe4a2c6dd72ae7eaade` |
| study-preflight | 1 | PASS | `e2b39a98dd9b93599f893fb3ec4bac424a0bb8b0f092f9e89e61de07bc8c4ee9` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 1 | PASS | `1b68e2474786c9026f57aeefbe4fd5a262455e19144472b4dc8571080a10f312` | `8b504f8ec3fb1f2764607a8101a5f927361d11734074832e9d4c1888c8fd9310` |
| derive-synthesis | 0 | PASS | `7eab7645485e44a2693523d0e4d0a3b5395032f39d0aa1307c1b4a1d41cdbfc9` | `6905177436b9aa4ba2f70533e84e67a445a16b565bdabb0a376bbc3f8bd63a76` |
| synthesis-preflight | 0 | PASS | `ca04ae85fb22385916aab3d54cc5d1d3b6d72ea7b97742fc91ae93bd15dcd5a9` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | PASS | `f12948b1fc884766ec3b68c5ce14ccd726028fbcdc36acef059dd652682041d1` | `d17eea6763c9f97553f39a5f9c6386d9e9c833fc90bc5a19bbc701efe83adf40` |
| derive-homily | 0 | PASS | `0ba13f7781a1d9617dcc6b79649c4b0036d1668beab6b51a9dea9a351998cf33` | `266ac0b8e68ec53ebb751feae8be91b8ca669789d3df65b08f54a63e2907e554` |
| homily-preflight | 0 | PASS | `fb1540636a7d159fe76f8df7ce353f2a33092b70a9654c0c9ec0a80e9e2a04df` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `826bce29cb81d4b9c519cbcb79668cdab3fdcc4f85235058248f10a7a58ca0d8` | `d04c924994b094be43bd9c4cc08a309a1ea8ebe2bf41d57ed8f6ec5cc8974df5` |
| build-artifacts | 0 | PASS | `ca6d2151630149e48a0230c4fae5d81aa4d462c4b9a58088d813a2813f51a4ba` | `a8e72ed51a8469b53292059cdd2906371aeb628ef6e12396133457c86bffe6ac` |
| artifact-gates | 0 | PASS | `ab75d1e75eff1a24ddb42e186f6ec8a50118a2fbbf265cbc1659d968130e4623` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `62a85148fc31a21629249b014731cf685f427760b587604246e4220096c43a1b` | `33b6f674f310a71a862ddd70378af5a875a52faa57d6ea4a9ee9893313632164` |
| web-review | 0 | PASS | `e903c49a065842a8c0f8d373ff596f3e14c60994ce5d097380755bbeb04187e0` | `5440143f0b28d933a794e23fbb32f18875133ba4a2617bfdccc9ccb07de0b544` |
| install-publication | 0 | PASS | `45ca419470cc14b9eafbc9df98858002ed16e552df9b5427ecd674f218cc46c9` | `d9298918ffba10deba69992caeedac00e7f7c1d9d1d1e0bc01e3c5d49ff3e066` |
| publication-gates | 0 | FAIL | `cb7d1a07572455d7f491468d9234f8a2f8f5894871e316ec7849756a4d136cbe` | `4e7a8bf156989f310459984c34739e3023c9278e025a72615d7a6da4af0675cb` |
| research | 2 | PASS | `2c2e35d1a8e257ea515f7456186fc62cdf7596d020c5ee128c0e909ceef93759` | `9a038065eb861db82a6c119737fb5d0fe584ce370e6590949a8df91b32694c49` |
| source-registration | 2 | PASS | `9b264726fa5823d857b8a5bd2fe8697e67bdaada866c37401cbb60be9003a61c` | `b0d400686abb090f5b1d8012f80bc82a9eda84ab7dd366a30eae8a947216479d` |
| research-preflight | 2 | PASS | `61a57949a1dc18a5845f8b215079c5c6d622ed18a650844f6dacd53169057cb3` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 2 | PASS | `68dcfd3cf099b28b3322a1fbfd97ad3a87ace1f1cbc95bf3598fa3e1ae8c094f` | `13480f5658d37cc7817d1b30ffc702316a81d890c12ffbd57c519cab6557555e` |
| author-study | 2 | PASS | `d1dc911d6790d8a71765f019e287317ad3a2358bd92f6482ca482b5a8811e5f9` | `bace44cf55617ab43f3bc9a2d1de548b835efaaf524569e9fb4c466999d40a7e` |
| study-preflight | 2 | PASS | `5c93fe6f810e0a3d5de3a6669264294fa134d58240e1f959948d763798d9b7d7` | `fa1f37edf322caf9a8086d37c76932f39c21fd61b9e8cb561d319d286391c9bd` |
| study-review | 2 | PASS | `2f21c8ff2d1866911542e9d9687a48cd46972923fecd5dca2672dd203ed1b6a3` | `0a3d1b7f47a8afeca393e6c2822e0388704864c0f5f2733f68e4eb6acce55ab9` |
| derive-synthesis | 1 | PASS | `104e4e9bd49fd5923ec1254dad8bb195090a0182db77ca0a90789ba280ffe170` | `014ec3bd3819a3f0debdb79a62053f2b5413088e3e16850d920857176ede77b0` |
| synthesis-preflight | 1 | PASS | `52e443f29a4e2272a59340852e0ded30dce43e96f9f7501b091cfcefe70db001` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | PASS | `7875dae1b40abac08d9528cfa38a9759d62f7ab8177de11f3cb009e25a288c16` | `16d7c1c0041c7fee10b2aae14985b0e3c85aa5f13f8248acfb573c1c1907b38d` |
| derive-homily | 1 | PASS | `3c5534ba6dee13382ad27373d15fedf50e4944ebc9176cf77c48a0a85c14ddb8` | `c167ad542d8e796d7188b149a5a485dcd719bbcbc7268e2388a8a491c2e20ab2` |
| homily-preflight | 1 | PASS | `bdc6c046cda0d96129194ea55b91c941e6627bce52fdea704fd4221a34641a19` | `dd64e18d636bf105c5b251444195d128462ca7f80ffb809f123598fc42bea5de` |
| homily-review | 1 | PASS | `a9d18db7c5b4572dee52dc0a1d267d8e514299baacca81e015f21796153513ec` | `7ae49c59d471ec1f22a3b023a6c28a14a050a5409453b07332d7f0bd3e1e0b5f` |
| build-artifacts | 1 | PASS | `6158d578d1577cdcf4a5c7af635e0a2f26d573a54ce52569e7e9d02109bdf2f1` | `3e3d13cf77eb10e5f0a6cd1da9cbc0504306c8d5e69fdbf6d5ec37fc8fc51e1e` |
| artifact-gates | 1 | PASS | `d46603bd50a71bb837fefe3bce42e6043b6dff4e8e1f6774ec33e6dbe8a73a77` | `8d6a7c139b783c8489d67a5012f7cc8e3099b15e615f90603c523961611646cd` |
| generate-web | 1 | PASS | `50b420cb986c5436513fa0a47d8bd1858052c876d0818cb4193de40111b369ce` | `46bf3b555122046b0457b2b49f49fd5631db2d71f0d423dc2fa11c98987a8ea0` |
| web-review | 1 | CHANGES_REQUIRED | `af3efca99a995417d8374694f9d94fb14c06fdf168a0652c996785ac4d9b8bbf` | `ab5e67fe826e21cdfffbcb7e6c80d33dbb4ceb70eaa87a1e85b39af01e91bc6d` |
| generate-web | 2 | PASS | `bff147d6d09f657045b76d3ae9ec675f4857b791bf02bdb877d209648a893961` | `506956af2b081eb01db9ba0fc20e5a349115eaf4f5c433f83a24d28730251ea2` |
| web-review | 2 | PASS | `cca445b5b484d5f1cf8c0817af637f831f1b1c625d04bb5c9415b2be16768168` | `1f28d1b5739b34e261eb473bbc733eb8eaffe2cfdf297dd221914b57c04421b8` |
| install-publication | 1 | PASS | `24c7a9a8bb67885541a553e4c3e43da35de8492aaa75b23f171d902e50bfdc50` | `49fa6c474f416a6460a5fe7edb86dec50370c598e31b537dbe6b66ffce83d1e8` |
| publication-gates | 1 | PASS | `f04090371edf405773e8f4a826e186dba1eaeed8fc152698497c8294ef993f4b` | `ce997de4ddf26681d85bd5133ef4aaeabdfe30dc81dac9bde2a3d404c28d9717` |

The run recorded 49 results over 49 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
