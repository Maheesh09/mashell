
const term = new Terminal({
  convertEol: true,            // Python's "\n" becomes a real new line
  cursorBlink: true,
  fontFamily: "Cascadia Mono, Consolas, 'DejaVu Sans Mono', monospace",
  fontSize: 15,
  theme: { background: "#0f0b1e", foreground: "#e5e7eb", cursor: "#22d3ee" },
});
const fit = new FitAddon.FitAddon();
term.loadAddon(fit);
term.open(document.getElementById("terminal"));
try {
  term.loadAddon(new WebglAddon.WebglAddon());   // draws the █ and ╗ logo blocks without gaps
} catch (e) {
  console.log("WebGL not available, using the normal renderer");
}
fit.fit();
window.addEventListener("resize", () => fit.fit());
term.focus();

if (!window.crossOriginIsolated) {
  term.write("Mashell needs special server headers. Start it with: python serve.py\n");
  throw new Error("not cross-origin isolated");
}


const control = new Int32Array(new SharedArrayBuffer(8));
const lineBytes = new Uint8Array(new SharedArrayBuffer(4096));
const interrupt = new Uint8Array(new SharedArrayBuffer(1));   // 2 = Ctrl+C

const worker = new Worker("web/worker.js", { type: "module" });
worker.postMessage({ control, lineBytes, interrupt });
term.write("Starting Python...");

let waitingForLine = false;   // is Python inside input() right now?
let line = "";
let finished = false;
let typeAhead = "";           // keys pressed while a command was still running

worker.onmessage = (event) => {
  const msg = event.data;
  if (msg.type === "ready") term.write("\r\x1b[2K");                  // wipe "Starting Python..."
  if (msg.type === "out") term.write(msg.text);
  if (msg.type === "input") {
    waitingForLine = true;
    line = "";
    const keys = typeAhead;     // replay keys typed too early, like a real terminal
    typeAhead = "";
    if (keys) handleKeys(keys);
  }
  if (msg.type === "exit") {
    finished = true;
    term.write("\n\x1b[90m[Mashell closed. Press Enter to start again.]\x1b[0m\n");
  }
};

function sendLine(text) {
  const bytes = new TextEncoder().encode(text).slice(0, lineBytes.length);
  lineBytes.set(bytes);
  control[1] = bytes.length;
  Atomics.store(control, 0, 1);
  Atomics.notify(control, 0);      // wake the worker up
  waitingForLine = false;
}

term.onData((data) => handleKeys(data));

function handleKeys(data) {
  if (finished) { if (data === "\r") location.reload(); return; }
  if (data === "\x03") {                       // Ctrl+C
    if (waitingForLine) { term.write("^C\n"); sendLine(""); }   // clear the line, like bash
    else interrupt[0] = 2;                     // stop the running command
    return;
  }
  if (!waitingForLine) { typeAhead += data; return; }   // keep it for later
  const enter = data.indexOf("\r");
  if (enter !== -1) {                          // Enter: send the line, keep the rest for later
    const before = data.slice(0, enter);
    typeAhead = data.slice(enter + 1) + typeAhead;
    line += before;
    term.write(before + "\n");
    sendLine(line);
    return;
  }
  if (data === "\x7f") {                       // Backspace
    if (line.length > 0) { line = line.slice(0, -1); term.write("\b \b"); }
    return;
  }
  if (data.startsWith("\x1b")) return;         // arrow keys etc: not supported yet
  line += data;                                // normal typing or pasting
  term.write(data);
}
