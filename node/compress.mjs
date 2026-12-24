// Shrink one PDF. Node.js 20 or newer, no packages.
//   RAPIDAPI_KEY=... node compress.mjs scan.pdf smaller.pdf 1000
import { openAsBlob } from "node:fs";
import { writeFile } from "node:fs/promises";

const HOST = "pdf-compressor-target-file-size-sharp-text.p.rapidapi.com";
const [source, target, kb = "1000"] = process.argv.slice(2);
if (!target) throw new Error("usage: node compress.mjs <source.pdf> <target.pdf> [target size in KB]");

const form = new FormData();
form.append("file", await openAsBlob(source), "file.pdf");
form.append("target_kb", kb);
const r = await fetch(`https://${HOST}/pdf-compress`, {
  method: "POST",
  headers: { "x-rapidapi-host": HOST, "x-rapidapi-key": process.env.RAPIDAPI_KEY },
  body: form,
});
if (!r.ok) throw new Error(`HTTP ${r.status} ${await r.text()}`);
const d = await r.json();
await writeFile(target, Buffer.from(d.pdf.split(",")[1], "base64"));
console.log(`${d.original_size} -> ${d.size} bytes, ${d.saved_percent}% smaller, target reached: ${d.reached_target}`);
