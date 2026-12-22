import { expect, test } from "vitest";
import { decide } from "./gate";

test("confident and still gives a command", () => {
  expect(decide(0.9, 0).command).toBe("RIGHT");
  expect(decide(0.1, 0).command).toBe("LEFT");
});

test("holds when unsure, moving or given bad input", () => {
  expect(decide(0.55, 0).command).toBe("HOLD");
  expect(decide(0.99, 0.8).command).toBe("HOLD");
  expect(decide(NaN, 0).command).toBe("HOLD");
  expect(decide(0.99, NaN).command).toBe("HOLD");
});
