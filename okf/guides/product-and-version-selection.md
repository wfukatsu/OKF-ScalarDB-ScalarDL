---
type: Decision Guide
title: 製品・エディション・バージョンの選び方
description: どの products/<product>/<version>/ を参照すべきかを決めるための判断基準。
tags: [guides, version-selection]
status: stable
---

# 製品・エディション・バージョンの選び方

## 製品

| バンドル内キー | 製品 | 使う場面 |
|---|---|---|
| `scalardb` | ScalarDB | 現行の ScalarDB 全般。Core ライブラリ、Cluster、SQL/GraphQL、Analytics、Data Loader を含む。**新規プロジェクトは原則こちら。** |
| `scalardl` | ScalarDL | 改竄検知・実行証明が要件にある場合。Ledger / Auditor、Contract / Function。 |
| `scalardb-saga` | ScalarDB Saga | **サービス間**の結果整合トランザクションを補償（Saga / TCC）で調整する場合。saga 状態は ScalarDB 経由で永続化され、メッセージブローカは不要。3.20 が最初の GA ライン（Apache-2.0。ストアは Consensus Commit 必須）。3.19 ラインはアルファのまま。 |
| `scalardb-postgres-frontend` | ScalarDB PostgreSQL Frontend | **PostgreSQL クライアント（psql / PostgreSQL JDBC / ORM）から ScalarDB を使いたい**場合。PostgreSQL ワイヤプロトコルで受けた SQL を ScalarDB トランザクションとして実行する第 3 のインターフェイス（Core CRUD API / ScalarDB SQL と並ぶ）。**PostgreSQL そのものではない**ため、`limitations.md` を先に確認する。認証・TLS は ScalarDB Cluster 配下のみ。最新は 3.20（Apache-2.0）。 |
| `scalardb-native-jdbc` | ScalarDB Native JDBC | **既存アプリケーションの SQL を書き換えずに、ScalarDB が管理するテーブルを同じデータベース上で使い続けたい**場合。データベース自身の JDBC ドライバを包むドライバで、アプリはそのデータベースの SQL 方言とネイティブトランザクションをそのまま使い、同じテーブルに対する ScalarDB トランザクションの保証は保たれる。**1 接続 = 1 データベース**で、データベースを跨ぐトランザクションは扱わない（それは ScalarDB 側の役割）。対応は PostgreSQL / MySQL / MariaDB / SQL Server / Oracle。最新は 3.20（Apache-2.0）。 |
| `scalardb-analytics-labs` | ScalarDB Analytics Labs | **Labs（実験的）。** 新しい ScalarDB Analytics アーキテクチャを単体 CLI として試す場合。DuckDB 組み込みの Query Engine で登録済みソース（PostgreSQL / MySQL）に読み取り専用 SQL を実行し、Physical Catalog と、言語モデルで構築し人がレビューする Semantic Catalog を持つ。外部の AI クエリエージェントから使う前提。Spark 版 ScalarDB Analytics（`scalardb` 配下）とは別物。全概念が `status: draft`（Apache-2.0）。 |
| `scalardb-community` | ScalarDB Community | 3.13 以前の Community 版のみを対象とした旧ドキュメント。既存システムの調査用。新規では使わない。 |

ScalarDB と ScalarDL を併用する構成では、両方の対応バージョンが噛み合うかを
それぞれの `requirements` / `compatibility` 概念で確認してください。

### ScalarDB の 2PC と ScalarDB Saga の使い分け

| | ScalarDB（サービス跨ぎは Microservice Transaction API） | ScalarDB Saga |
|---|---|---|
| 一貫性 | 強一貫（ACID） | 結果整合（補償でロールバック） |
| 適用範囲 | 複数データベース間、複数サービス間（共有クラスタ、または分離クラスタ + Transaction Coordinator） | 複数サービス間 |
| ロールバック | トランザクションのアボート | 逆順の補償ステップ実行 |
| ステップへの要求 | — | **冪等であること**（記録前に中断したステップは再実行される） |
| 障害時 | 参加者を同期的に拘束する | 別レプリカが引き取り終端状態まで駆動する |

即時の一貫性が正しさの要件なら ScalarDB のトランザクションを、補償付きの結果整合で
足りるなら ScalarDB Saga を選びます。ScalarDB 側でサービスを跨ぐときは、3.19 以降の
Microservice Transaction API（`GlobalTransactionManager` / `BranchTransaction`。アプリの
コードは 1 フェーズで、分離クラスタでは Transaction Coordinator が裏で 2PC を駆動する）を
使います。アプリケーションが `prepare` / `validate` / `commit` を自分で並べる
2PC インターフェイス（`two-phase-commit-transactions.md`）は **3.19 で非推奨** で、
3.20 の `releases/release-notes.md` が `join()` / `resume()` の削除を記録しています。
両者は排他ではなく、1 つのサービス内は ScalarDB のトランザクション、サービスを跨ぐ調整は
Saga、という組み合わせが典型です。

## バージョンの決め方

1. **既存プロジェクト** — 実際に動いている ScalarDB / ScalarDL のバージョンに合わせる。
   `build.gradle` / `pom.xml` の `com.scalar-labs` 依存、または Helm chart の
   `image.tag` から特定できます。マイナーバージョン（例 `3.17`）が
   `products/<product>/<version>/` に対応します。
2. **新規プロジェクト** — `maintenance: supported` かつ最新のバージョンを選ぶ。
   各製品の `index.md` の表で確認できます。
3. **移行検討** — 移行元と移行先の両方の `releases/release-notes.md` を突き合わせる。

`status: deprecated` / `maintenance: unmaintained` のバージョンは、
既存システムの現状把握には使えますが、新規設計の根拠にはしないでください。

### maintenance の 3 段階

| `maintenance` | 意味 | 使いどころ |
|---|---|---|
| `supported` | 上流がメンテナンス中 | 新規設計・既存プロジェクトいずれも可 |
| `unmaintained` | 上流にドキュメントはあるがメンテナンス終了 | 既存システムの調査。新規設計には使わない |
| `archived` | **上流がドキュメントサイトから削除済み** | 既存システムの調査のみ。下記の注意を必ず読むこと |

`archived` は上流にもう元データが無い状態です。バンドルに残っているのは削除直前の
スナップショットで、再生成されず、`resource` のリンクは 404 します。検証可能な出典は
`sources[]` のコミットパーマリンクだけです。引用する際は必ずアーカイブ済みである旨を添えてください。

### SQL で ScalarDB のテーブルに触る 3 つの経路

| | ScalarDB SQL（JDBC / Spring Data JDBC） | PostgreSQL Frontend | Native JDBC |
|---|---|---|---|
| アプリが書く SQL | ScalarDB SQL の文法 | PostgreSQL クライアントが送る SQL（対応サブセット） | **そのデータベース自身の方言** |
| トランザクション | ScalarDB トランザクション | ScalarDB トランザクション | **データベースのネイティブトランザクション** |
| データベースを跨ぐ | できる | できる | **できない**（1 接続 = 1 データベース） |
| ScalarDB を経由する | する | する | **しない**（ドライバが文を書き換えるだけ） |
| 主な用途 | 新規アプリ | PostgreSQL 向けのツール・ORM をそのまま使う | 既存アプリを書き換えずに ScalarDB 管理下へ移す |

排他ではありません。既存アプリのローカルな処理は Native JDBC のまま残し、データベースを跨ぐ
処理だけを ScalarDB（Core / Cluster / PostgreSQL Frontend）で書く、という組み合わせが
`products/scalardb-native-jdbc/<version>/getting-started.md` の筋書きです。

### ScalarDB Native JDBC のバージョン

**マイナーリリースライン = リポジトリのブランチ**です（`products/scalardb-native-jdbc/3.20/` = ブランチ `3.20`）。
ライン番号は**認定対象の ScalarDB のライン**を表し（ドライバ 3.20.x ⇔ ScalarDB 3.20.x）、パッチ番号は
ドライバ独自です。プロジェクト側では `com.scalar-labs:scalardb-native-jdbc` の依存バージョンで特定します。
`patch_version` は**リリース済みの最新パッチ**（そのラインの最新リリースタグ）で、ブランチが次のパッチの
内容を先に載せていることがあります。特定の修正が要るときは `releases/release-notes.md` と
Maven Central の公開状況を突き合わせてください。`editions` は付きません（上流で宣言されていないため）。

### ScalarDB Analytics Labs のバージョン

リリースブランチを持たず、**リリースタグ = バージョン**です。カレンダーバージョニング（`YYYY.M.D`、
ゼロ埋め無し）で、`products/scalardb-analytics-labs/2026.11.24/` はタグ `v2026.11.24` の内容です。
`bin/scalardb-analytics version` の出力で特定します（リリース後のビルドは `2026.11.24+3.gabc1234` のように
ビルドメタデータが付く）。`main` の未リリース分は収録していません。**Labs 製品のため全概念が
`status: draft`・`labs` タグ付き**で、`maintenance` は `labs` です。**[Planned]** と書かれた設計は未実装です。

### ScalarDB PostgreSQL Frontend のバージョン

ScalarDB Saga と同じく、**マイナーリリースライン = リポジトリのブランチ**です
（`products/scalardb-postgres-frontend/3.20/` = ブランチ `3.20`）。ライン番号は組み合わせる
ScalarDB Cluster のラインに対応します。`patch_version` は**リリース済みの最新パッチ**で、
ブランチ自体は次の `-SNAPSHOT` を積んでいるため、未リリースの修正がドキュメントに
先行して現れることがあります。`main` は未リリースの ScalarDB（`4.0.0-SNAPSHOT`）に対して
ビルドされるため収録していません。

### ScalarDB Saga のバージョン

ScalarDB Saga はドキュメントサイトを持たず、**マイナーリリースライン = リポジトリの
ブランチ**です。バンドルの `products/scalardb-saga/3.20/` はブランチ `3.20` に対応します。
プロジェクト側では `com.scalar-labs:scalardb-saga-*` の依存バージョン、または
`ghcr.io/scalar-labs/scalardb-saga-server` のイメージタグで特定できます。

- **新規設計は 3.20（最初の GA ライン）を根拠にする。** 3.20 は `guides/`
  （設定・ワークフローのモデリング・REST API・Saga の実行・ステータスコード）と
  `releases/release-notes.md` を持ち、設定キーは 3.19 アルファから改名されたものがあります
  （例: `recovery.staleness_threshold_millis`、`recovery.escalation_grace_period_seconds`）。
  3.19 ラインの概念を 3.20 の回答に混ぜないこと。
- `main` や次期マイナーブランチは `-SNAPSHOT` を積むだけの開発ラインなので、
  バンドルには入れていません。
- GA リリースが無いラインは `status: draft` / `prerelease: true` /
  `pre-release` タグが付きます（3.19 = `3.19.0-alpha.1`）。`patch_version` は
  そのラインの最新リリースタグです。**本番採用の根拠にする前に、
  現時点のリリース状況を必ず確認してください。**

## エディション

各概念は frontmatter の `editions` に、その内容が適用されるエディションを持ちます。

| エディション | 製品 | 位置づけ |
|---|---|---|
| `Community` | ScalarDB / ScalarDL | OSS。 |
| `Enterprise Standard` | ScalarDB | 商用。Cluster などを含む。 |
| `Enterprise Premium` | ScalarDB | 商用上位。Analytics、SQL インターフェースなどを含む。 |
| `Enterprise Premium Option` | ScalarDB | Premium への追加オプション機能。 |
| `Enterprise` / `Enterprise Option` | ScalarDL | ScalarDL の商用エディションとそのオプション。 |

ScalarDB Saga・PostgreSQL Frontend・Native JDBC・Analytics Labs の概念には `editions` が付きません。ライセンス区分が
ドキュメント上で宣言されていないためで、「エディション制限が無い」という意味では
ありません。採用判断の前に確認してください。

タグ形式では `edition:community` / `edition:enterprise-standard` のように
`tags` にも入っています。

エディションとは別に、機能のリリース段階は `feature_status` に入ります
（`Private Preview` / `Public Preview` / `Deprecated`）。
`feature_status: [Deprecated]` の付いた機能は新規設計で使わないでください。
Preview 段階の機能は本番投入前に SLA 対象かを確認してください。

エディションごとに何が使えるか・いくらかは
[エディション別 機能・提供物マトリクス](../pricing/edition-feature-matrix.md) と
[価格・ライセンス](../pricing/index.md) にまとまっています（**Pay as you go / 月額 / 年額の定価のみ**）。

**判断の順序:** プロジェクトが契約しているエディションを先に確定し、
そのエディションで使えない機能は提案しない。エディションが不明な場合は、
機能を提案する前にその旨を明示して確認してください。

## よくある取り違え

- **ScalarDB Core ライブラリ と ScalarDB Cluster** — 設定も API も異なります。
  対象がどちらかを確定してから設定キーを引くこと。
- **`scalardb` と `scalardb-community`** — 3.13 以降の内容は `scalardb` 側にのみあります。
  `scalardb-community` を新しいバージョンの根拠に使わないこと。
- **ScalarDB Saga と ScalarDB の 2PC** — どちらも「サービスを跨ぐトランザクション」に
  見えますが、一貫性モデルが違います。上の使い分け表で先に確定すること。
- **PostgreSQL Frontend と Native JDBC** — どちらも「既存の SQL クライアントから ScalarDB のテーブルを使う」
  ように見えますが、前者は ScalarDB トランザクション、後者はデータベースのネイティブトランザクションです。
  上の「3 つの経路」の表で先に確定すること。
- **ScalarDB Analytics と ScalarDB Analytics Labs** — 前者は Spark ベースで `scalardb` 配下、後者は
  DuckDB 組み込みの単体 CLI で別製品（Labs）。設定も CLI も価格も共有しません。
- **ドキュメントバージョンとパッチバージョン** — ディレクトリ名は
  マイナーバージョン（`3.17`）ですが、frontmatter の `patch_version`
  （`3.17.3` など）がそのドキュメントが記述する最新パッチです。
  依存バージョンを書くときはこちらを使ってください。
