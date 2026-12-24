# PDF Compress API - reduce a PDF to a target file size (Python, Node.js, cURL, n8n)

Shrink a PDF to the size an upload form or a mail server accepts. Only the pictures inside get smaller, text and lines are not touched, so you can still search and copy the text.

API: [PDF Compressor - Target File Size, Sharp Text](https://rapidapi.com/sugared-ship-tools-api/api/pdf-compressor-target-file-size-sharp-text) on RapidAPI. The free plan has 100 requests a month and stops at the limit.

## Quick start

1. Get a key: open the [pricing page](https://rapidapi.com/sugared-ship-tools-api/api/pdf-compressor-target-file-size-sharp-text/pricing), pick **BASIC** (free) and copy your key from the playground.
2. Run an example:

```bash
git clone https://github.com/netfileyjs-arch/pdf-compress-api
cd pdf-compress-api
pip install requests        # only for the Python examples
export RAPIDAPI_KEY=your-key
```

```text
$ python python/compress_folder.py scans/ 800
scan.pdf: 2,488 KB -> 734 KB, 70% smaller
text.pdf: already 30 KB, skipped
```

(`scan.pdf` is a generated test page with one large picture. Your files will give other numbers.)

## Examples

| File | What it does | Run |
|---|---|---|
| [`python/compress_folder.py`](python/compress_folder.py) | Every PDF of a folder below a limit, small files are skipped | `python python/compress_folder.py scans/ 800` |
| [`node/compress.mjs`](node/compress.mjs) | One file, no packages | `node node/compress.mjs scan.pdf smaller.pdf 500` |

### cURL

```bash
curl -X POST "https://pdf-compressor-target-file-size-sharp-text.p.rapidapi.com/pdf-compress" \
  -H "x-rapidapi-host: pdf-compressor-target-file-size-sharp-text.p.rapidapi.com" \
  -H "x-rapidapi-key: YOUR_RAPIDAPI_KEY" \
  -F file=@scan.pdf \
  -F target_kb=1000 \
  -F output=file \
  -o smaller.pdf
```

## No code: n8n, Make, Zapier

**n8n:** import [`n8n/pdf-compress-api.json`](n8n/pdf-compress-api.json) (menu > *Import from File*) and put your key in the HTTP Request node. Opens a small upload form and returns the finished file. Connect Google Drive, Gmail or S3 after it.

In Make add **HTTP > Make a request** with body type *Multipart/form-data*:

| Field | Value |
|---|---|
| URL | `https://pdf-compressor-target-file-size-sharp-text.p.rapidapi.com/pdf-compress` |
| Method | POST |
| Header `x-rapidapi-host` | `pdf-compressor-target-file-size-sharp-text.p.rapidapi.com` |
| Header `x-rapidapi-key` | your key |
| Body (multipart/form-data) | `file` = the file, `target_kb` = `1000`, `output` = `file` |

## Good to know

- A PDF that is mostly text has little to remove. If nothing can be saved you get your file back unchanged.
- `target_kb` is a goal, not a promise. If it cannot be reached you get the smallest version and `reached_target` is `false`.
- 20 MB per request. Password protected files are refused, and a digital signature does not stay valid.

## When you do not need this API

On your own machine [Ghostscript](https://www.ghostscript.com/) does this for free: `gs -sDEVICE=pdfwrite -dPDFSETTINGS=/ebook -o small.pdf big.pdf`. The API is for places where you cannot install it, and for the target size, which Ghostscript has no option for.

## Price

| Plan | Price / month | Requests / month |
|---|---|---|
| BASIC | Free | 100 |
| PRO | $4.99 | 5,000 |
| ULTRA | $12.99 | 25,000 |
| MEGA | $39.99 | 100,000 |

Prices are those of the [RapidAPI page](https://rapidapi.com/sugared-ship-tools-api/api/pdf-compressor-target-file-size-sharp-text/pricing), which is always the current one.

## More tools

Same maker, same style: [Website to Markdown API](https://github.com/netfileyjs-arch/website-to-markdown-api), [PDF Merge and Split API](https://github.com/netfileyjs-arch/pdf-merge-split-api), [App Store Reviews API](https://github.com/netfileyjs-arch/app-store-reviews-api), [Disposable Email Check API](https://github.com/netfileyjs-arch/disposable-email-check-api). All of them: [sugared-ship-tools](https://github.com/netfileyjs-arch/sugared-ship-tools).

Found a bug or need another example? Open an issue.

The code in this repository is MIT licensed. It is maintained by Sugared Ship Tools, the maker of the API.
