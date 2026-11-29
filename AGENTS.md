# rippoutai-kiwamatter（Claude・Codex 共通の決まり。CLAUDE.md と AGENTS.md は同じ中身）

マンガ 立方体 極マッター。透視図の立方体を描く練習ゲーム（MPK・楕円極マッターの姉妹版）。2026-11-29 公開：https://manga-tools.github.io/rippoutai-kiwamatter/

- 引き継ぎ・進捗は `00_AI作業/プロジェクト/画力アップアプリ開発/`（最初に 引き継ぎ.md を読む。進めたら 進捗.md に書き足す）
- 仕様は同じフォルダの `成果物/立方体極マッター_仕様.md`
- 本体は `index.html` 1枚。サーバー不要
- 中身の出どころ：ゲームの流れ・関門・級・入力処理は `~/code/daen-kiwamatter`、3D投影とカメラ設定は「デッサン力向上アプリ開発」の予測パース立方体（YPC）
- `// ===== CORE START` 〜 `CORE END` が立方体の生成と採点。Node のシミュレーションはこの部分だけを読み込んで回す
- GitHub：manga-tools/rippoutai-kiwamatter（公開リポジトリ・GitHub Pages は main の / から）。push するとそのまま公開ページに反映されるので、未発表の素材やデバッグ用UIは入れない
- GA4：G-KSLP9MYRZW（manga-tools.github.io で開いたときだけ送る）
- 変更は小さく1つずつ。頼まれていない所は触らない
- 数値を変えるときは、先に Node.js のシミュレーションで確かめてから入れる
- 確認：Python で `<script>` ブロックを抜き出して `node --check`。最後はごとうさんが iPad＋Apple Pencil 実機で確認する
- 直したら画面のバージョン表記を上げる（いま `RKM Ver 0.2.4`）
- コミット・プッシュは `~/code/CLAUDE.md` の決まりに従う
