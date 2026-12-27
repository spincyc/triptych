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

## Retry and production inspection

The maintainer approved one retry of the failed jobs on the same run.
At the time of the request GitHub still reported the two failed job
IDs above and the head of `main` was still `352ee86a4a`. The
[second checkout and print compilation](https://github.com/spincyc/triptych/actions/runs/52078882904/job/161164269350)
and [site build](https://github.com/spincyc/triptych/actions/runs/52078882904/job/161164268869)
passed. The [print comparison](https://github.com/spincyc/triptych/actions/runs/52078882904/job/161172894514)
and [deployment](https://github.com/spincyc/triptych/actions/runs/52078882904/job/161173002782)
passed. The build measured 840.95 MB on disk, 570.33 MB in the
budget archive and 13,716 files.

At 14:33 UTC the [production manifest](https://mystago.gy/PUBLICATION-MANIFEST.json)
identified `352ee86a4ab0cffdb66ccfb794349f30f83083ca`. The SHA-256 of
the [checksum list](https://mystago.gy/SHA256SUMS) was
`25570455dcb35f52b4a66d8f4d41af34bd5574fd16dc38c3e2b50eb2c1ceef89`.
The manifest, all four liturgy catalogs and all 63 reader responses
matched their entries in that list. The readers comprised twelve
handbooks and seventeen sets of three. Every reader returned HTTP 200,
appeared in the manifest and its own catalog, and supplied a title,
one main region, reader content, the correct document language and
its own language link. This check concerns the winter publications.
The Lent II through Palm Sunday readers remain local.
