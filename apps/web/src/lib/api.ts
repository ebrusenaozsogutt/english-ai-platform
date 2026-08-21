import { config } from "@/lib/config";
import type { HealthResponse } from "@/types/health";

function isHealthResponse(value: unknown): value is HealthResponse {
  if (typeof value !== "object" || value === null) {
    return false;
  }

  const response = value as Record<string, unknown>;

  return ["status", "service", "environment", "database", "redis"].every(
    (key) => typeof response[key] === "string",
  );
}

export async function getHealth(): Promise<HealthResponse> {
  const response = await fetch(`${config.apiBaseUrl}/api/health`, {
    headers: { Accept: "application/json" },
  });

  if (!response.ok) {
    throw new Error("Backend health request failed.");
  }

  const payload: unknown = await response.json();

  if (!isHealthResponse(payload)) {
    throw new Error("Backend health response is invalid.");
  }

  return payload;
}
