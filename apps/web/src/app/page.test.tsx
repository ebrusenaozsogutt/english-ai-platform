import { render, screen } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";

vi.mock("@/hooks/use-health", () => ({
  useHealth: vi.fn(),
}));

import Home from "@/app/page";
import { useHealth } from "@/hooks/use-health";

type HealthQueryState = ReturnType<typeof useHealth>;

const mockedUseHealth = vi.mocked(useHealth);

function mockHealthState(
  state: Pick<HealthQueryState, "data" | "isError" | "isLoading">,
) {
  mockedUseHealth.mockReturnValue(state as HealthQueryState);
}

describe("Home", () => {
  beforeEach(() => {
    mockedUseHealth.mockReset();
  });

  it("renders the foundation page while backend health is loading", () => {
    mockHealthState({ data: undefined, isError: false, isLoading: true });

    render(<Home />);

    expect(
      screen.getByRole("heading", { name: "Frontend Foundation Ready" }),
    ).toBeInTheDocument();
    expect(screen.getByText("Checking…")).toBeInTheDocument();
  });

  it("shows an unavailable state when the health request fails", () => {
    mockHealthState({ data: undefined, isError: true, isLoading: false });

    render(<Home />);

    expect(screen.getByText("Unavailable")).toBeInTheDocument();
  });

  it("renders connected health data", () => {
    mockHealthState({
      data: {
        status: "ok",
        service: "ai-english-platform-api",
        environment: "development",
        database: "ok",
        redis: "ok",
      },
      isError: false,
      isLoading: false,
    });

    render(<Home />);

    expect(screen.getByText("Connected")).toBeInTheDocument();
    expect(screen.getAllByText("OK")).toHaveLength(2);
  });
});
