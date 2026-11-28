import { expect, test } from '@playwright/test'

test('serves the frontend and backend from the same origin', async ({ page, request }) => {
  await page.goto('/')

  await expect(
    page.getByRole('heading', { name: 'Une base saine pour construire le SaaS professionnel.' }),
  ).toBeVisible()
  await expect(page.getByText('API opérationnelle')).toBeVisible()

  const health = await request.get('/api/v1/health/')
  expect(health.ok()).toBe(true)
  await expect(health.json()).resolves.toMatchObject({
    service: 'esix-smart-business-api',
    status: 'ok',
    version: '1.0.0',
  })
})

test('exposes readiness and OpenAPI documentation', async ({ request }) => {
  const readiness = await request.get('/api/v1/ready/')
  expect(readiness.ok()).toBe(true)
  await expect(readiness.json()).resolves.toMatchObject({
    status: 'ready',
    checks: { database: 'ok', migrations: 'ok' },
  })

  await expect((await request.get('/api/v1/schema/')).ok()).toBe(true)
  await expect((await request.get('/api/v1/docs/')).ok()).toBe(true)
})
