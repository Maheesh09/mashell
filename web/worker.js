// Runs the Python files of Mashell with Pyodide (Python compiled for the browser).
import { loadPyodide } from "./pyodide/pyodide.mjs";

const PYTHON_FILES = ["main.py", "vfs.py", "download.py", "moxyai.py", "colors.py", "logo.py"];

onmessage = async (event) => {
  const { control, lineBytes, interrupt } = event.data;
  const offset = new Date().getTimezoneOffset();
  const hours = String(Math.floor(Math.abs(offset) / 60)).padStart(2, "0");
  const minutes = String(Math.abs(offset) % 60).padStart(2, "0");
  const TZ = `LOCAL${offset <= 0 ? "-" : "+"}${hours}:${minutes}`;
  const pyodide = await loadPyodide({ indexURL: new URL("./pyodide/", import.meta.url).href, env: { TZ } });


  const decoder = new TextDecoder();
  const write = (bytes) => {
    postMessage({ type: "out", text: decoder.decode(bytes, { stream: true }) });
    return bytes.length;
  };
  pyodide.setStdout({ write });
  pyodide.setStderr({ write });


  pyodide.setStdin({
    stdin: () => {
      Atomics.store(control, 0, 0);
      postMessage({ type: "input" });
      Atomics.wait(control, 0, 0);
      return new TextDecoder().decode(lineBytes.slice(0, control[1])) + "\n";
    },
  });


  pyodide.setInterruptBuffer(interrupt);


  for (const name of PYTHON_FILES) {
    const code = await (await fetch("../" + name, { cache: "no-store" })).text();
    pyodide.FS.writeFile(name, code);
  }

  postMessage({ type: "ready" });
  try {
    pyodide.runPython("import main\nmain.main()");
  } catch (error) {
    if (!String(error).includes("SystemExit")) write(new TextEncoder().encode(String(error)));
  }
  postMessage({ type: "exit" });
};
