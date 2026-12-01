import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';

test('submits synthetic data on desktop and mobile', async ({ page, isMobile }) => {
  await page.route('**/api/contact', async (route) => {
    expect(route.request().postDataJSON()).toEqual({ email: 'dev@example.invalid' });
    await route.fulfill({ status: 201, json: {} });
  });
  await page.goto('/');
  await page.getByLabel('メールアドレス').fill('dev@example.invalid');
  const submit = page.getByRole('button', { name: '送信' });
  if (isMobile) {
    await submit.tap();
  } else {
    await submit.click();
  }
  await expect(page.getByRole('status')).toHaveText('送信しました');
});

test('supports keyboard submission on desktop', async ({ page, isMobile }) => {
  test.skip(isMobile, 'Mobile touch input is checked separately.');
  await page.route('**/api/contact', (route) => route.fulfill({ status: 201 }));
  await page.goto('/');
  await page.keyboard.press('Tab');
  await expect(page.getByLabel('メールアドレス')).toBeFocused();
  await page.getByLabel('メールアドレス').fill('dev@example.invalid');
  await page.keyboard.press('Tab');
  await expect(page.getByRole('button', { name: '送信' })).toBeFocused();
  await page.keyboard.press('Enter');
  await expect(page.getByRole('status')).toHaveText('送信しました');
});

test('reports an API failure and exposes no WCAG A/AA axe violations', async ({ page }) => {
  await page.route('**/api/contact', (route) => route.fulfill({ status: 503 }));
  await page.goto('/');
  await page.getByLabel('メールアドレス').fill('dev@example.invalid');
  await page.getByRole('button', { name: '送信' }).click();
  await expect(page.getByRole('status')).toHaveText('送信できませんでした');

  const result = await new AxeBuilder({ page })
    .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'])
    .analyze();
  expect(result.violations).toEqual([]);
});
