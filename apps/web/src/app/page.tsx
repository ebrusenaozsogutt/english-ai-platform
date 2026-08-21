"use client";

import { useHealth } from "@/hooks/use-health";

export default function Home() {
  const { data: health, isError, isLoading } = useHealth();
  const isConnected = health?.status === "ok";
  const connectionStatus = isLoading
    ? "Checking…"
    : isConnected
      ? "Connected"
      : "Unavailable";

  return (
    <main className="flex flex-1 items-center justify-center px-6 py-16">
      <section className="w-full max-w-xl rounded-xl border border-zinc-200 bg-white p-8 shadow-sm sm:p-12">
        <p className="text-sm font-medium uppercase tracking-[0.2em] text-zinc-500">
          AI English Platform
        </p>
        <h1 className="mt-4 text-3xl font-semibold tracking-tight text-zinc-900 sm:text-4xl">
          Frontend Foundation Ready
        </h1>
        <p className="mt-4 text-base leading-7 text-zinc-600">
          Next.js + React + TypeScript + Tailwind
        </p>

        <div className="mt-8 border-t border-zinc-200 pt-6 text-sm leading-7 text-zinc-700">
          <p>
            Backend Connection: <span className="font-medium">{connectionStatus}</span>
          </p>
          {!isLoading && !isError && health ? (
            <>
              <p>
                Database: <span className="font-medium">{health.database.toUpperCase()}</span>
              </p>
              <p>
                Redis: <span className="font-medium">{health.redis.toUpperCase()}</span>
              </p>
            </>
          ) : null}
        </div>
      </section>
    </main>
  );
}
