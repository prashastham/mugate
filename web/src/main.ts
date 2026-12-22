import { decide } from "./gate";

function element<T extends HTMLElement>(id: string): T {
  const found = document.getElementById(id);
  if (!found) throw new Error(`missing #${id}`);
  return found as T;
}

const pRight = element<HTMLInputElement>("p-right");
const motion = element<HTMLInputElement>("motion");

function render(): void {
  const { command, reason } = decide(pRight.valueAsNumber, motion.valueAsNumber);
  element("command").textContent = command;
  element("reason").textContent = reason;
  element("p-right-value").textContent = pRight.value;
  element("motion-value").textContent = motion.value;
}

pRight.addEventListener("input", render);
motion.addEventListener("input", render);
render();

// Day 5: load the ONNX model with onnxruntime-web, inside a Web Worker.
// Day 6: run `npm run wasm`, then filter each chunk with src/wasm before the model.
