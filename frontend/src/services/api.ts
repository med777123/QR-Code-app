import type { HealthPayload } from '@/types/health'

export async function getHealth(signal?: AbortSignal): Promise<HealthPayload> {
  const response = await fetch('/api/v1/health/', {
    headers: { Accept: 'application/json' },
    signal,
  })

  if (!response.ok) throw new Error('Backend unavailable')

  const payload = (await response.json()) as Partial<HealthPayload>
  if (
    payload.service !== 'esix-smart-business-api' ||
    payload.status !== 'ok' ||
    typeof payload.version !== 'string'
  ) {
    throw new Error('Invalid health response')
  }

  return payload as HealthPayload
}
