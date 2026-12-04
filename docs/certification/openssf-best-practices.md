# OpenSSF Best Practices - scoop-bucket

Hồ sơ tự chứng nhận mức _passing_ trên [bestpractices.dev](https://www.bestpractices.dev/) theo bộ quy ước `docs/CERTIFICATION.md` (ADR-0012).
Nguồn sự thật: [`openssf-best-practices.json`](openssf-best-practices.json) (công cụ `bp.cjs` điền từ tệp này); tệp này là bản cho người đọc.
Mỗi `Met` có bằng chứng kiểm được trên `main`; chỗ chưa đạt ghi `Unmet`/`N/A` trung thực.

_English: self-certification answers for the OpenSSF Best Practices passing level; every `Met` links to evidence on `main`._

- Hồ sơ: [17475](https://www.bestpractices.dev/projects/17475) (tạo 04/12/2026; chủ hồ sơ user 61041 của bestpractices.dev, như mọi hồ sơ trong sổ `CERTIFICATION.md` mục 6)
- Đối chiếu: 04/12/2026, bộ quy ước 13.28.0
- **Kết quả**: 04/12/2026 chạy thử `fill` (chưa nộp): điền đủ 67 tiêu chí, trang báo 97%; CHỜ chủ dự án ủy quyền nộp

| Tiêu chí | Trạng thái | Bằng chứng / justification |
| --- | --- | --- |
| `description_good` | Met | README.md has an English summary: the official Scoop bucket for TsuMIND Windows apps and tools, every manifest pins the SHA-256 of the official release file: https://github.com/tsumind-org/scoop-bucket/blob/main/README.md |
| `interact` | Met | README.md explains how to add the bucket and install packages; CONTRIBUTING.md and the issue forms explain how to report bugs, propose changes and contribute: https://github.com/tsumind-org/scoop-bucket/blob/main/CONTRIBUTING.md |
| `contribution` | Met | CONTRIBUTING.md describes the pull request process (branch from main, manifest rules, regenerate catalog.json, run tests, review): https://github.com/tsumind-org/scoop-bucket/blob/main/CONTRIBUTING.md |
| `contribution_requirements` | Met | CONTRIBUTING.md (section English) lists the acceptance requirements: all CI checks green including a real install test of every package on Windows, tests for behaviour changes, regression tests for bug fixes, one maintainer approval: https://github.com/tsumind-org/scoop-bucket/blob/main/CONTRIBUTING.md#english |
| `floss_license` | Met | Apache License 2.0: https://github.com/tsumind-org/scoop-bucket/blob/main/LICENSE |
| `floss_license_osi` | Met | Apache-2.0 is OSI approved; GitHub detects the license as Apache-2.0. |
| `license_location` | Met | The license is in the standard location LICENSE at the repository root: https://github.com/tsumind-org/scoop-bucket/blob/main/LICENSE |
| `documentation_basics` | Met | README.md documents installation (scoop bucket add, scoop install), update and removal, the package list and the machine-readable catalog: https://github.com/tsumind-org/scoop-bucket/blob/main/README.md |
| `documentation_interface` | Met | The external interface is the Scoop manifests in bucket/ (standard Scoop manifest format) and catalog.json (schema 1, fields documented in README.md section 'Danh mục máy đọc' and in tools/catalog.py): https://github.com/tsumind-org/scoop-bucket/blob/main/tools/catalog.py |
| `sites_https` | Met | The project home is the GitHub repository (https://github.com/tsumind-org/scoop-bucket), served only over HTTPS; the ecosystem site https://tsumind.com is HTTPS only. |
| `discussion` | Met | GitHub Issues and pull requests are public, searchable, URL-addressable and open to anyone with a GitHub account: https://github.com/tsumind-org/scoop-bucket/issues |
| `english` | Met | README.md, CONTRIBUTING.md and SECURITY.md have English sections and the issue forms accept reports in English or Vietnamese: https://github.com/tsumind-org/scoop-bucket/blob/main/SECURITY.md#english-summary |
| `maintained` | Met | Actively maintained: about 50 merged pull requests, and the excavator workflow checks for new product releases every 6 hours: https://github.com/tsumind-org/scoop-bucket/pulls?q=is%3Apr+is%3Amerged |
| `repo_public` | Met | Public git repository on GitHub: https://github.com/tsumind-org/scoop-bucket |
| `repo_track` | Met | git records who changed what and when; every change goes through a pull request: https://github.com/tsumind-org/scoop-bucket/commits/main |
| `repo_interim` | Met | Every change is pushed to branches and merged into main through pull requests in the public repository: https://github.com/tsumind-org/scoop-bucket/pulls?q=is%3Apr |
| `repo_distributed` | Met | git (a distributed version control system) on GitHub. |
| `version_unique` | Met | The bucket is a rolling distribution: Scoop clones the repository and 'scoop update' pulls main, so every published state is identified by a unique git commit hash; each manifest also carries the unique version of the packaged product: https://github.com/tsumind-org/scoop-bucket/commits/main |
| `version_semver` | Unmet | The bucket itself has no versioned releases (rolling, identified by commit hash); each manifest keeps the version scheme of the packaged product. |
| `version_tags` | Unmet | No versioned releases of the bucket itself; consumers always use the tip of main. |
| `release_notes` | N/A | There are no versioned releases: users always get the tip of main through 'scoop update'. Each change is a pull request with a description and a conventional commit message naming the package and version, visible in the commit log: https://github.com/tsumind-org/scoop-bucket/commits/main |
| `release_notes_vulns` | N/A | No vulnerability with a CVE or similar public identifier has been fixed in this project. Such fixes would be published as a GitHub Security Advisory (SECURITY.md). |
| `report_process` | Met | Bug reports go to GitHub Issues using the bug report form: https://github.com/tsumind-org/scoop-bucket/issues/new/choose |
| `report_tracker` | Met | GitHub Issues with bug report and proposal forms: https://github.com/tsumind-org/scoop-bucket/issues |
| `report_responses` | Met | No external bug report has been filed so far; the maintainer reads every issue and acknowledges reports within days (CONTRIBUTING.md). |
| `enhancement_responses` | Met | No external enhancement request has been filed so far; the proposal form routes them to the maintainer, who answers each one (CONTRIBUTING.md). |
| `report_archive` | Met | GitHub Issues are public and searchable: https://github.com/tsumind-org/scoop-bucket/issues?q=is%3Aissue |
| `vulnerability_report_process` | Met | SECURITY.md describes how to report vulnerabilities and what is in scope (English summary included): https://github.com/tsumind-org/scoop-bucket/blob/main/SECURITY.md |
| `vulnerability_report_private` | Met | GitHub private vulnerability reporting is enabled: https://github.com/tsumind-org/scoop-bucket/security/advisories/new |
| `vulnerability_report_response` | Met | No vulnerability report was received in the last 6 months. SECURITY.md commits to an acknowledgement within 72 hours and an initial assessment within 7 days. |
| `build` | Met | The only generated artefact is catalog.json, built with python3 tools/catalog.py; CI fails if it is out of date (python3 tools/catalog.py --check): https://github.com/tsumind-org/scoop-bucket/blob/main/.github/workflows/ci.yml |
| `build_common_tools` | Met | Standard tools only: Python 3 (standard library, no third-party dependencies) and Scoop. |
| `build_floss_tools` | Met | Python 3 and Scoop are FLOSS. |
| `test` | Met | Automated tests: Python unittest suite for tools/catalog.py and the excavator input filter, node --test suite for the license protection gate, and a CI job that really installs every package on Windows with Scoop and runs checkver: https://github.com/tsumind-org/scoop-bucket/blob/main/tools/test_catalog.py |
| `test_invocation` | Met | Standard invocations: python3 -m unittest discover -s tools -p 'test_*.py' and node --test scripts/bao-ve-ban-quyen.test.mjs; the full list is in the CI workflow: https://github.com/tsumind-org/scoop-bucket/blob/main/.github/workflows/ci.yml |
| `test_most` | Met | Every manifest is test-installed on Windows on each pull request, catalog generation and the release-data filter have unit tests (including injection cases), and the license protection gate has its own node --test suite. |
| `test_continuous_integration` | Met | GitHub Actions runs the tests and the real install test on every pull request and push to main: https://github.com/tsumind-org/scoop-bucket/actions/workflows/ci.yml |
| `test_policy` | Met | CONTRIBUTING.md: behaviour changes in tools/ or in the excavator input filtering MUST come with a test in the same pull request, and bug fixes with a regression test: https://github.com/tsumind-org/scoop-bucket/blob/main/CONTRIBUTING.md |
| `tests_are_added` | Met | Recent changes added tests with the code, e.g. #48 (filter release data before updating manifests, with code-injection test cases): https://github.com/tsumind-org/scoop-bucket/pull/48 |
| `tests_documented_added` | Met | The test requirement is written in CONTRIBUTING.md: https://github.com/tsumind-org/scoop-bucket/blob/main/CONTRIBUTING.md |
| `warnings` | Met | CodeQL (python, javascript-typescript, actions) analyses every pull request and push; python3 tools/catalog.py --check and Scoop's own manifest validation (checkver, hash check during install) fail CI on any problem: https://github.com/tsumind-org/scoop-bucket/blob/main/.github/workflows/ci.yml |
| `warnings_fixed` | Met | 0 open CodeQL findings; any finding is fixed before merge. |
| `warnings_strict` | Unmet | No additional linter is run at maximum strictness beyond CodeQL's default query suite; the Python code is a single small tool with no third-party dependencies. |
| `know_secure_design` | Met | The threat model documents assets, trust boundaries and mitigations (pinned SHA-256, filtering of release data, least-privilege workflow tokens, actions pinned by SHA): https://github.com/tsumind-org/scoop-bucket/blob/main/docs/THREAT_MODEL.md and https://github.com/tsumind-org/tsumind-standards/blob/main/docs/SECURITY_BASELINE.md |
| `know_common_errors` | Met | The threat model covers the common errors relevant to a package repository and their mitigations: tampered or substituted downloads (SHA-256 from the product's SHA256SUMS), code injection through release data (filter + tests, #48), supply chain of CI (actions pinned by SHA), leaked credentials (secret scanning, push protection): https://github.com/tsumind-org/scoop-bucket/blob/main/docs/THREAT_MODEL.md |
| `crypto_published` | Met | The only cryptographic operation is SHA-256 (FIPS 180-4) to verify downloaded files. |
| `crypto_call` | Met | No cryptography is implemented: hashes are verified by Scoop and computed with Python's hashlib. |
| `crypto_floss` | Met | Scoop and Python hashlib are FLOSS. |
| `crypto_keylength` | N/A | The project does not create or use cryptographic keys; it only verifies SHA-256 digests. |
| `crypto_working` | Met | No broken algorithm is used; SHA-256 only. |
| `crypto_weaknesses` | Met | No algorithm with known serious weaknesses (SHA-1, MD5) is used; SHA-256 only. |
| `crypto_pfs` | N/A | The project does not implement network protocols; downloads go over HTTPS provided by GitHub. |
| `crypto_password_storage` | N/A | The project does not store passwords. |
| `crypto_random` | N/A | The project does not generate keys, nonces or other security-sensitive random values. |
| `delivery_mitm` | Met | Manifests and packages are delivered only over HTTPS (github.com release downloads) and Scoop refuses to install a file whose SHA-256 does not match the pinned hash: https://github.com/tsumind-org/scoop-bucket/blob/main/README.md |
| `delivery_unsigned` | Met | Hashes are never retrieved over plain HTTP: they are pinned inside the manifests in this repository, taken from the product's SHA256SUMS over HTTPS. |
| `vulnerabilities_fixed_60_days` | Met | No unpatched vulnerability of medium or higher severity: 0 open Dependabot alerts, 0 open CodeQL alerts and 0 open secret scanning alerts (checked 04/12/2026). |
| `vulnerabilities_critical_fixed` | Met | No critical vulnerability has been reported; SECURITY.md commits to a fix or removal of the affected manifest within 14 days for critical/high issues. |
| `no_leaked_credentials` | Met | No valid credentials in the repository: GitHub secret scanning with push protection is enabled and GitGuardian checks every pull request; the excavator pushes with a deploy key stored as a secret of the `bot` environment (usable from main only), and GITHUB_TOKEN is read-only. |
| `static_analysis` | Met | CodeQL (python, javascript-typescript, actions) on every push and pull request, plus OpenSSF Scorecard: https://github.com/tsumind-org/scoop-bucket/security/code-scanning |
| `static_analysis_common_vulnerabilities` | Met | CodeQL security queries look for injection, path traversal, insecure workflow patterns (actions) and similar vulnerabilities. |
| `static_analysis_fixed` | Met | 0 open CodeQL alerts; the remaining open code scanning alerts are OpenSSF Scorecard repository-setting checks, documented as accepted risks in docs/THREAT_MODEL.md: https://github.com/tsumind-org/scoop-bucket/blob/main/docs/THREAT_MODEL.md |
| `static_analysis_often` | Met | CodeQL runs on every push and pull request. |
| `dynamic_analysis` | Unmet | No fuzzer is run: the repository contains JSON manifests and a small Python tool that reads the repository's own JSON (docs/THREAT_MODEL.md, accepted residual risks); every package is instead test-installed on Windows in CI. |
| `dynamic_analysis_unsafe` | N/A | No memory-unsafe language (C/C++) is used; the code is Python and JavaScript. |
| `dynamic_analysis_enable_assertions` | Met | tools/catalog.py validates its input and exits non-zero on any inconsistency; the unit tests assert these checks with negative cases, and Scoop aborts an install on hash mismatch. |
| `dynamic_analysis_fixed` | Met | No exploitable medium or higher vulnerability has been found by testing; any finding would be fixed and turned into a regression test (CONTRIBUTING.md). |

Tổng: 56 Met, 7 N/A, 4 Unmet (`version_semver`, `version_tags`, `warnings_strict`, `dynamic_analysis` đều là SUGGESTED - trang không có N/A cho hai mục phiên bản; không chặn mức passing).
