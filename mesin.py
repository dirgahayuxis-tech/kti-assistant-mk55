
        sources = []
        seen = set()
        for rank, page, text, summary in choices:
            if rank < max(0.15, score * 0.45) or page in seen:
                continue
            seen.add(page)
            sources.append((page, self.pages[page]))
            if len(sources) >= top_k:
                break
        context = self.pages[p]
        evidence = "\n\n".join(
            f"Halaman cetak {page-11} / PDF {page}:\n{text}"
            for page, text in sources
        )
        mode = 'Ringkasan lokal' if a else 'Petikan pedoman'
        if online:
            for attempt in range(2):
                try:
                    msg = generate(q, evidence)
                    if msg.strip() == 'TIDAK_ADA':
                        return NO, 0, '', 'Bukti kurang', []
                    return msg, p, context, 'Gemini', sources
                except Exception as exc:
                    print('Gemini error:', type(exc).__name__, flush=True)
                    retryable = isinstance(exc, (urllib.error.URLError, TimeoutError))
                    if isinstance(exc, urllib.error.HTTPError):
                        retryable = exc.code in (429, 500, 502, 503, 504)
                    if not retryable or attempt == 1:
                        break
                    import time
                    time.sleep(1)
            mode += ' · Gemini tidak tersedia (fallback lokal)'
        return a or context, p, context, mode, sources
