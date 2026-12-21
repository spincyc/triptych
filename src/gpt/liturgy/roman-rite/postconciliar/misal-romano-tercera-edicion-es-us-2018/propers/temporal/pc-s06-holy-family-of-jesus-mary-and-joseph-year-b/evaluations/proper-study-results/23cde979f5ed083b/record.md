# Actual engine results

Workflow `proper-study`, version 22, digest `bee5410c0b9839497ff043870bd587b2a5e50373b1ad427d4f5fc6ce9e518e47`.
Run `23cde979f5ed083b`; seed commit `c4e81621bdf576e35ed365f398c829b81a8ac9e0`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-sunday-propers-2027-01-17/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `1f368c7e3041d63b3564e7481c295152a19e8e31add49ee4a0bbb2bf3ab5671c` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `fed19631fa51d12a7087abafedb282a070c8d6b2acb9722bd0dbb5331564f286` | `4420b98b75f620f61e4d6588e11cabb0e100d38ab94c51c7b414932676ff6a6c` |
| research | 0 | PASS | `cfaf275a3e83f749a9e05151d2692a7c321e4899f16ab82c1c35fb9ea50e07ce` | `e0f7a1b6278ca47bcb8f8d2937c21fe10cfb57b1fced393b6569ed89ad599a9c` |
| source-registration | 0 | PASS | `96d95ceba244f84b972304ba8f6d523174a8d7d8c5aa37d8368f7fd60a5316ad` | `1e34828a94f400e9ba6866f86f759cefa0c39ffffd33dcdab6caeff213f48781` |
| research-preflight | 0 | PASS | `1e825164783ee1d97c84d8d43c4e9c91bb3faac1c63f74f44ce0102dd5d76045` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `2682e33d7009b750baab0ecdb557591fdfd868ded65925e484bb278b9f77f117` | `722c581680abd159001bee86f8ec442547d787bb3a5dc5cc40ccd48b4c7d70ca` |
| research | 1 | PASS | `0a561e089b9c37e8c55d86d3ed9ffcef3c2dcb5cd81ba73398e37dbb60127929` | `fc9caff391e869c64f7217c185b4dc0271d812fd548c1fbb689d30eff50975b5` |
| source-registration | 1 | PASS | `60ac42741fcf4508ea01b5f27efa039511d6523c05eca2629a712abbc0bba390` | `9cc9f63413fe5254e13b3f8ca4726cf44299cb6c2e40fdacefe8c2baae2dd276` |
| research-preflight | 1 | PASS | `c962066dd70412aa9371301baf34d343ab82cc30ef205fe6caaaee4ba10dd64e` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | PASS | `a6db119a4036bc82be59715300123757c4e967f3e7ab23b1f58c654d3ae36105` | `84d58dbdd7db19d6ffdad08ca06a18bddfc88852c013344cd31805abddeee32f` |
| author-study | 0 | PASS | `468deae4de5d01c50b9c526c7acb3af1dd899a013db522e06773a6cc37f61bcf` | `1bdcd8aad2a0573bb8ab9d32a41830ae2eabdd816af7e497e04119df32be5053` |
| study-preflight | 0 | PASS | `6795094438fd7347f952a96309fbc0382913dca9b116991dcf7be9b9d41eb9ba` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | CHANGES_REQUIRED | `a588c633113c3de632480ea4af912d056b9e2d3fb80b489f209c777698ad9481` | `2cbb8e0d6e8685f9737cc357edc2988630baf2c485f6451ed644e6cc207f1a67` |
| author-study | 1 | PASS | `fcd6f861c5ec26bb81aa87c438c270c3799ae82795719ea5e857d8b87adba6ab` | `3b30baaeb58d22041db7c39872199890ba6deb6f477a75a15bc8aba160068e7d` |
| study-preflight | 1 | PASS | `a3273d13ad22a1a5df42445bec600f27b74d9bbb86ad73fb0891800007206e78` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 1 | PASS | `061dec0554d17f51da336bee2ecde1a2a372c5457e0ffa61c02fcea6076bd5ee` | `c8cf124a1dbaf9ecaa4501208e6fcf371d760587550b681ea2eccd6e8889f64d` |
| derive-synthesis | 0 | PASS | `4bec52542a7e962323446eb2c8c4f41a45c1819ee1b7859c45eb903362f7224d` | `793fed36d3bb034351d11f1fb53cdd5be64bfcd0b9f020c212e9462ec0aff6a0` |
| synthesis-preflight | 0 | PASS | `ad0703c326e1d604f17ac80c1adc142176c17cfbe8f8bc9d04c5fb0128ccbaf3` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | CHANGES_REQUIRED | `fcb8b5e3b2f226c656dca08475b1545d5eb8e2272785c96b64e04143b3cdf9ea` | `09dc28d6073cfae30d6b9f4b89907c0c5f4f33ba4ab3d43a4bca4ed05086ec1e` |
| author-study | 2 | PASS | `7bd892b71735a240d15eac6f9196290bef3df770d13f5b3566caa7a3c8fbeddf` | `513bb327f27c6cd54f12d20915b14213dece9db6312abff4f4c241b6521754ba` |
| study-preflight | 2 | PASS | `421aa2d4d42f76be7b5ed643cdee3711d135911cbbcd59ca765e241722093e5f` | `fa1f37edf322caf9a8086d37c76932f39c21fd61b9e8cb561d319d286391c9bd` |
| study-review | 2 | PASS | `97a0fafed831d3a53b39ee573351e00d5a429603be286e74658181f5eeb9e399` | `561e0c2acebbfdba4539af54882e2433bcbeddc91fa68623ca730f2559ee7727` |
| derive-synthesis | 1 | PASS | `4b4bcc2f1fe37e1fa15cc04053611b87169d4887a863ad7588065f9095cf96e7` | `8d17c251750c655c58df024bb889e3d24e02af3c7f87d5ac2e07cb6b705664e6` |
| synthesis-preflight | 1 | PASS | `cbd10146620e3f2859afdf65f158c1dba18ba6244b2c6b1e895bea7a873e4b95` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | PASS | `13d6436909f40d3e2ae0b217753fc529b843991e578a31b1ea68f032f9a808c6` | `7ec05803d762195ebc5bb65829cb57b668cd78f59363d3f3f4c32a1b1a153455` |
| derive-homily | 0 | PASS | `974e9274670139c61c2c3a2a1e452ad6d1ecec5e8c50205e0078def5108abc05` | `1f0f8e4af432400c168de2e119cfce32ddd1f338fb3af27a15a524266220abd1` |
| homily-preflight | 0 | PASS | `2494e24de69e07e84ec5ce5f2af01a618e1e81016c972c874850788de406ce86` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `5fcbde735ca54dfea1020c5a2ac65b22048a13764ba8517f82ec1a82aca4867e` | `5c231270f0f7768c8235ec18bc8859bf83a86187a10091dc755d1a3d8d997f0b` |
| build-artifacts | 0 | PASS | `1818fc1f98a227fdc578040a3bf4918b597daef7f51ebf47ccaa85bfe665cb81` | `ba062d58dd080fb8235a540b7f6ddd07d81cb852553ae60e6fa2d5a217ceb214` |
| artifact-gates | 0 | PASS | `5daf945f5838bd80ec83d1d6d4b8fca9631b81e3e7ad01d4b7d6c8a9827559d7` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `b793bd252c6dfb9c4346a828cdc7fdfb29ecab98f8009fcfb0694a69e5b9a94e` | `421a5695121ebfd6ba7e858d42e0cefa0fc1aa02646cc91eda4a14654e765fad` |
| web-review | 0 | PASS | `0aed2b0ffd651eddf44cea8ff0d71348bafd51acc113ff69dc2d7937bd620fc0` | `3b75b86f4fbd19fdd312372c23743f0831fbf207ea5726b4edc3cb326780886f` |
| install-publication | 0 | PASS | `a36841f8b83eaa5aa36e91f06ea5b3ade849ea6cfba50b83428f5735af2df4e5` | `f9a0eae3ede8dd3105f24041703ea9187bb13f90443d4fe6f0664e7675a1723a` |
| publication-gates | 0 | PASS | `03df29734e323999312106e55ec860713bc84ae2371bfd0fe865e66d859c2243` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` |

The run recorded 34 results over 34 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
