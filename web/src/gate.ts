export type Command = "LEFT" | "RIGHT" | "HOLD";

export interface Decision {
  command: Command;
  reason: string;
}

// Placeholders. Choose real values from validation data on Day 7.
export const MIN_CONFIDENCE = 0.7;
export const MAX_MOTION = 0.3;

/** Turn a prediction into a command, or HOLD when it shouldn't be trusted. */
export function decide(pRight: number, motion: number): Decision {
  // Written so that NaN also ends in HOLD.
  if (!(motion <= MAX_MOTION)) return { command: "HOLD", reason: "Head is moving" };
  const confidence = Math.max(pRight, 1 - pRight);
  if (!(confidence >= MIN_CONFIDENCE)) return { command: "HOLD", reason: "Not confident enough" };
  return {
    command: pRight > 0.5 ? "RIGHT" : "LEFT",
    reason: `${Math.round(confidence * 100)}% confident`,
  };
}
