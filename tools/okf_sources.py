"""Source-side helpers: repo sync, version discovery, sidebar parsing.

The upstream documentation for developers.scalar-labs.com is authored as
Docusaurus sites in three public repositories.  This module knows how to fetch
them and how to read the metadata that the Docusaurus configuration carries
(version list, patch version, maintenance banner, sidebar hierarchy).

Some products — ScalarDB Saga, the PostgreSQL frontend, Native JDBC, Analytics
Labs — have no documentation site yet: their documentation lives inside the
source repository, and their versions are release branches (or, for a product
without release branches, release tags) rather than `versioned_docs/`
directories.  Products carry a ``kind`` so the
build can pick the right reader; the repository side of that is at the bottom
of this module and in okf_repo.py.
"""

from __future__ import annotations

import json
import re
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

# --------------------------------------------------------------------------
# Product registry
# --------------------------------------------------------------------------

@dataclass(frozen=True)
class Product:
    """One documented product."""

    key: str            # bundle directory name
    title: str
    repo: str           # github repo under scalar-labs
    site: str           # public docs site the pages are served from
    summary: str
    kind: str = "docusaurus"   # "docusaurus" | "repo"
    # Repository-sourced products only.  "branch": one release branch per minor
    # line ("3.20") is a version.  "tag": the product has no release branches
    # and every release tag ("v2026.11.24") is a version.
    versioning: str = "branch"
    # A Labs product: released, but explicitly experimental.  Its concepts are
    # `status: draft` so that nothing filtering on `stable` picks them up.
    experimental: bool = False
    extra_tags: tuple[str, ...] = ()

    @property
    def clone_url(self) -> str:
        return f"https://github.com/scalar-labs/{self.repo}.git"

    @property
    def repo_url(self) -> str:
        return f"https://github.com/scalar-labs/{self.repo}"


PRODUCTS: list[Product] = [
    Product(
        key="scalardb",
        title="ScalarDB",
        repo="docs-scalardb",
        site="https://scalardb.scalar-labs.com",
        summary=(
            "Universal HTAP engine that provides ACID transactions and "
            "analytical queries across heterogeneous databases. Covers the core "
            "library, ScalarDB Cluster, SQL/GraphQL interfaces, Analytics, "
            "Data Loader and the surrounding Kubernetes tooling."
        ),
    ),
    Product(
        key="scalardl",
        title="ScalarDL",
        repo="docs-scalardl",
        site="https://scalardl.scalar-labs.com",
        summary=(
            "Byzantine-fault-detection middleware that makes database state "
            "tamper-evident. Covers contracts and functions, Ledger and Auditor "
            "deployment, certificate/HMAC authentication and operations."
        ),
    ),
    Product(
        key="scalardb-saga",
        title="ScalarDB Saga",
        repo="scalardb-saga",
        site="https://github.com/scalar-labs/scalardb-saga",
        kind="repo",
        summary=(
            "Saga orchestration engine for microservices. Coordinates eventually "
            "consistent distributed transactions across services with the Saga "
            "pattern (steps with compensations) and TCC, keeping saga state "
            "durable through ScalarDB so no message broker is needed. Runs as a "
            "server exposing REST and gRPC, or embedded as a library."
        ),
    ),
    Product(
        key="scalardb-postgres-frontend",
        title="ScalarDB PostgreSQL Frontend",
        repo="scalardb-postgres-frontend",
        site="https://github.com/scalar-labs/scalardb-postgres-frontend",
        kind="repo",
        summary=(
            "PostgreSQL-compatible SQL interface for ScalarDB. psql, the PostgreSQL "
            "JDBC driver and ORMs connect over the PostgreSQL wire protocol, and "
            "their SQL runs as ScalarDB transactions on the databases ScalarDB "
            "manages. Runs inside ScalarDB Cluster nodes (recommended) or as a "
            "standalone server."
        ),
    ),
    Product(
        key="scalardb-native-jdbc",
        title="ScalarDB Native JDBC",
        repo="scalardb-native-jdbc",
        site="https://github.com/scalar-labs/scalardb-native-jdbc",
        kind="repo",
        summary=(
            "JDBC driver that wraps a database's own JDBC driver so an application "
            "keeps using that database's native SQL and native transactions on "
            "tables ScalarDB also manages, while ScalarDB transactions on the same "
            "tables keep their guarantees. One database per connection; it makes "
            "no call into ScalarDB and is not a cross-database transaction manager. "
            "Ships with the snsql shell and scalardb-native-tools for table setup."
        ),
    ),
    Product(
        key="scalardb-analytics-labs",
        title="ScalarDB Analytics Labs",
        repo="scalardb-analytics-labs",
        site="https://github.com/scalar-labs/scalardb-analytics-labs",
        kind="repo",
        versioning="tag",
        experimental=True,
        extra_tags=("labs",),
        summary=(
            "Labs distribution of the new ScalarDB Analytics architecture as one "
            "command-line application. The scalardb-analytics CLI runs read-only SQL "
            "across registered sources with an embedded DuckDB query engine and "
            "returns versioned JSON, and maintains a Physical Catalog and a reviewed "
            "Semantic Catalog that an external AI query agent uses to answer business "
            "questions with cited SQL. Separate from the Spark-based ScalarDB "
            "Analytics documented under the ScalarDB product."
        ),
    ),
    Product(
        key="scalardb-community",
        title="ScalarDB Community",
        repo="docs-scalardb-community",
        site="https://scalardb-community.scalar-labs.com",
        summary=(
            "Documentation set for the community (OSS) edition of ScalarDB, "
            "kept for versions 3.4 through 3.13. Superseded by the unified "
            "ScalarDB documentation for newer releases."
        ),
    ),
]

PRODUCTS_BY_KEY = {p.key: p for p in PRODUCTS}


# --------------------------------------------------------------------------
# Repo sync
# --------------------------------------------------------------------------

def _run(args: list[str], cwd: Path | None = None) -> str:
    res = subprocess.run(
        args, cwd=cwd, capture_output=True, text=True, check=True,
    )
    return res.stdout.strip()


@dataclass
class RepoState:
    sha: str
    committed_at: str   # ISO-8601 UTC


def sync_repo(product: Product, cache_dir: Path, *, offline: bool = False) -> RepoState:
    """Clone or fast-forward the upstream docs repo into ``cache_dir``."""
    dest = cache_dir / product.repo
    if not dest.exists():
        if offline:
            raise SystemExit(
                f"{product.repo} is not cached at {dest} and --offline was given"
            )
        cache_dir.mkdir(parents=True, exist_ok=True)
        _run(["git", "clone", "--depth", "1", product.clone_url, str(dest)])
    elif not offline:
        _run(["git", "fetch", "--depth", "1", "origin"], cwd=dest)
        head = _run(["git", "symbolic-ref", "--short", "HEAD"], cwd=dest)
        _run(["git", "reset", "--hard", f"origin/{head}"], cwd=dest)

    sha = _run(["git", "rev-parse", "HEAD"], cwd=dest)
    committed_at = _run(
        ["git", "show", "-s", "--format=%cd", "--date=format-local:%Y-%m-%dT%H:%M:%SZ", "HEAD"],
        cwd=dest,
    )
    return RepoState(sha=sha, committed_at=committed_at)


# --------------------------------------------------------------------------
# docusaurus.config.js parsing
# --------------------------------------------------------------------------

_BLOCK_COMMENT = re.compile(r"/\*.*?\*/", re.S)
# A line comment, but not the "//" inside a URL scheme such as https://
_LINE_COMMENT = re.compile(r"(?<![:\"'])//.*?$", re.M)


def _strip_js_comments(text: str) -> str:
    return _LINE_COMMENT.sub("", _BLOCK_COMMENT.sub("", text))


def _extract_balanced(text: str, start: int) -> str:
    """Return the {...} block that begins at or after ``start``."""
    open_at = text.index("{", start)
    depth = 0
    for i in range(open_at, len(text)):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[open_at : i + 1]
    raise ValueError("unbalanced braces in docusaurus.config.js")


@dataclass
class DocVersion:
    """One documentation version of a product."""

    name: str               # "3.17"  (the minor version users pick)
    label: str              # as shown in the version dropdown
    url_path: str           # "3.17" or "latest"
    patch: str | None       # "3.17.3" — the newest patch the docs describe
    banner: str             # "none" | "unmaintained" | ...
    is_current: bool        # True for the in-development / newest version
    docs_dir: Path = field(repr=False, default=Path())
    sidebar_file: Path | None = field(repr=False, default=None)

    @property
    def supported(self) -> bool:
        return self.banner != "unmaintained"

    @property
    def status(self) -> str:
        """OKF lifecycle status for concepts belonging to this version."""
        return "stable" if self.supported else "deprecated"


# Version keys are quoted either way upstream ("3.18" and '3.19' sit side by
# side in docs-scalardb); a key the regex misses falls back to versions.json and
# is wrongly reported unmaintained, so both quote styles must match.
_VERSION_ENTRY = re.compile(
    r"""(?P<key>current|["'](?P<num>[0-9]+\.[0-9]+)["'])\s*:\s*\{(?P<body>[^{}]*)\}""",
    re.S,
)


def _attr(body: str, name: str) -> str | None:
    m = re.search(rf"{name}\s*:\s*['\"]([^'\"]*)['\"]", body)
    return m.group(1) if m else None


def discover_versions(product: Product, repo_dir: Path) -> list[DocVersion]:
    """Read versions.json + docusaurus.config.js into DocVersion records."""
    config = _strip_js_comments((repo_dir / "docusaurus.config.js").read_text("utf-8"))
    block_start = config.index("versions:")
    versions_block = _extract_balanced(config, block_start)

    found: dict[str, DocVersion] = {}
    for m in _VERSION_ENTRY.finditer(versions_block):
        body = m.group("body")
        label = _attr(body, "label") or ""
        url_path = _attr(body, "path") or ""
        patch = _attr(body, "className")
        banner = _attr(body, "banner") or "none"
        is_current = m.group("key") == "current"

        # The config keeps a commented-out template; after comment stripping any
        # leftover placeholder is ignored defensively.
        if "<VERSION_NUMBER>" in label or label in ("", "X.X.X"):
            continue
        name = m.group("num") or re.sub(r"\s*\(.*\)$", "", label).strip()
        if patch in (None, "X.X.X"):
            patch = None

        docs_dir = (
            repo_dir / "docs"
            if is_current
            else repo_dir / "versioned_docs" / f"version-{name}"
        )
        sidebar_file = (
            repo_dir / "sidebars.js"
            if is_current
            else repo_dir / "versioned_sidebars" / f"version-{name}-sidebars.json"
        )
        found[name] = DocVersion(
            name=name,
            label=label,
            url_path=url_path,
            patch=patch,
            banner=banner,
            is_current=is_current,
            docs_dir=docs_dir,
            sidebar_file=sidebar_file if sidebar_file.exists() else None,
        )

    # versions.json lists every archived version; make sure none were missed.
    archived = json.loads((repo_dir / "versions.json").read_text("utf-8"))
    for name in archived:
        if name in found:
            continue
        docs_dir = repo_dir / "versioned_docs" / f"version-{name}"
        if not docs_dir.exists():
            continue
        sidebar_file = repo_dir / "versioned_sidebars" / f"version-{name}-sidebars.json"
        found[name] = DocVersion(
            name=name, label=name, url_path=name, patch=None,
            banner="unmaintained", is_current=False, docs_dir=docs_dir,
            sidebar_file=sidebar_file if sidebar_file.exists() else None,
        )

    def sort_key(v: DocVersion) -> tuple:
        parts = [int(x) for x in re.findall(r"\d+", v.name)]
        return tuple(parts)

    return sorted(found.values(), key=sort_key, reverse=True)


# --------------------------------------------------------------------------
# Sidebar parsing
# --------------------------------------------------------------------------

_SIDEBAR_JS_EXPORT = re.compile(r"const\s+sidebars\s*=\s*", re.S)


def load_sidebar(version: DocVersion) -> dict:
    """Return the English sidebar tree, or {} when unavailable.

    Versioned sidebars are plain JSON.  The ``current`` version keeps its
    sidebar in sidebars.js, which is evaluated with node.
    """
    path = version.sidebar_file
    if path is None:
        return {}
    if path.suffix == ".json":
        return json.loads(path.read_text("utf-8"))
    try:
        out = subprocess.run(
            ["node", "-e",
             f"const s=require({json.dumps(str(path))});"
             "process.stdout.write(JSON.stringify(s));"],
            capture_output=True, text=True, check=True,
        ).stdout
        return json.loads(out)
    except (subprocess.CalledProcessError, FileNotFoundError, json.JSONDecodeError):
        return {}


# Top-level sidebar category -> (OKF concept type, lifecycle phase)
SECTION_TYPES: list[tuple[re.Pattern, tuple[str, str]]] = [
    (re.compile(r"^about", re.I),        ("Concept", "design")),
    (re.compile(r"quickstart|getting started", re.I), ("Tutorial", "implement")),
    (re.compile(r"^develop", re.I),      ("Development Guide", "implement")),
    (re.compile(r"^deploy", re.I),       ("Deployment Guide", "operate")),
    (re.compile(r"^manage", re.I),       ("Operations Guide", "operate")),
    (re.compile(r"^migrate", re.I),      ("Migration Guide", "operate")),
    (re.compile(r"^troubleshoot", re.I), ("Troubleshooting", "operate")),
    (re.compile(r"^reference", re.I),    ("Reference", "implement")),
]

# Fallback rules used when a page is not reachable from the sidebar.  Each
# pattern is tried against the full path within the version and then against the
# file name alone, so `scalardb-data-loader/getting-started-import` is still
# recognised as a tutorial.
PATH_TYPES: list[tuple[re.Pattern, tuple[str, str]]] = [
    (re.compile(r"^releases/"),                       ("Release Notes", "operate")),
    (re.compile(r"^(scalar-kubernetes|helm-charts)/"), ("Deployment Guide", "operate")),
    (re.compile(r"^scalar-manager/"),                 ("Operations Guide", "operate")),
    (re.compile(r"^scalar-licensing/"),               ("Reference", "operate")),
    (re.compile(r"^(scalardb|scalardl)-samples/"),    ("Sample Application", "implement")),
    (re.compile(r"^applications/"),                   ("Sample Application", "implement")),
    (re.compile(r"^(scalardb|scalardl)-benchmarks/"), ("Benchmark Guide", "operate")),
    (re.compile(r"^ca/"),                             ("Reference", "operate")),
    (re.compile(r"error-codes|status-codes"),         ("Troubleshooting", "operate")),
    (re.compile(r"^troubleshooting"),                 ("Troubleshooting", "operate")),
    (re.compile(r"configurations?$|^configure-"),     ("Reference", "implement")),
    (re.compile(r"^getting-started|^quickstart|^try-"), ("Tutorial", "implement")),
    (re.compile(r"^how-to-|^(run|use|write)-"),       ("Development Guide", "implement")),
    (re.compile(r"^(design|features|overview|glossary|requirements|roadmap|data-modeling|consensus-commit|implementation|compatibility|learning-paths)"),
                                                      ("Concept", "design")),
    (re.compile(r"^(backup-restore|manage-|monitor|scale)"), ("Operations Guide", "operate")),
    (re.compile(r"^(install|deploy|migrate-to)"),     ("Deployment Guide", "operate")),
    (re.compile(r"^(two-phase-commit|multi-storage|transactions)"),
                                                      ("Development Guide", "implement")),
    (re.compile(r"api-guide|-reference$|^javadoc|^schema|^auth|-sdk$|^libraries"),
                                                      ("Reference", "implement")),
    (re.compile(r"-server$|^scalardb-server"),        ("Deployment Guide", "operate")),
]


def index_sidebar(tree: dict) -> dict[str, list[str]]:
    """Map a doc id to its sidebar breadcrumb (list of category labels)."""
    out: dict[str, list[str]] = {}

    def walk(items, trail: list[str]) -> None:
        for item in items or []:
            if not isinstance(item, dict):
                if isinstance(item, str):
                    out.setdefault(item, list(trail))
                continue
            kind = item.get("type")
            if kind == "category":
                label = item.get("label", "")
                link = item.get("link") or {}
                if link.get("type") == "doc" and link.get("id"):
                    out.setdefault(link["id"], list(trail) + [label])
                walk(item.get("items"), trail + [label])
            elif kind == "doc" and item.get("id"):
                out.setdefault(item["id"], list(trail))

    sidebars = {
        key: items for key, items in (tree or {}).items()
        if isinstance(items, list)
    }
    for key, items in sidebars.items():
        if "english" in key.lower() or key == "docs":
            walk(items, [])
    if not out:  # single unnamed sidebar
        for items in sidebars.values():
            walk(items, [])
    return out


# --------------------------------------------------------------------------
# Repository-sourced products
# --------------------------------------------------------------------------

# A product without a documentation site keeps its versions as release
# branches: one branch per minor line, named after it ("3.19").  Development
# lines ("main", "3") carry a -SNAPSHOT version and no release, so they are not
# versions anyone can run and are left out of the bundle.
_MINOR_BRANCH = re.compile(r"^\d+\.\d+$")
_PRERELEASE = re.compile(r"-(alpha|beta|rc|snapshot)", re.I)
_PATCH_SNAPSHOT = re.compile(r"^(\d+)\.(\d+)\.([1-9]\d*)-SNAPSHOT$")


@dataclass
class RepoVersion:
    """One release line of a product documented inside its source repository."""

    name: str               # "3.19" — the minor line, and the bundle directory
    ref: str                # git ref the content is read from
    sha: str
    committed_at: str       # ISO-8601 UTC
    release: str | None     # "3.19.0-alpha.1" — the newest release of the line
    is_current: bool = False
    source: str = "branch"  # "branch" | "tag" — what kind of ref the version is
    ref_name: str = ""      # the ref as GitHub names it: "3.19" or "v2026.11.24"
    experimental: bool = False

    @property
    def prerelease(self) -> bool:
        return bool(self.release and _PRERELEASE.search(self.release))

    @property
    def supported(self) -> bool:
        return True

    @property
    def status(self) -> str:
        """OKF lifecycle status for concepts belonging to this version."""
        return "draft" if (self.prerelease or self.experimental) else "stable"


def read_repo_file(repo_dir: Path, ref: str, path: str) -> str | None:
    """Return a file's content at ``ref``, or None when it is not there."""
    try:
        res = subprocess.run(
            ["git", "show", f"{ref}:{path}"],
            cwd=repo_dir, capture_output=True, text=True, check=True,
        )
    except subprocess.CalledProcessError:
        return None
    return res.stdout


def repo_path_kind(repo_dir: Path, ref: str, path: str) -> str | None:
    """"blob", "tree", or None when ``path`` does not exist at ``ref``."""
    try:
        res = subprocess.run(
            ["git", "cat-file", "-t", f"{ref}:{path}"],
            cwd=repo_dir, capture_output=True, text=True, check=True,
        )
    except subprocess.CalledProcessError:
        return None
    kind = res.stdout.strip()
    return kind if kind in ("blob", "tree") else None


def _release_version(repo_dir: Path, ref: str) -> str | None:
    text = read_repo_file(repo_dir, ref, "gradle.properties") or ""
    m = re.search(r"^version\s*=\s*(.+)$", text, re.M)
    if not m:
        return None
    version = m.group(1).strip()
    # `X.Y.Z-SNAPSHOT` with Z > 0 is the next patch of a line already released as
    # X.Y.(Z-1); report the released version.  A -SNAPSHOT of the first patch
    # (X.Y.0) really is not GA yet, so it stays as is.
    snap = _PATCH_SNAPSHOT.match(version)
    if snap:
        major, minor, patch = (int(x) for x in snap.groups())
        return f"{major}.{minor}.{patch - 1}"
    return version


# Release tags: "v3.20.1", "v3.19.0-alpha.1", "v2026.11.24".
_RELEASE_TAG = re.compile(r"^v(\d+(?:\.\d+)+)(-[0-9A-Za-z.]+)?$")


def _numeric(version: str) -> tuple[int, ...]:
    return tuple(int(x) for x in re.findall(r"\d+", version.split("-", 1)[0]))


def _release_tags(dest: Path, *, offline: bool) -> list[str]:
    """Names of the release tags, fetched so an offline run sees them too."""
    if offline:
        names = _run(["git", "tag", "-l", "v*"], cwd=dest).splitlines()
        return sorted(n for n in names if _RELEASE_TAG.match(n))
    lines = _run(["git", "ls-remote", "--tags", "origin"], cwd=dest).splitlines()
    names = sorted({
        line.split("refs/tags/", 1)[1].removesuffix("^{}")
        for line in lines if "refs/tags/" in line
    })
    names = [n for n in names if _RELEASE_TAG.match(n)]
    have = set(_run(["git", "tag", "-l"], cwd=dest).splitlines())
    for name in names:
        if name not in have:
            _run(["git", "fetch", "--depth", "1", "origin",
                  f"+refs/tags/{name}:refs/tags/{name}"], cwd=dest)
    return names


def _latest_release(tags: list[str], line: str) -> str | None:
    """The newest released version of a minor line, from its tags.

    A branch's gradle.properties says what the branch *builds*, which runs ahead
    of what was published: a line can carry `3.20.2` for days before the tag and
    the artifacts exist.  The tags are what anyone can actually depend on.  A GA
    release wins over any pre-release; a line with only pre-releases reports the
    newest of those.
    """
    stable: list[str] = []
    pre: list[str] = []
    for tag in tags:
        m = _RELEASE_TAG.match(tag)
        if not m or not (m.group(1) + ".").startswith(line + "."):
            continue
        (pre if m.group(2) else stable).append(tag[1:])
    if stable:
        return max(stable, key=_numeric)
    if pre:
        return max(pre, key=lambda v: (_numeric(v), v))
    return None


def sync_repo_versions(product: Product, cache_dir: Path, *,
                       offline: bool = False) -> list[RepoVersion]:
    """Clone the product repository and fetch every release line it has."""
    dest = cache_dir / product.repo
    if not dest.exists():
        if offline:
            raise SystemExit(
                f"{product.repo} is not cached at {dest} and --offline was given"
            )
        cache_dir.mkdir(parents=True, exist_ok=True)
        _run(["git", "clone", "--depth", "1", product.clone_url, str(dest)])

    if offline:
        refs = _run(
            ["git", "for-each-ref", "--format=%(refname:short)", "refs/remotes/origin"],
            cwd=dest,
        ).splitlines()
        names = sorted({r.split("/", 1)[1] for r in refs if "/" in r
                        and _MINOR_BRANCH.match(r.split("/", 1)[1])})
    else:
        heads = _run(["git", "ls-remote", "--heads", "origin"], cwd=dest).splitlines()
        names = sorted({
            line.split("refs/heads/", 1)[1] for line in heads
            if "refs/heads/" in line
            and _MINOR_BRANCH.match(line.split("refs/heads/", 1)[1])
        })
        for name in names:
            _run(["git", "fetch", "--depth", "1", "origin",
                  f"+refs/heads/{name}:refs/remotes/origin/{name}"], cwd=dest)

    tags = _release_tags(dest, offline=offline)

    def stamp(ref: str) -> tuple[str, str]:
        sha = _run(["git", "rev-parse", f"{ref}^{{commit}}"], cwd=dest)
        committed_at = _run(
            ["git", "show", "-s",
             "--format=%cd", "--date=format-local:%Y-%m-%dT%H:%M:%SZ", sha],
            cwd=dest,
        )
        return sha, committed_at

    versions: list[RepoVersion] = []
    if product.versioning == "tag":
        # No release branches: every GA release tag is a version, read at the tag.
        for tag in tags:
            if _RELEASE_TAG.match(tag).group(2):
                continue
            ref = f"refs/tags/{tag}"
            sha, committed_at = stamp(ref)
            versions.append(RepoVersion(
                name=tag[1:], ref=ref, sha=sha, committed_at=committed_at,
                release=tag[1:], source="tag", ref_name=tag,
                experimental=product.experimental,
            ))
        names = []
    for name in names:
        ref = f"origin/{name}"
        sha, committed_at = stamp(ref)
        versions.append(RepoVersion(
            name=name, ref=ref, sha=sha, committed_at=committed_at,
            release=_latest_release(tags, name) or _release_version(dest, ref),
            ref_name=name, experimental=product.experimental,
        ))

    versions.sort(key=lambda v: tuple(int(x) for x in re.findall(r"\d+", v.name)),
                  reverse=True)
    if versions:
        versions[0].is_current = True
    return versions


def classify(doc_id: str, breadcrumb: list[str]) -> tuple[str, str]:
    """Return (OKF concept type, lifecycle phase) for a documentation page."""
    if breadcrumb:
        for pattern, result in SECTION_TYPES:
            if pattern.search(breadcrumb[0]):
                return result
    basename = doc_id.rsplit("/", 1)[-1]
    for pattern, result in PATH_TYPES:
        if pattern.search(doc_id) or pattern.search(basename):
            return result
    return ("Documentation Page", "implement")
