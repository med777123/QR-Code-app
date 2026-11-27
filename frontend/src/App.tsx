import { Activity, ArrowRight, Database, Layers3, ShieldCheck } from 'lucide-react'
import { motion, useReducedMotion } from 'motion/react'
import { useCallback, useEffect, useState } from 'react'

import { Button } from '@/components/ui/button'
import { getHealth } from '@/services/api'
import type { HealthPayload } from '@/types/health'

type ApiState =
  | { kind: 'loading' }
  | { kind: 'healthy'; payload: HealthPayload }
  | { kind: 'unavailable' }

function App() {
  const [apiState, setApiState] = useState<ApiState>({ kind: 'loading' })
  const [requestId, setRequestId] = useState(0)
  const reduceMotion = useReducedMotion()

  const retry = useCallback(() => {
    setApiState({ kind: 'loading' })
    setRequestId((current) => current + 1)
  }, [])

  useEffect(() => {
    const controller = new AbortController()

    getHealth(controller.signal)
      .then((payload) => setApiState({ kind: 'healthy', payload }))
      .catch((error: unknown) => {
        if (!(error instanceof DOMException && error.name === 'AbortError')) {
          setApiState({ kind: 'unavailable' })
        }
      })

    return () => controller.abort()
  }, [requestId])

  return (
    <main className="min-h-svh bg-background px-5 py-8 text-foreground sm:px-8 lg:px-12">
      <div className="mx-auto flex w-full max-w-6xl flex-col gap-16">
        <header className="flex items-center justify-between gap-6">
          <div className="flex items-center gap-3" aria-label="ESIX Smart Business">
            <span className="flex size-10 items-center justify-center rounded-xl bg-primary text-primary-foreground">
              <Layers3 aria-hidden="true" />
            </span>
            <div>
              <p className="text-sm font-semibold">ESIX</p>
              <p className="text-xs text-muted-foreground">Smart Business</p>
            </div>
          </div>
          <a
            className="text-sm font-medium text-muted-foreground underline-offset-4 hover:text-foreground hover:underline"
            href="/api/v1/docs/"
          >
            Documentation API
          </a>
        </header>

        <motion.section
          animate={{ opacity: 1, y: 0 }}
          className="grid items-center gap-10 lg:grid-cols-[1.2fr_0.8fr]"
          initial={reduceMotion ? false : { opacity: 0, y: 18 }}
          transition={{ duration: 0.45, ease: 'easeOut' }}
        >
          <div className="flex flex-col gap-7">
            <p className="w-fit rounded-full border bg-card px-3 py-1 text-xs font-medium text-muted-foreground">
              Fondation technique · Phase 01
            </p>
            <div className="flex flex-col gap-4">
              <h1 className="max-w-3xl text-balance text-4xl font-semibold tracking-tight sm:text-6xl">
                Une base saine pour construire le SaaS professionnel.
              </h1>
              <p className="max-w-2xl text-pretty text-base leading-7 text-muted-foreground sm:text-lg">
                Django, React et PostgreSQL communiquent sur une origine unique, avec des contrôles de santé réels et des dépendances verrouillées.
              </p>
            </div>
            <a
              className="inline-flex w-fit items-center gap-2 text-sm font-semibold underline-offset-4 hover:underline"
              href="/api/v1/schema/"
            >
              Consulter le schéma OpenAPI
              <ArrowRight aria-hidden="true" />
            </a>
          </div>

          <section className="rounded-3xl border bg-card p-6 shadow-sm" aria-live="polite">
            <div className="flex flex-col gap-6">
              <div className="flex items-start justify-between gap-4">
                <div className="flex flex-col gap-1">
                  <p className="text-sm font-medium">État de la plateforme</p>
                  <p className="text-xs text-muted-foreground">Connexion same-origin</p>
                </div>
                <Activity aria-hidden="true" className="text-muted-foreground" />
              </div>

              {apiState.kind === 'loading' && (
                <p className="text-sm text-muted-foreground">Connexion au backend…</p>
              )}

              {apiState.kind === 'healthy' && (
                <div className="flex flex-col gap-3">
                  <div className="flex items-center gap-3">
                    <ShieldCheck aria-hidden="true" className="text-primary" />
                    <div>
                      <p className="font-semibold">API opérationnelle</p>
                      <p className="text-sm text-muted-foreground">
                        Version {apiState.payload.version}
                      </p>
                    </div>
                  </div>
                  <div className="flex items-center gap-3 rounded-2xl bg-muted p-4 text-sm">
                    <Database aria-hidden="true" />
                    PostgreSQL et migrations vérifiés par readiness
                  </div>
                </div>
              )}

              {apiState.kind === 'unavailable' && (
                <div className="flex flex-col gap-4">
                  <p className="text-sm text-muted-foreground">
                    Le backend ne répond pas encore. Vérifiez les services locaux puis relancez le contrôle.
                  </p>
                  <Button onClick={retry} type="button" variant="outline">
                    Réessayer
                  </Button>
                </div>
              )}
            </div>
          </section>
        </motion.section>
      </div>
    </main>
  )
}

export default App
