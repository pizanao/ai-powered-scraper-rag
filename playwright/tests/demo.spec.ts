import {expect, test} from '@playwright/test';

test('ai scraper rag demo', async ({page}) => {
    await page.goto('/');
    await expect(page.getByText('AI Scraping Knowledge Portal')).toBeVisible();
    await page.getByText('Biometric Attendance Rollout Risks').click();
    await expect(page.locator('[data-role="knowledge-article"]')).toBeVisible();
    await expect(page.getByText('privacy consent')).toBeVisible();
});
