const developmentApiBaseUrl = "http://localhost:8001";

export const config = {
  apiBaseUrl: process.env.NEXT_PUBLIC_API_BASE_URL ?? developmentApiBaseUrl,
} as const;
