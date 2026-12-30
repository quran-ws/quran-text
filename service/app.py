"""The quran-text download service.

    uvicorn app:app --reload          # from service/

GET /                      the page
GET /download?…            one file, every option a query parameter
GET /editions              the seven riwāyāt and what each carries
GET /mushafs               every muṣḥaf by id, its files and where each layer was read
GET /map                   every āyah or word of one riwāyah with its counterpart in the others
GET /compare?ayah=2:255    one Kūfī āyah in all seven, differing words flagged
GET /files                 every dataset file with size and SHA-256
GET /files/{path}          the file itself
GET /docs                  this API, generated
"""

from __future__ import annotations

from pathlib import Path
from typing import Annotated
from urllib.parse import quote

from fastapi import Depends, FastAPI, HTTPException, Query, Request, Response
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse

from dataset import EDITIONS, Dataset
from download import (FIELDS, FORMATS, GRANULARITIES, MARKER_STYLES, SIGN_LAYOUTS,
                      TEXT_FORMS, BadRequest, Options, build)
from download import _ayah_key  # the one ayah parser, reused by /compare
from mapping import MapOptions, build as build_map

HERE = Path(__file__).resolve().parent

app = FastAPI(
    title="quran-text download service",
    version="1.0",
    description=(
        "The Qurʾān as text in seven riwāyāt — Ḥafṣ, Shuʿbah, Warsh, Qālūn, Dūrī, Sūsī, "
        "Bazzī — from the King Fahd Complex's own releases, in the format your app wants. "
        "Every option is a query parameter, so a URL names one file. A correction of the data reaches it, and `/version` shows it.\n\n"
        "The common case is one URL: `/download?edition=hafs&format=txt`."),
    docs_url=None, redoc_url=None,
)
data = Dataset.load()

# A public data API: any site may read it from the browser. One middleware so
# every response carries the header — errors and /openapi.json included — and a
# route cannot forget it. The header is sent whether or not the request has an
# Origin: a CDN that caches a response fetched without one (curl, a crawler)
# must not then serve it to browsers without the header. The checksum and
# filename are exposed because a page that downloads a file wants to verify and
# name it.
CORS_HEADERS = {
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Expose-Headers": "Content-Disposition, X-Checksum-SHA256, Content-Length",
}
PREFLIGHT_HEADERS = {
    "Access-Control-Allow-Methods": "GET, HEAD, OPTIONS",
    "Access-Control-Allow-Headers": "*",
    "Access-Control-Max-Age": "86400",
}


@app.middleware("http")
async def cors(request: Request, call_next):
    if request.method == "OPTIONS" and "access-control-request-method" in request.headers:
        response = Response(status_code=200, headers=PREFLIGHT_HEADERS)
    else:
        response = await call_next(request)
    response.headers.update(CORS_HEADERS)
    return response

#: Media types by extension, for every kind of file under data/.  Not guessed
#: from the host: the deploy image has no /etc/mime.types, and the guess then
#: fell back to text/plain, so the fonts went out as text.
MEDIA_TYPES = {
    ".json": "application/json", ".csv": "text/csv; charset=utf-8",
    ".md": "text/markdown; charset=utf-8", ".html": "text/html; charset=utf-8",
    ".gz": "application/gzip", ".ttf": "font/ttf", ".otf": "font/otf",
    ".woff": "font/woff", ".woff2": "font/woff2",
}


def known_parameters_only(request: Request) -> None:
    """Refuse a query key the endpoint does not declare.

    FastAPI ignores one, so a wrong name was indistinguishable from a right
    one: `marks=0` returned 200 with every mark still on (#30).  The file is a
    pure function of its URL, which only holds if every part of the URL means
    something.
    """
    route = request.scope.get("route")
    declared = [p.alias for p in route.dependant.query_params] if route else []
    unknown = [k for k in dict.fromkeys(request.query_params) if k not in declared]
    if unknown:
        path = request.url.path
        raise BadRequest(f"unknown parameter {unknown[0]!r}; {path} takes: {', '.join(declared)}")


#: The endpoints whose answer is built from the query.  Elsewhere a query is
#: harmless, and a cache-busting `?t=` on /version or /files should still work.
STRICT = [Depends(known_parameters_only)]


@app.exception_handler(BadRequest)
async def bad_request(_: Request, e: BadRequest):
    return JSONResponse(status_code=400, content={"error": str(e)})


@app.get("/", include_in_schema=False)
def page() -> HTMLResponse:
    return HTMLResponse((HERE / "page.html").read_text(encoding="utf-8"))


#: The Google Analytics 4 tag, as page.html carries it in its <head>.
GA_TAG = (
    '<script async src="https://www.googletagmanager.com/gtag/js?id=G-TP57T88PFY"></script>\n'
    "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
    "gtag('js',new Date());gtag('config','G-TP57T88PFY');</script>\n")


@app.get("/docs", include_in_schema=False)
def docs() -> HTMLResponse:
    """FastAPI's own Swagger UI page, with the analytics tag that page.html has."""
    html = get_swagger_ui_html(openapi_url=app.openapi_url, title=app.title + " - Swagger UI")
    return HTMLResponse(html.body.decode("utf-8").replace("<head>", "<head>\n" + GA_TAG, 1))


Edition = Annotated[str, Query(description="Riwāyah: " + ", ".join(EDITIONS), pattern="^[a-z]+$")]
Flag = Annotated[bool, Query()]


@app.get("/download", summary="Download the text with the options you choose", dependencies=STRICT)
def download(
    request: Request,
    edition: Edition = "hafs",
    mushaf: Annotated[str | None, Query(description=(
        "A muṣḥaf by id, such as `hafs-kfgqpc-1405` (see `/mushafs`): the text of its riwāyah with "
        "the pages, lines and waqf signs of that muṣḥaf. `edition` is then not needed"))] = None,
    text: Annotated[str, Query(description=(
        "Text forms, comma-separated, each its own column: `rasm_uthmani` as the KFGQPC muṣḥaf "
        "prints it; `rasm_imlai` plain modern spelling (Ḥafṣ only — the only release that carries "
        "it); `plain` harakah stripped for search indexes — a matching form, not a spelling. "
        "The first is the `text` column; e.g. `rasm_uthmani,rasm_imlai`"),
        examples=["rasm_uthmani", "rasm_uthmani,rasm_imlai", "rasm_uthmani,plain"])] = "rasm_uthmani",
    markers: Annotated[str, Query(description=(
        "End-of-āyah marker appended to each āyah: `sign` ۝٢٥٥, `brackets` ﴿٢٥٥﴾, "
        "`latin` (255), or `none`"), enum=list(MARKER_STYLES))] = "none",
    waqf: Annotated[bool, Query(description="Keep the waqf marks ۖ ۗ ۚ … as printed")] = True,
    sajdah: Annotated[bool, Query(description="Keep the sajdah sign ۩")] = True,
    sajdah_line: Annotated[bool, Query(description=(
        "Keep the line drawn over the words that make the sajdah due"))] = True,
    division: Annotated[bool, Query(description="Keep the ۞ sign")] = True,
    sah: Annotated[bool, Query(description=(
        "Keep the ṣaḥḥa ࣌ the Warsh release prints after a word"))] = True,
    raised_dot: Annotated[bool, Query(description="Keep the raised round dot ࢈")] = True,
    lines: Annotated[bool, Query(description=(
        "Break the text where the printed lines break (those of the print the text follows; reconstructed in Sūsī and Bazzī by `edition`, see docs/format.md)"))] = False,
    pages: Annotated[bool, Query(description="txt/md: a `# page N` line at every page turn")] = False,
    fields: Annotated[str | None, Query(description=(
        "Extra columns, comma-separated, from: " + ", ".join(FIELDS) + ". `hafs` adds the Kūfī "
        "(Ḥafṣ) reference and its relation for non-Ḥafṣ editions. Default `surah,ayah`, "
        "plus `position,number` per word"))] = None,
    surah: Annotated[str | None, Query(description="Scope: one sūrah `2` or a range `2-3`")] = None,
    juz: Annotated[int | None, Query(description="Scope: one juz 1–30 (Bazzī has no juz layer)")] = None,
    hizb: Annotated[int | None, Query(description="Scope: one ḥizb 1–60 (Bazzī has no hizb layer)")] = None,
    page: Annotated[str | None, Query(description="Scope: one page `3` or a range `1-10`")] = None,
    ayah: Annotated[str | None, Query(description=(
        "Scope: one āyah `2:255` or a range `2:255-2:286`, in this edition's own count"))] = None,
    by: Annotated[str, Query(description="One record per `ayah` or per printed `word`",
                             enum=list(GRANULARITIES))] = "ayah",
    signs: Annotated[str, Query(description=(
        "Per word: `columns` puts the waqf marks, ۩, the sajdah line, ۞ and the editorial "
        "signs in their own `waqf`, `sajdah`, `sajdah_line`, `division`, `sah`, `raised_dot` "
        "columns and leaves `text` bare; `attached` prints them on the word as the muṣḥaf "
        "does. Which kinds appear follows the switches above"),
        enum=list(SIGN_LAYOUTS))] = "columns",
    format: Annotated[str, Query(description=(
        "`txt` one āyah per line · `json` array or nested · `csv` · `xml` Tanzil-compatible · "
        "`sql` CREATE TABLE + INSERTs · `md`"), enum=list(FORMATS))] = "txt",
    prefix: Annotated[bool, Query(description="txt: prefix each line with `surah|ayah|`")] = True,
    nested: Annotated[bool, Query(description="json: nest as surah → ayahs instead of a flat array")] = False,
    header: Annotated[bool, Query(description="Start the file with the provenance header")] = True,
    limit: Annotated[int | None, Query(description="Only the first N records (for previews)", ge=1)] = None,
    inline: Annotated[bool, Query(description="Show in the browser instead of downloading")] = False,
) -> Response:
    if mushaf is not None:
        try:
            data.mushaf_by_id(mushaf)
        except KeyError as e:
            raise BadRequest(e.args[0]) from e
        riwayah = data.riwayah_of(mushaf)
        if "edition" in request.query_params and edition != riwayah:
            raise BadRequest(f"mushaf={mushaf} is {riwayah}, not {edition}; give one of the two")
        edition = riwayah
    options = Options(
        edition=edition, mushaf=mushaf, text=text, markers=markers, waqf=waqf, sajdah=sajdah,
        sajdah_line=sajdah_line, division=division, sah=sah, raised_dot=raised_dot,
        lines=lines, pages=pages,
        fields=tuple(f.strip() for f in fields.split(",") if f.strip()) if fields is not None else None,
        surah=surah, juz=juz, hizb=hizb, page=page, ayah=ayah, by=by, signs=signs, format=format,
        prefix=prefix, nested=nested, header=header, limit=limit)
    try:
        data.mushaf(edition)
    except KeyError as e:
        raise BadRequest(str(e)) from e
    file = build(data, options, url=_canonical_url(request))
    disposition = "inline" if inline or limit else "attachment"
    return Response(
        content=file.body, media_type=file.media_type,
        headers={
            "Content-Disposition": f"{disposition}; filename*=UTF-8''{quote(file.filename)}",
            "X-Checksum-SHA256": file.sha256,
        })


def _canonical_url(request: Request) -> str:
    params = [(k, v) for k, v in request.query_params.multi_items() if k not in ("limit", "inline")]
    base = str(request.url.replace(query=None))
    return base + ("?" + "&".join(f"{k}={quote(v, safe=':,-|')}" for k, v in params) if params else "")


@app.get("/map", summary="Every āyah, or every word, of one riwāyah with its counterpart in the others",
         dependencies=STRICT)
def map_dataset(
    request: Request,
    source: Annotated[Edition, Query(alias="from", description="The riwāyah being mapped from; scope and references are in its own count")] = "hafs",
    to: Annotated[str | None, Query(description="Target riwāyāt, comma-separated; every other one when omitted")] = None,
    surah: Annotated[str | None, Query(description="Scope: one sūrah `2` or a range `2-3`")] = None,
    juz: Annotated[int | None, Query(description="Scope: one juz 1–30")] = None,
    hizb: Annotated[int | None, Query(description="Scope: one ḥizb 1–60")] = None,
    page: Annotated[str | None, Query(description="Scope: one page `3` or a range `1-10`")] = None,
    ayah: Annotated[str | None, Query(description="Scope: one āyah `2:253` or a range `2:253-2:286`")] = None,
    by: Annotated[str, Query(description="One row per `ayah` (its counterpart āyāt and relation) or per `word` (its counterpart word)", enum=list(GRANULARITIES))] = "ayah",
    text: Annotated[str, Query(description="Per word, which text form to show: rasm_uthmani, rasm_imlai (Ḥafṣ only), plain", enum=list(TEXT_FORMS))] = "rasm_uthmani",
    format: Annotated[str, Query(description="`json` (default) · `csv` · `txt` · `xml` · `sql` · `md`", enum=list(FORMATS))] = "json",
    header: Annotated[bool, Query(description="Start the file with the provenance header")] = True,
    limit: Annotated[int | None, Query(description="Only the first N rows (for previews)", ge=1)] = None,
    inline: Annotated[bool, Query(description="Show in the browser instead of downloading")] = False,
) -> Response:
    """Computed from the shared word numbering — the same number is the same
    word in every riwāyah — so it works between any two of the seven and agrees
    with `ayah-map.json`. `relation` is same, merged, split, shifted,
    unnumbered or missing. Join your data on `number`, never on sūrah:āyah."""
    options = MapOptions(
        source=source, to=tuple(t.strip() for t in to.split(",") if t.strip()) if to else (),
        surah=surah, juz=juz, hizb=hizb, page=page, ayah=ayah, by=by, text=text, format=format,
        header=header, limit=limit)
    file = build_map(data, options, url=_canonical_url(request))
    disposition = "inline" if inline or limit or format == "json" else "attachment"
    return Response(
        content=file.body, media_type=file.media_type,
        headers={
            "Content-Disposition": f"{disposition}; filename*=UTF-8''{quote(file.filename)}",
            "X-Checksum-SHA256": file.sha256,
        })


@app.get("/editions", summary="The seven riwāyāt and what each file carries")
def editions() -> list[dict]:
    return [data.edition_info(key) for key in EDITIONS]


@app.get("/mushafs", summary="Every muṣḥaf by id: its text, its files, and where each layer was read")
def mushafs(request: Request) -> dict:
    """`status` is `published`, or `no_data` for a muṣḥaf that is only named so
    far. In `layer_status`, `print` was read from that printed muṣḥaf, `package`
    was taken from the KFGQPC text package and not checked against the print,
    and `absent` is not known. `letters` says whether the letters were compared
    with the print."""
    base = str(request.url.replace(query=None, path="/files/"))

    def linked(files: dict) -> dict:
        return {k: {**f, "url": base + f["path"].removeprefix("data/")} for k, f in files.items()}

    index = data.mushaf_index
    return {**index,
            "texts": [{**t, "file": linked({"f": t["file"]})["f"]} for t in index["texts"]],
            "mushafs": [{**m, "files": linked(m["files"])} if "files" in m else m for m in index["mushafs"]]}


_DIFF_KIND = {"identical": "notation", "diacritic_variant": "vowels"}


@app.get("/compare", summary="One āyah in every riwāyah, differing words flagged", dependencies=STRICT)
def compare(
    ayah: Annotated[str, Query(description="A Kūfī (Ḥafṣ) reference like `2:255`")] = "1:4",
    waqf: Flag = False,
) -> dict:
    """Converts the Kūfī reference with the āyah map, then walks each edition's
    words. A word `differs` when the seven do not all spell it the same, and
    `kind` says how much: `letters` (rasm, ā, dotting, presence or boundary),
    `vowels` (same letters and dots, different vowelling), `notation` (the
    same qiraah written with different codepoints)."""
    ref = _ayah_key(data.mushaf("hafs"), ayah)
    index = data.word_index
    out = {"ayah": ref.key, "editions": []}
    for key in EDITIONS:
        m = data.mushaf(key)
        target = data.ayah_map.convert(ref.surah.number, ref.number, key)
        if target.relation == "unnumbered":
            span = m.surah(target.surah).basmalah
        else:
            span = m.span(m.ayah(target.surah, target.ayah).start,
                          m.ayah(target.surah, target.ayah_last or target.ayah).end)
        words = []
        for w in span:
            entry = index.word(w.number)
            differs = bool(entry.groups) or w.number_last != w.number
            words.append({
                "text": w.render(marks={"waqf"} if waqf else set()),
                "number": w.number, "ayah": w.ayah.number if w.ayah else 0,
                "differs": differs,
                "kind": _DIFF_KIND.get(entry.status, "letters") if differs else None,
                "status": entry.status,
            })
        out["editions"].append({
            "key": key, "name_en": m.name_en, "name_ar": m.name_ar,
            "ref": target.key, "relation": target.relation, "words": words})
    return out


@app.get("/version", summary="Dataset release identity, for client libraries checking for updates")
def version(response: Response) -> dict:
    """The smallest thing a client can fetch to learn whether its bundled copy
    is stale.  Cached hard: a library polling this daily should almost always
    get a 304 or a CDN hit rather than touching the application."""
    response.headers["Cache-Control"] = "public, max-age=3600"
    return data.versions()


@app.get("/files", summary="Every dataset file with size, SHA-256 and what it answers")
def files(request: Request) -> list[dict]:
    base = str(request.url.replace(query=None, path="/files/"))
    return [dict(f, url=base + f["path"]) for f in data.files()]


@app.get("/files/{path:path}", summary="One dataset file, as built")
def file(path: str) -> FileResponse:
    target = data.file_path(path)
    if target is None or not target.is_file():
        raise HTTPException(404, f"no such file: {path}; see /files")
    # A browser reads these directly: a player fetches mushaf/hafs.json to show
    # the words it highlights.
    return FileResponse(target, filename=target.name,
                        media_type=MEDIA_TYPES.get(target.suffix, "application/octet-stream"))


# HEAD on every read endpoint.
#
# It answers "is it there, and how big" without pulling the file. Only
# /files/{path} accepted it; everywhere else returned 405 — and the 405 carries
# a JSON error body, so a client probing `/download?format=txt` with HEAD was
# told `application/json`, the opposite of what the GET returns. A wrong answer
# is worse than a missing one, because nothing looks broken.
#
# Every GET route is listed, /map and /compare included: /map answers in XML and
# CSV as well as JSON, so it told the same lie in more formats, and / is what an
# uptime check probes. HEAD runs the handler and the body is dropped at the ASGI
# layer, so content-length is the real one — which is the whole point of asking.
#
# Registered separately rather than as `methods=["GET", "HEAD"]` on the route
# itself. FastAPI's default operation-id ignores the method, so a two-method
# route emits the same operationId twice and the OpenAPI schema comes out with
# duplicates — which is what generated clients collide on. /files/{path} was
# already declared that way and already warned; this fixes that one too.
for _route, _handler in (
    ("/", page),
    ("/download", download),
    ("/map", map_dataset),
    ("/editions", editions),
    ("/mushafs", mushafs),
    ("/compare", compare),
    ("/version", version),
    ("/files", files),
    ("/files/{path:path}", file),
):
    app.add_api_route(_route, _handler, methods=["HEAD"], include_in_schema=False,
                      dependencies=STRICT if _route in ("/download", "/map", "/compare") else None)
