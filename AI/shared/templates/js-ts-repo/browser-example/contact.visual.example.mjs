import { expect, test } from '@playwright/test';

test('keeps the contact form layout stable', async ({ page }) => {
  await page.goto('/');
  await page.evaluate(() => document.fonts.ready);
  await expect(page.getByRole('main')).toHaveScreenshot('contact-form.png', {
    animations: 'disabled',
  });
});
