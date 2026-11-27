import { fireEvent, render, screen } from '@testing-library/react'
import { beforeEach, describe, expect, it, vi } from 'vitest'

import App from './App'

const healthyPayload = {
  service: 'esix-smart-business-api',
  status: 'ok',
  version: '1.0.0',
}

function response(body: object, status = 200): Response {
  return new Response(JSON.stringify(body), {
    headers: { 'Content-Type': 'application/json' },
    status,
  })
}

describe('project foundation status', () => {
  beforeEach(() => {
    vi.stubGlobal('fetch', vi.fn())
  })

  it('shows the backend connection while the request is pending', () => {
    vi.mocked(fetch).mockReturnValue(new Promise(() => undefined))

    render(<App />)

    expect(screen.getByText('Connexion au backend…')).toBeInTheDocument()
  })

  it('shows the API version returned through the same-origin client', async () => {
    vi.mocked(fetch).mockResolvedValue(response(healthyPayload))

    render(<App />)

    expect(await screen.findByText('API opérationnelle')).toBeInTheDocument()
    expect(screen.getByText('Version 1.0.0')).toBeInTheDocument()
    expect(fetch).toHaveBeenCalledWith('/api/v1/health/', expect.any(Object))
  })

  it('can retry after the backend becomes available', async () => {
    vi.mocked(fetch)
      .mockResolvedValueOnce(response({ status: 'not_ready' }, 503))
      .mockResolvedValueOnce(response(healthyPayload))

    render(<App />)

    const retry = await screen.findByRole('button', { name: 'Réessayer' })
    fireEvent.click(retry)

    expect(await screen.findByText('API opérationnelle')).toBeInTheDocument()
    expect(fetch).toHaveBeenCalledTimes(2)
  })
})
