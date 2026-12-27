# kanankotwani28 profile -- documentation

Kanan Kotwani's GitHub profile page and the scripts that draw its artwork.

This directory is a wiki maintained by an LLM: linked markdown pages, nothing outside the
repository. The rules are in [`CLAUDE.md`](CLAUDE.md).

## Start here

1. [[profile-readme]]

---

## concepts

(no pages yet)

## architecture

(no pages yet)

## subsystems

(no pages yet)

## decisions

(no pages yet)

## reference

(no pages yet)

## operations

- [[profile-readme]] -- how the README and its images are built

## history

(no pages yet)

---

## Using this wiki

```
/docs-sync     right after a deploy or release -- reads only what changed since verified_at
/docs-lint     integrity check (orphans, broken links, broken sources, stale, unverified)
/docs-query    ask the docs. If it is not there, the answer says so
/docs-status   commits not yet reflected, stale pages, recent work
```

Every page carries `verified_at`, the commit it was checked against. Change code, run
`/docs-sync`.
