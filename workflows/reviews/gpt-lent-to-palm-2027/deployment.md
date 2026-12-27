# Winter readers and the December 27 deployment

The [Pages run](https://github.com/spincyc/triptych/actions/runs/52078882904)
for `352ee86a4ab0cffdb66ccfb794349f30f83083ca` ended its first attempt
at 08:18 UTC. [Repository hygiene](https://github.com/spincyc/triptych/actions/runs/52078882868),
the deployment source checks and seven print partitions passed.

[Print partition 5](https://github.com/spincyc/triptych/actions/runs/52078882904/job/161030637939)
could not connect to GitHub on any of three checkout attempts.
Compilation never started on that worker. The
[site build](https://github.com/spincyc/triptych/actions/runs/52078882904/job/161030637572)
needed that partition's reference and stopped. GitHub skipped print
verification and deployment.

At 08:19 UTC the [production manifest](https://mystago.gy/PUBLICATION-MANIFEST.json)
still identified `4c427b8ee1bef091e78726a705f301ceaf7f4ee6` as the source
revision for native printing. The manifest's SHA-256 was
`d7471b10187d4851660c2eb396e0876668e724baec64a895a5cdc315ab05dfe6`.
