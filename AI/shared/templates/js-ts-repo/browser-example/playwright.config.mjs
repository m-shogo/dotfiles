import { defineConfig, devices } from '@playwright/test';

const baseURL = 'http://127.0.0.1:4175';

export default defineConfig({
  testMatch: '**/*.spec.mjs',
  retries: process.env.CI ? 1 : 0,
  reporter: [['list'], ['html', { open: 'never' }]],
  webServer: { command: 'node server.mjs', url: baseURL, reuseExistingServer: false },
  use: { baseURL, trace: 'retain-on-failure', screenshot: 'only-on-failure' },
  projects: [
    { name: 'desktop-chromium', use: { ...devices['Desktop Chrome'] } },
    { name: 'mobile-webkit', use: { ...devices['iPhone 15'] } },
  ],
});
