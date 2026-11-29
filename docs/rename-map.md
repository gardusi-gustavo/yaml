# Repository rename map

The target is 37 public repositories: applications, games, one repository per
language or format, and the profile. Names are full words, not abbreviations.

## Final inventory

| Section | Repositories |
| --- | --- |
| Applications (5) | `devops`, `lottery`, `news`, `stocks`, `wiki` |
| Games (3) | `crosswords`, `logic-grid`, `sudoku` |
| Contracts and formats (6) | `graphql`, `json`, `protobuf`, `sql`, `webassembly-interface-types`, `xml` |
| Languages and packages (22) | `cplusplus`, `csharp`, `docker`, `elixir`, `go`, `java`, `kotlin`, `lua`, `markdown`, `php`, `python`, `ruby`, `rust`, `scala`, `shell`, `swift`, `terraform`, `typescript`, `user-interface`, `webassembly-text`, `yaml`, `zig` |
| Meta (1) | `gardusi-gustavo` |
| Private (1) | `private` |

## Renames still pending in the GitHub UI

| Current | Final | Why |
| --- | --- | --- |
| `proto` | `protobuf` | full protocol buffers name |
| `wit` | `webassembly-interface-types` | full component-model interface name |
| `package-cpp` | `cplusplus` | no prefix, full language name |
| `package-cs` | `csharp` | no prefix, full language name |
| `package-md` | `markdown` | no prefix, full format name |
| `package-rb` | `ruby` | no prefix, full language name |
| `package-rs` | `rust` | no prefix, full language name |
| `package-sh` | `shell` | no prefix, full runtime name |
| `package-ts` | `typescript` | no prefix, full language name |
| `package-ui` | `user-interface` | no prefix, full discipline name |
| `package-wat` | `webassembly-text` | no prefix, full format name |
| `package-yml` | `yaml` | no prefix, full format name |

GitHub keeps redirects after a rename, so existing clone URLs and workflow
references continue to resolve. Update local remotes anyway.

## Repositories to delete after the migration

| Repository | Reason |
| --- | --- |
| `database-devops` | data moved to `devops/data/` and `devops/schemas/` |
| `database-lottery` | data moved to `lottery/data/` and `lottery/schemas/` |
| `database-news` | data moved to `news/data/` and `news/schemas/` |
| `database-stocks` | data moved to `stocks/data/` and `stocks/schemas/` |
| `database-wiki` | data moved to `wiki/data/` and `wiki/schemas/` |

`contract-openapi` is already deleted. Its specification lives in
`json/openapi/`.

## New repository

`xml` is scaffolded locally at `contract/xml`. Create it as an empty public
repository, then push:

```bash
git clone git@github.com:gardusi-gustavo/xml.git ~/github/contract/xml
# or, after creating the empty repository:
cd ~/github/contract/xml
git push -u origin main
```

Create URL:
<https://github.com/new?owner=gardusi-gustavo&name=xml&visibility=public>

## Order

1. Create `xml` and push the local scaffold.
2. Rename the 12 repositories in the table above.
3. Delete the 5 `database-*` repositories.
4. Update local directories, remotes, and `~/.config/gh/registry.json`.
5. Update workflow callers from `package-yml` to `yaml`, and from `proto`/`wit`
   to their full names.
6. Update the profile, `json/governance/*`, and the bundle order.
7. Audit: 37 public repositories, three event workflows per consumer, zero
   schedules, no tokens.
