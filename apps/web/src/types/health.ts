export type HealthResponse = {
  status: string;
  service: string;
  environment: string;
  database: string;
  redis: string;
};
