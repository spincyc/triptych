# Actual engine results

Workflow `proper-study`, version 22, digest `bee5410c0b9839497ff043870bd587b2a5e50373b1ad427d4f5fc6ce9e518e47`.
Run `1067aac19785b8df`; seed commit `c4e81621bdf576e35ed365f398c829b81a8ac9e0`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-sunday-propers-2027-01-17/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `7d8ced68b18515a0a86897fdd1056534b1d7344b5f3972bf85ecb59ee4a906f1` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `8155f135161e3bcf8aa596f8a34cd8db2f654c35da240b3aee38d73172265bab` | `fac3472f263230875fec641d837d64609bbf5dc2ccbbdc49a280b3ef291bd4db` |
| research | 0 | PASS | `eac99933daa2fdb4342c57e8d01d0876f2ced057d44b6fcff1ed43bbb64759be` | `3c3ce1c049f2db091b629a65134802d7ce224d5a935d6f9248d0bdab0ee7fced` |
| source-registration | 0 | PASS | `6fa27798648bb780734c4b893a5faa052659857325baac09569cef6109f48500` | `52015e47faa23cb60bf4b943904a311f9a39d2a4e543ae654e4b8cd721b82562` |
| research-preflight | 0 | PASS | `8fbd965717bd87b899ea9e86baf24363e86ca208a9329e4ab022e6148725d982` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `4149f2fafddafc0b8c22326211aa88cd5c75186760789cf3d7579d901d4ba01d` | `60b9f31fee87e3c80c14d639773edf4de007b7bea582fccb69de6cbc7bb4cea6` |
| research | 1 | PASS | `ca93fbaa336ffd5a464781d7d578974e6c1961aa0af67889f61f3f611f8c1efb` | `f67515eb3e39d22ea9d45397d01f96ecde2fd131b5fea83330bcd602e3ade768` |
| source-registration | 1 | PASS | `ae69264f60fbfe9c58c71634fe5974d09948f0cdd174cdf3c85b06e43350d5fd` | `39932c81604e0125f98f40bca288ddf20aabb3e6ad2f9150ad4eaaa866737dbd` |
| research-preflight | 1 | PASS | `c96df0f231fa2454c7609381090028d49ccf958a5cd81954dbcee4ccb4b00f1a` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | PASS | `070801cb481e295ad2563a1d9c039931baef1d8b4cf04c517c9ee4682d4486aa` | `a5f695b105ec8940446b7ca7da72c187c03b52264a79cb6b98d4c6bd704bf49f` |
| author-study | 0 | PASS | `80f4caae77591283843da8e53391ff2ec8a6a90f33b98b6f6f73e2f3407070d0` | `40c1dd28edc67a2d2de65a675a9f59c87d6d9b60688e78c2a754c417c7808f8f` |
| study-preflight | 0 | PASS | `79fed1105920d0ce012938ee167d0bc595ac95bb5ceabef3dbd7c36da3c6feef` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | PASS | `437083fe042d3db9c6cd6bf445fa045007fe38024c65111a7a9768f593eb1c06` | `dc3bb0b14a5b88b7d7983b9b23a0b4646c48cefa7b9aef4e5f8e4665db1b4f3c` |
| derive-synthesis | 0 | PASS | `4c79dd2130434d905d83cd71e6a1dc7de3495b241e9bd00601b021cfd5d192ce` | `95ad0b5283e21a014f0312d51311346432864b2fde594f86f4f5415a01a39c85` |
| synthesis-preflight | 0 | PASS | `2ead9c8abdb58f80cfeb07ba61a750c1eb3c32c8e00a7ab416852bac63ed3977` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | CHANGES_REQUIRED | `60090ef663bc1703813e321678848fa86ed723798f24b1c1a003986019684e97` | `22a98d2d4cda84955b1a858ab829e33ef1f458ca73829f393df742d9327d61d0` |
| derive-synthesis | 1 | PASS | `a42054b60fb488410d833c122f670b8bb5d9284ae3d13bbe57e49a2d792dbae7` | `8e34339bd428ccfa1275882b3cf1d5608ec7367aa7c78a3047e9e3ef1b9fa458` |
| synthesis-preflight | 1 | PASS | `a612590168cfb56745804a540b40b9378b53b3ca172130246f2aa6118cd9ef72` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | PASS | `a31de56e3c23e62b2f44cb6e726f8b104b09600b88b6c8e75e935dc2601e7c2f` | `9bc731ec08ed0e22d8f7e62108112f596cfee5740f1abb85f35a925c506d1282` |
| derive-homily | 0 | PASS | `26b2f560a50c63e965a93a42954d336f517f7d421f4e01b7190496106ceb21e5` | `b49f109be0f8fab08cd2a5ec85fe6d2b6bdd901e7f0f8d8c3dfddf6537b49c51` |
| homily-preflight | 0 | PASS | `5ba213d28a33a2c841e0f5e615119ca5aa340618cd04dba3f81a4310bd3f1536` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `165dbe6411ef73befe37a8fc9b82ff02074ebf01642370ac6143103fa20f178c` | `e150c3ef7e2fc8c9ba3828ec4259a71faa08c639d11ba9e8f19819b828c133de` |
| build-artifacts | 0 | PASS | `247406d183f447330698832a861d9e4240d27fef398d365a0be043f4995fd6af` | `b6314772ab0f7699a54cf59c3b8dfe581bd18627675482ec4b550c748ce0e2dd` |
| artifact-gates | 0 | PASS | `01bd765927fe6d4bd1d8d01e067d63c7c61a34409ab92be89f291f59dc2a9a7e` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `1303092ab6aa80417e15c025e81a6d7b09b7c2bc05f85daa763e6fe807e7bd8c` | `25c6282580f93bb526f198f008ffa0392a3d1ffc3ee6dad36e0ac0194922d485` |
| web-review | 0 | PASS | `3d29be9fe4ae1903c3c599119f5dd309f16b257d7c31027acecf4b83b034ed91` | `db460ca0bc731de6a959de8e03255a214004ae0ed3d0cc3b3631851a23fc8f19` |
| install-publication | 0 | PASS | `ef76d5035705669414551c338409a00954d0a2d87f745562e981f652c4962500` | `1a056a20d3f1bebc73e5071260dff633282197c487f84abe19d2c40f6d9da0a7` |
| publication-gates | 0 | PASS | `02b32a8b1b14c347180619c362f7a8c0f36d70a66246241c4c2b72659143123b` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` |

The run recorded 28 results over 28 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
