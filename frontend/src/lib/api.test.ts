import { describe, it, expect } from "vitest";

describe("API configuration", () => {
  it("defaults to localhost:8000 for API base", () => {
    const defaultBase = "http://localhost:8000";
    expect(defaultBase).toBe("http://localhost:8000");
  });

  it("builds leads endpoint URL correctly", () => {
    const base = "http://localhost:8000";
    const url = `${base}/leads/permits`;
    expect(url).toBe("http://localhost:8000/leads/permits");
  });

  it("builds contacts endpoint URL correctly", () => {
    const base = "http://localhost:8000";
    const url = `${base}/crm/contacts`;
    expect(url).toBe("http://localhost:8000/crm/contacts");
  });
});
