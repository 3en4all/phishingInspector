# STATUS: phishingInspector

## Teraz
Stan: wstrzymane od 2026-11-05 (AG, 2026-11-30)
Na czym stanęło: Kopia główna (`store-displayname`, wersja `0.3.1-beta`, MSIX `0.3.1.0`, 97 testów OK, `e3d01a5`) jest zsynchronizowana z `origin`; aplikacja ma rezerwację Store `9MW1L4JPG8TD`, a na decyzję czekają scalenie PR #4 (i zamknięcie #5), wstrzymany projekt Supabase oraz wydanie GitHub `0.3.1`.
Następny krok: Zdecydować o scaleniu PR #4 (zamknięciu #5), stanie opinii w Supabase (włączenie albo wyłączenie funkcji) oraz ewentualnej aktualizacji `0.3.1` w Partner Center i na GitHubie.
Otwarte: brak

- Status: **wdrożenie** (stan na 2026-11-30)
- Ostatni commit: 2026-11-30 `e3d01a5` chore(reorg): S6/S7 merge STAN.md into STATUS.md `[new0rder antigravity]` (gałąź `store-displayname`)
- Ostatnia rozmowa Claude: 2026-11-05, rozmów: 4
- Bieżący stan pracy: ten plik (`STATUS.md`)

## new0rder

- Docelowo: `E:\3en4all\apps\phishingInspector` (bez zmian)
- Uwagi: sklep, gałąź store-displayname

## Decyzje, granice i uruchomienie

- **Store i tożsamość:** produkt `9MW1L4JPG8TD`, PFN `3en4All.PhishingInspector_y9xfxpe5e9e12`, Identity `3en4All.PhishingInspector`, DisplayName `PhishingInspector` (nie używać tożsamości `9MSN8N06QLPN`).
- **Testy i CLI:** `QT_QPA_PLATFORM=offscreen .venv\Scripts\python.exe -m pytest -q` (97 passed) oraz test CLI na syntetycznym `samples\suspicious.eml` (prywatna poczta przeniesiona poza repo).
- **Budowanie MSIX:** `packaging\msix\build_msix.ps1` / `zbuduj_msix.cmd` (PyInstaller + MakeAppx); testowa instalacja wymaga Trybu dewelopera Windows i zgody użytkownika.
- **Znany problem:** darmowy plan Supabase (`bfvfunmbynqmmvrxueqj`) jest wstrzymany, przez co opinie z aplikacji przepadają bez komunikatu błędu.
