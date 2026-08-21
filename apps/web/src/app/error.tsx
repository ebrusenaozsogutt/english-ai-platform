"use client";

type ErrorPageProps = {
  error: Error & { digest?: string };
  reset: () => void;
};

export default function ErrorPage({ reset }: ErrorPageProps) {
  return (
    <main className="flex flex-1 items-center justify-center px-6 py-16">
      <section className="w-full max-w-xl rounded-xl border border-zinc-200 bg-white p-8 text-center shadow-sm sm:p-12">
        <h1 className="text-2xl font-semibold text-zinc-900">
          Something went wrong
        </h1>
        <p className="mt-3 text-zinc-600">
          Please try again in a moment.
        </p>
        <button
          className="mt-6 rounded-md bg-zinc-900 px-4 py-2 text-sm font-medium text-white"
          onClick={() => reset()}
          type="button"
        >
          Try again
        </button>
      </section>
    </main>
  );
}
