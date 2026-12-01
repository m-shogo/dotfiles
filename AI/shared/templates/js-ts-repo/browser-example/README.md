# ブラウザ検証の実行例

問い合わせフォームを合成データで検証します。ブラウザ内で API の成功と失敗を差し替えるため、外部 API、ログイン、本番データは不要です。

テンプレート直下の `mise.toml` とこのディレクトリの内容を新しい検証用 repo にコピーして実行します。

```bash
mise trust
mise install
mise exec -- pnpm install --frozen-lockfile
mise exec -- pnpm exec playwright install chromium webkit
mise exec -- pnpm run test:browser
```

Linux CI でブラウザの OS 依存も必要な場合は、`playwright install --with-deps chromium webkit` を使います。デスクトップ Chromium のクリックとキーボード、iPhone 相当の WebKit のタップで送信を確認し、両方で API エラーと axe を検証します。失敗時は trace とスクリーンショットを保存します。検証対象の URL やログイン方法を変える場合は、プロジェクト README を更新します。

## スクリーンショット比較

`contact.visual.example.mjs` を `contact.visual.spec.mjs` として追加すると、フォームだけを画像比較できます。基準画像は同じ OS、ブラウザ、フォント、画面幅の環境で `pnpm run test:browser --update-snapshots` を使って生成し、差分をレビューしてからコミットします。[Playwright の画像比較](https://playwright.dev/docs/test-snapshots)

## Lighthouse

`lighthouserc.cjs` はローカルで3回測り、結果を `lighthouse-results/` に保存する任意の構成です。対象 repo の devDependencies に `@lhci/cli` を追加したうえで、Chrome が使える環境で `mise exec -- pnpm exec lhci autorun --config=./lighthouserc.cjs` を実行します。最初は警告で計測し、安定した時点で案件の予算に合わせて CI の判定を調整します。公開後の INP などは実ユーザーのデータでも確認します。[Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci) · [Web Vitals](https://web.dev/articles/vitals)
