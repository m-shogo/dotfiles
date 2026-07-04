# Lessons Learned

Append concise cross-project learnings here.

## Maintenance

- Review this file once a month.
- Merge duplicates.
- Promote reusable workflows to `../playbooks/`.
- Promote repeatable checks to `../checklists/`.
- Archive stale entries.
- Do not promote to global rules without explicit approval.
- Run `lessons-review` to generate read-only promotion proposals.


## Entry format

```md
## YYYY-MM-DD - Short title

Type: Mistake | Good pattern | Preference | Friction
Context:
Lesson:
Suggested destination: lessons | playbook | checklist | project instructions | global rules candidate
Status: captured | promoted | rejected
```

## 2026-05-19 - Ask before changing global instructions

Type: Mistake
Context: Global AI instruction files and related setup were created before explicit approval.
Lesson: For global instruction files, security settings, Git/SSH settings, shell startup files, automations, and background services, propose the change first and apply only after approval.
Suggested destination: global rules candidate
Status: captured

## 2026-05-19 - Put company-specific notes where the work happens

Type: Good pattern
Context: Codia clone and SSH alias notes were considered for shared AI references, but they are more visible inside `~/Developer/work/codia`.
Lesson: Company-specific operational notes should live in the relevant work area, while global notes should stay generic.
Suggested destination: work-area README
Status: promoted

## 2026-05-21 - Do not trust cwd for repository placement

Type: Mistake
Context: A personal Git repository was created under `~/Documents/boat-pon` because the agent trusted the current working directory and writable sandbox instead of checking the configured repository placement rules.
Lesson: Before creating, cloning, initializing, or editing a repository, verify `pwd` against the workspace rules. Personal repos belong under `~/Developer/personal`; Codia repos belong under `~/Developer/work/codia`. A writable cwd is not approval to continue there. If cwd is under `~/Documents`, `~/Desktop`, or `~/Downloads`, stop and relocate or ask first.
Suggested destination: global rules candidate, checklist, playbook
Status: promoted

## 2026-05-26 - 3連単ライブ検証は1000件まで採否保留が妥当

Type: Good pattern
Context: boat-ponのB1フィルターで外部検証ROI=0.73と低い中、ライブ運用を継続するか議論。Codexが3連単の分散の大きさ（1ベット標準偏差6〜8 ROI単位）から統計的目安を算出。
Lesson: 3連単のような高分散ベットは300件でROI傾向がぼんやり見える段階、600件で条件付き採用、1000件でようやく判断の入口。月次30件なら採用確定まで3年超かかる。「数ヶ月で有効性確認」は不可能。ライブ運用は短期勝ち負け判定ではなくデータ収集と割り切る。
Suggested destination: project instructions (boat-pon)
Status: captured

## 2026-05-26 - in-sampleフィルターは外部検証を優先して採否を決める

Type: Good pattern
Context: boat-ponで B1(ratio<1.5)+A2(ratio>=1.5) フィルターが2024/2025 in-sample でROI=2.1だったが、2022/2023外部検証でB1=0.73、A2=0.64と大幅に低下した。Codex相談の結果、A2はBUY除外、B1は最小額/paper継続と判断。
Lesson: フィルターはin-sampleで見つかったものでも外部検証結果を主、in-sampleを参考として採否を決める。外部検証ROIがランダムベット水準（競艇≒0.75）を下回るなら「edge未確認」扱い。「サンプルが小さい」は2年連続同水準なら通らない。追加フィルターで2022-2023に合わせ込むのは過学習の二重化なので禁止。
Suggested destination: project instructions (CLAUDE.md in boat-pon)
Status: captured

## 2026-05-26 - decision_historyのBUY/SKIP/WATCH区別を確認する

Type: Good pattern
Context: boat-pon外部検証で、全decisionレコード vs decision='BUY'のみで件数が5-10倍異なることを発見。セッション8のROI分析はBUYのみを対象にしていたが、コンテキストを引き継ぐ際にこの前提が失われた。
Lesson: decision_historyのROI分析では、必ずdecision列の構成を確認してから分析する。`SELECT decision, COUNT(*) FROM decision_history GROUP BY decision` を最初に実行する。
Suggested destination: project instructions (CLAUDE.md in boat-pon)
Status: captured

## 2026-05-26 - retroactive生成データは市場条件の違いを考慮する

Type: Good pattern
Context: 2022年のodds_snapshots検証で、hit率が1.30% (2024は1.91%)と大幅に低く、avg_oddsも59x (2024は44x) と高かった。retroactiveに現在のモデルパラメータを適用した2022データは市場特性が現在と異なる。
Lesson: 過去年度の外部検証では、まず年次別のベースラインhit率・avg_oddsを確認して、データの特性差を理解してから個別フィルターの評価に進む。
Suggested destination: project instructions
Status: captured

## 2026-05-25 - 時刻・所要時間は必ず実測してから答える

Type: Mistake
Context: バックフィル完了時刻を「7:30頃なので9時〜9時半」と答えたが、実際は21:55。`date`コマンドを実行せず推測で出した。
Lesson: 時刻・所要時間・残り件数など数値が絡む見積もりは、必ず`date`やSQLで実測してから答える。「たぶんこうだろう」で数字を出さない。
Suggested destination: global rules candidate
Status: captured

## 2026-05-27 - Claude Code CLIを副担当として使い、Codexがレビューする

Type: Good pattern
Context: boat-ponでClaude Code CLI (`claude -p`) が利用可能なことを確認。ユーザーは「Claudeが作業、Codexがレビュー」の形を希望し、Codexのコンテキスト消費を抑えたい。
Lesson: 他repoでも、Claude Code CLIが入っている場合は `claude -p` に限定スコープの調査・実装・自己検証を投げ、Codexは司令塔として結果の要約、diffレビュー、テスト、採否判断、commit/pushを担当する。Claudeにレビュー担当をさせない。Claude側でもレビューが必要なら「Codexにレビューさせる」運用にする。Claudeには必ずcwd、禁止事項、成果物、実行してよい/悪いコマンドを明記する。大量fetch、DB書き込み、破壊的操作、認証・秘密情報はClaudeに勝手に実行させない。
Suggested destination: playbook/checklist
Status: captured

## 2026-05-27 - Claudeは作業担当、Codexは司令塔とレビュー担当

Type: Mistake / User preference
Context: boat-ponで中規模作業を進める際、Codexが主に実装し、Claudeへ読み取りレビューを依頼してしまった。ユーザーから「Claudeにレビュー絶対ダメ。Claudeにやってもらう。君がレビュー。ClaudeにもCodexにレビューさせる。君は司令塔」と明確に指摘された。
Lesson: Claude/Codex併用では役割を逆にしない。Claudeは作業者として調査・実装・自己検証・作業報告を担当する。Codexは司令塔としてタスク設計、禁止事項の指定、差分レビュー、検証、採否判断、commit/pushを担当する。Claudeへ「レビューして」と投げない。Claude側でレビューが必要な時も、ClaudeにCodex CLIを呼ばせるか、Codexが直接レビューする。Codexが実装してClaudeがレビューする形はユーザー意図に反する。
Suggested destination: global rules candidate / playbook
Status: captured

## 2026-05-27 - Codex CLIとClaude Code CLIを相互相談に使う

Type: Good pattern
Context: ユーザーから、Claudeアプリ側からもCodex CLIを呼べるため「Codexに聞いて」と言ったらCLIでCodexへ聞き、Codex側でも「Claudeに聞いて」と言われたらClaude Code CLIへ聞く運用にしたいと指定された。
Lesson: 他repoでも、利用可能ならCodex CLIとClaude Code CLIを相互相談役として使う。Claude側で「Codexに聞いて」と言われたらCodex CLIへ、Codex側で「Claudeに聞いて」と言われたら `claude -p` へ、限定スコープ・cwd・禁止事項・期待する出力形式を明記して投げる。返答は全文を貼らず、要点・差分・検証結果だけを戻してコンテキスト消費を抑える。危険操作、大量fetch、DB書き込み、秘密情報、破壊的操作は相互CLIに勝手に実行させない。
Suggested destination: playbook/checklist
Status: captured

## 2026-05-27 - cwdは学習で自動修正されないので毎回実体repoへ固定する

Type: Mistake
Context: boat-pon作業中に環境cwdが `/Users/m-shogo/Documents/boat-pon` へ戻ることが複数回あった。実体repoは `/Users/m-shogo/Developer/personal/boat-pon`。グローバルルールにはDocuments配下でsource workをしない規則があるが、アプリ/起動元が渡すcwd自体は学習ログでは自動変更されない。
Lesson: 作業開始時とユーザーのenvironment_contextが変わった時は必ず `pwd` / `git status --short --branch` / 実体repoパスを確認する。cwdがDocuments/Desktop/Downloads等なら、そのcwdでは編集・生成・git操作をせず、正しい `~/Developer/...` のrepoを `workdir` に明示して実行する。必要ならプロジェクト固有のAGENTS/CLAUDEやhandoffにも正しいcwdを明記する。
Suggested destination: global rules candidate / checklist
Status: captured

## 2026-05-27 - Claude CLI編集タスクはチェックポイント制で回収する

Type: Good pattern
Context: boat-ponで `claude -p` にDashboard UI改善を依頼したところ、短い疎通確認は正常終了したが、編集タスクは長時間無音で残った。一方で `src/App.tsx` と `src/styles.css` の差分は正しく作られており、Codex側のレビュー・テスト・ビルド・guard後に採用できた。
Lesson: Claude CLIへ中規模以上の編集タスクを投げる場合、単純な時間切れで止めない。依頼時に「進捗メモ/変更対象/完了条件」を明記し、Codex側は `git status`, `git diff`, 変更ファイルのmtime、プロセス状態を短く確認する。無音でも差分や進捗ファイルが動いているなら待つ。明らかに詰まった場合だけプロセスを止め、`git diff` をCodexが回収・レビューする。成果物は必ずCodex側で `git diff`, `npm test`, `npm run build`, `npm run guard:live` などを通してからcommit/pushする。
Suggested destination: playbook/checklist
Status: captured

## 2026-05-27 - 監視はコンテキストを食わないJSON要約で行う

Type: Good pattern
Context: boat-ponのlive監視で、ログ全文や長い出力を毎回読むとCodexのコンテキストを消費する。status:brief/readiness/day:close/watch:today にJSON出力を追加した。
Lesson: 継続監視は原則 `--json` の1行要約、必要なログは `tail -n` の短い末尾、DB確認は集計SQLだけにする。異常コードやactionが変わった時だけ詳細ログ・diff・調査へ進む。バックグラウンド監視そのものはコンテキストを消費しないが、出力を会話に貼ると消費するため、要約値だけ見る。
Suggested destination: playbook/checklist
Status: captured

## 2026-05-27 - 一回の失敗で能力や運用を決めつけない

Type: User preference / Good pattern
Context: boat-ponでClaude Code CLIの中規模タスクが無音になった後、「Claudeは小規模しか無理」と短絡しそうになった。ユーザーから、そういう一回の体験で決めつけると今後ダメになるので、ネット/SNS/公式/実測を見てベスト運用を考えるよう指摘された。
Lesson: AIツール、運用、モデル性能、データ分析の判断では、一回の失敗や短い観察だけで断定しない。まず現象を分解し、公式情報・外部事例・ローカル実測を確認し、複数案を試す。記録する時も「Claudeは中規模ダメ」のような能力断定ではなく、「長い一発依頼 + 無音CLI + 完了待ち運用が危ない」のように条件付きで残す。検証不足なら「現時点では」と明示する。
Suggested destination: global rules candidate / playbook
Status: captured

## 2026-05-27 - 重要なミスや摩擦は指摘される前に自分で記録候補にする

Type: Mistake / User preference
Context: 「一回で決めつけない」ことをユーザーに指摘されてから学習ログへ残したが、ユーザーから「言われてからやらないで。前もあった。大事なことは記憶しなきゃ」と指摘された。
Lesson: 作業中に重要なミス、繰り返し摩擦、長期的に効く運用改善、ユーザーの強い好みが見えたら、ユーザーに促される前に自分から learning/playbook/checklist への記録候補として扱う。特に「cwdミス」「決めつけ」「検証不足」「危険操作境界」「Claude/Codex併用運用」のように再発すると大きく効くものは、会話で謝るだけで終わらせない。グローバルルールへ直行せず、まず concise に learning へ残し、昇格が必要なら明示して提案する。
Suggested destination: global rules candidate
Status: captured

## 2026-06-12 - dotfilesをMac再現とAI共通ルールの原本にする

Type: Good pattern / Preference
Context: グローバルAIルールに「証拠確認、未検証分離、スコープ拡張禁止、Jina ReaderでのX読み取り」を入れたいが、repo固有コマンドまでglobalに入れると壊れやすいと相談した。
Lesson: Macに流用する共通運用は `m-shogo/dotfiles` のchezmoi原本に置き、`~/AI/shared` と `~/.codex/AGENTS.md` / `~/.claude/CLAUDE.md` へ同期する。globalにはAIの仕事の仕方だけを置き、`pnpm test` や投資・競艇・OCR・映像制作などのrepo固有ルールは各repoの `AGENTS.md` / `CLAUDE.md` に置く。
Suggested destination: playbook / global rules candidate
Status: promoted
