# Actual engine results

Workflow `proper-study`, version 20, digest `81d5ea24d5b46f918fcf703ca2c7f13dd9b7154fa34b674219fac23785449f64`.
Run `fd80daa91a9048d8`; seed commit `cc06de1d42c21f6cf9c78949b33d20e037855bd8`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/claude-1962-f03-production-2026-11-30/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `abfedd2a9c57c5dfdf8e973268e9da638b44ce16b367c42281901c903d7d4000` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `cfb6782f3afe196b9e7621ee5e1ae75b6a5d277c0b075b3df3299a8d809c7e44` | `8ab4cd1f8bbb3da32ef58d5a0fa40238fb8a974f8894eae5a81f94b6c30eb980` |
| research | 0 | PASS | `64688fa7e6962443975aa5ad849459fa57e6b56108868946ceb781e45cf0245d` | `6d3c23ed5f0e32bd04bf4675437b8248fcd57bf48bbcfc8ded20784b10cf9d78` |
| source-registration | 0 | PASS | `9e256e8414012e29ae7592aa6739eb7d701b925cbfdedd243b1c723e6aff8abf` | `6f979fb18e758f184fcf66189971e5a04d9d6a8a27ac28dc65f918cc22951356` |
| research-preflight | 0 | FAIL | `5c545b4cb8879ca48648c46bcf535e9beb1800b3558f50a69c990bf200c2b255` | `32e7e1b2cc3d2866b59113f878a9880409c11a87fff2466c1547a14e9005d047` |
| source-registration | 1 | PASS | `e83292e56d014fe6f7efefccba8b3f1edda941dbc25e9d293e6ad84a5624daf1` | `326c99f84d4686f82d1232c52f6b240a1cb45e0a408c1aff69d96b69943f1be1` |
| research-preflight | 1 | PASS | `1bc868a24739aaf5ac50a981058b2fa4638885a0d922cfa8d8b1a296c4ec6099` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 0 | CHANGES_REQUIRED | `9c05f9d28fe67bf10539382cede300a87a39b8491c7787b8a84a5054780c156e` | `6ab1db5876d02bb22f2b8e42256232a7f54a0e2d9b547bd39e355d49cb300284` |
| research | 1 | PASS | `f067382c1b231b429b73497a58147eaab415b5226fb46c6c75065938857ec4df` | `abfd3ef2518273d5501753d7a654bdb49c4a6a0d7440f309caa71397f5040a67` |
| source-registration | 2 | PASS | `9e088f2535bfecb3edc71922206a6d189b4f826b9920038211b8e0cc421ae698` | `a972bd0c820b7c4c4c5473d75c12795baeeb9371cd50a954d4b63f9b86a3c099` |
| research-preflight | 2 | PASS | `cbb8bec9678e96aba0f09f0cd3eadce959b76baf6f7346b838bf09284af9e89d` | `4826841d9cf1db8e180ed8cb4eba89546e06958edef59f53b3bd0b25143da4b9` |
| research-review | 1 | CHANGES_REQUIRED | `4e5f276d469a9b084ada3db54429fd8065e626467125eb7fc8cc795f9cd8b10c` | `d5203cc65f291837fc1c6db973c0a4392d384826d2bade0ad24373a32e461408` |
| research | 2 | PASS | `4e90e71c8e0d653729fd1d3e097b25e9fbbde06aad7c3b3714692d8e6a2d6ebb` | `94f1b06e5ddb23e24221ad539234c29fe1972e8e3f288e5ab33af991446079a7` |
| source-registration | 3 | PASS | `ed0d6652c8eaa2de0b209e130373382cdb1109cb75408484fa248c1f044f1dc9` | `0dd662381a508fb825c4a3238c989c2b16ecb72722afc9ccf2de7ca4454c2b1c` |
| research-preflight | 3 | PASS | `788101496bc8c581067cb8fb8b5d75d9ae676ebf1aecb841af3629fee2fa1602` | `393e6dd007262b9fe6ed5110a41f98e20f390d80902c760e27d7615b35658411` |
| research-review | 2 | CHANGES_REQUIRED | `ce025e155bef80f90e94c479cc316996fe894db87fbaf7c4c86e942946e1b9e1` | `70bcee6fa1a72ee3dbdea4e11364982a37e676f8de60fa3bdc73ef35edfdd51b` |
| research | 3 | PASS | `94634937ad0e86480797760c1bd7af8a108d574ad3013c1ae02dfebe0d753aa7` | `370d87673a5abde2e5c763af807807e59217a9afaebcdab6369ebe7083af8bd9` |
| source-registration | 4 | PASS | `4db8ee5e859084c49a71eccdd536b7d6e0769e5a2c302e8c9eb2d2afb5c00486` | `40bd099ff1aed1a2ae45620b6d15d22902388b02eda938586f6a0b63194ebbab` |
| research-preflight | 4 | PASS | `dae55d22b823653a4cbe8389ff61fbb4e53637842343f78f687b5500271a470c` | `e382c2437a356bac8bb1e7bbe2abb89025f1f1778ef020b24b0d340e52d90be4` |
| research-review | 3 | PASS | `8b10280d2be22ed6ae5ff4588f23efeea598f1124c1b7c7a2416a467134f3966` | `27b39092028b1d593a4681d5533dcdcc7a760cc0d91fc4b969b4fa165bc7330d` |
| author-study | 0 | PASS | `282a66657dc97e20f60d37b60a1b4f7e8e1ed38d47af660c7c719592d210198e` | `541238839896cfd5700da13b78867c201bd2e35cb449c170856503244081e25d` |
| study-preflight | 0 | PASS | `072e32671e7029eed4f996a98a9f45af07c817eb8b02e5b210a6da001b5b36c1` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | CHANGES_REQUIRED | `59d4ce025657debe121057ed6734b4e68cb3780751562f695e7b237bb2c61096` | `31025f909a12224a9bae90e2bc02b3e04ffa52d05b3affb264398e926d92c65f` |
| author-study | 1 | PASS | `b7d235f0150e7b1ec75d7a29495b0c6eb3686bf982e41258dbc3498589e78ef3` | `8dc5b3e60943fb4459c4c289d91e92d4d1685d30dbb165869d2d862c4d42f6ee` |
| study-preflight | 1 | PASS | `1440a4d9a58b2f208d7d8efb8c64a33cb85137592e3b10915050ceafd7cade67` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 1 | CHANGES_REQUIRED | `bcb7cd84ea3e4960c297269441f3ed16ff8e2f095cbab1b263f920f65d5d528e` | `33c9594bd119a9dae13db0542622189cf1209447bb892cb0d1357a2425ac83af` |
| author-study | 2 | PASS | `5d010c5e6036794ba4e9bcd9ca1f932a225a0c973afa753be12f979d109449d8` | `d94f3697b15e2ad12fa67f41d3e54f0d0d82902962cd5872436a15f75da5d5cb` |
| study-preflight | 2 | PASS | `0e35d12bce6d75ab37aec8df97d13199854a7ff8893390c53633729c13a1374a` | `fa1f37edf322caf9a8086d37c76932f39c21fd61b9e8cb561d319d286391c9bd` |
| study-review | 2 | PASS | `cb7f58c158a8a6492a35e606f900aa1b751e5d825c59fd2c88e8b3b103409c9b` | `d9d6e5f52306553df6b133ec538811be6183e78dac6ba7ad43d43adfdba0d70b` |
| derive-synthesis | 0 | PASS | `7d90dd3d4c3bf629dc1f2d1cb3a86f41888d0c3c08072ec676689d929cc0b68f` | `2a69abbdc45d40928eb3ae8986e2d754973c23b9a1cbdb23bc687f2a9f3055ed` |
| synthesis-preflight | 0 | PASS | `b1ffd843e30aae84d0cd6f4bb6ecafa9d6b4bb7451fd522eaf27385e707af4e8` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | CHANGES_REQUIRED | `0c9d88ddcba1005ea67127efa6ee0330f25803090c9dfd3b13b74b2fb0eebd5e` | `ec7988b7899e4328299994b20b04463ee7b12ec34afb7251f63a061871e43330` |
| derive-synthesis | 1 | PASS | `d9aa39556f6235546997c3f7aea47a8c95d6f27e9d45a6d19c1f44ec6d5a7e22` | `c35d9a0b7127c93b3e24f40661f29162a141fe6e4810caa8f1172f6ebe6b5956` |
| synthesis-preflight | 1 | PASS | `af91768e5688ca93088ce04b1bf634aa8281b0849b45ac7741420e7acb393ad0` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | PASS | `50a4292c2bd965c63feade8324d2020dcef292af591a7d2df1791c4fc2af4308` | `4c4949dd53f340d8780b62634b1bb6d326d1b058ec5d4cddbc862df4aaea3700` |
| derive-homily | 0 | PASS | `9a5df4056b9571327f48041e13f3be5198b19fe1ecae2b2fa5fa0afceea24c1c` | `6718fae28652081d3ea5e19492dbd6dbb0fbbdb0ae22437194ff80dd13d99c95` |
| homily-preflight | 0 | PASS | `fff9fd0ad9f02d08781ca7a1f6b1f3e126596e951e9cbae4b06944876536252c` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | CHANGES_REQUIRED | `abed44ab153450324de75de39142de184129d47c06c9dee300a7745e035949e0` | `5495d5e79eca22097fc4e14a7f8591ca80049caf5e24289db9d7b60ad9150c55` |
| derive-homily | 1 | PASS | `45afc7f61fc533b27f3421e316d7fa3014852991292827a58fa346fa76a6e2ee` | `282737fa638b91fc1d17e2cae9336b4390c12033bfae38e3fcceb3815bf6adbd` |
| homily-preflight | 1 | PASS | `b6cf0de05db930dab4480cfa55dabc9b59db1a9280b63cec2c00bb5dcf942e18` | `dd64e18d636bf105c5b251444195d128462ca7f80ffb809f123598fc42bea5de` |
| homily-review | 1 | PASS | `508f1fe9313f937449ca3f385e51eeed91f8e31692e4ac74da7949ce0b5c1670` | `eb58152540724abbadaaff435261a81bb17f4b09603450b29048fd8e4becc2d3` |
| build-artifacts | 0 | PASS | `523e977be5e88b80b3f6abe276a79ed1596040f9bc1c33aae081d3e3d9acd9c0` | `80a34d3c1adfef62c9e69661e9ba463c52413e6c0c18fe0b6a2a4502755b48fe` |
| artifact-gates | 0 | PASS | `9590341a52fdd06a7e5fbce392c45e0872281ac7c213095d2f52d3eab0a46c70` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `234f8526af9bb68986a0aa5ef9a4a3396ddbf88334999c6b289d6736d9b98e2d` | `cf1037dc7c7adcbb36c4bbdef29ee83e8dfaad58f318b55fe3f9c956a27ed179` |
| web-review | 0 | PASS | `c4760d7a73e6b09268fe83d4fc87aa4d7ddb1d67e4ed7fbd988b6d70d6d0a4d4` | `5b3e606be4cc1050ef2e7514500d3f3d2a13774e70a168b9153ae27fcca3103a` |
| install-publication | 0 | PASS | `a580f13a7fdfb90d8e16e1a8f55dfc2f869ac51d0a37760216bd41c2afc1d19f` | `68b71bb16011e016305dd8588358572621e451016aec733ee4fbb62c91c005a0` |
| publication-gates | 0 | PASS | `67055ca8e016c4a9e610fbe09da977f5657ecb8d9dcf2a99348e49a56c777849` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` |

The run recorded 47 results over 47 packets, all of which are preserved verbatim under `packets/`.

`interventions/` holds the 26 manual interventions this run recorded. They are unencoded workflow debt, not acceptances.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
