# STATUS: phishingInspector

- Status: **wdrożenie** (stan na 2026-11-29)
- Ostatni commit: 2026-11-29 chore(reorg): snapshot pre-phase9 state (2026-11-29) (gałąź `store-displayname`)
- Ostatnia rozmowa Claude: 2026-11-05, rozmów: 4
- Bieżący stan pracy: `STAN.md`

## new0rder

- Docelowo: `E:\3en4all\apps\phishingInspector` (bez zmian)
- Uwagi: sklep, gałąź store-displayname

## Z dawnego STAN.md

# PhishingInspector — STAN (2026-11-05, Claude)

Plik stanu projektu. Zastępuje `E:\glowny3EN4ALL\projekty\phishingInspector_clean\packaging\HANDOFF-2026-10-20.md` (historyczny).

## START (2026-11-09)
- Kopia główna: ta (`store-displayname`, 0.3.1-beta). Testy 97 passed, MSIX 0.3.1.0 buduje się (5.11).
- `portfolio\STAN.md` (9.11): PhishingInspector publiczny w Microsoft Store (9MW1L4JPG8TD) — punkt 4 i 6 niżej mogą być nieaktualne, sprawdzić.
- Czeka na użytkownika: scalenie PR #4 (potem zamknąć #5), Supabase (projekt wstrzymany, opinie przepadają po cichu), wydanie GitHub 0.3.1.

## Która kopia jest główna
- **Główna: `D:\Projects\PhishingInspector_store`** — repo z `origin` = github.com/3en4all/PhishingInspector, gałąź robocza `store-displayname` (wersja 0.3.1-beta, MSIX 0.3.1.0), `.venv` z Pythonem 3.11.
- `E:\glowny3EN4ALL\projekty\phishingInspector_clean` — **nieaktualna**. Jej `src`+`tests` są identyczne z commitem `0e009e4` na GitHubie (0.3.0-beta); brak `origin`. Niezacommitowane pliki Codexa (`packaging\build-msix.ps1`, `store-identity.json`, `MSIX.md`) zastąpił `packaging\msix\build_msix.ps1` w kopii głównej. Do archiwizacji (decyzja użytkownika).
- `E:\glowny3EN4ALL\projekty\phishingInspector` — stary pełny folder roboczy (0.2.0, skrypty łatek). Prywatna poczta już przeniesiona do `E:\glowny3EN4ALL\zaplecze\prywatne_poczta_phishingInspector` (w projekcie została tylko syntetyczna `samples\suspicious.eml`).

## Sprawdzone 2026-11-05
- Testy: `QT_QPA_PLATFORM=offscreen .venv\Scripts\python.exe -m pytest -q` → **97 passed, 80 subtests passed**.
- Budowa od zera (PyInstaller 6.22.3 + MakeAppx 10.0.26100 z walidacją manifestu) do `build\verify\` → MSIX 0.3.1.0 OK; exe startuje. Log: `D:\Projects\_stan\phishing-budowa-20261105.log`. `dist\` nietknięty.
- `dist\PhishingInspector-0.3.1-beta-x64.msix` (21.10): Identity `3en4All.PhishingInspector`, Publisher `CN=2DDDF943-1FAB-494A-9D19-ED6BDCEE268B`, DisplayName `PhishingInspector`, wersja 0.3.1.0 — zgodne z Partner Center.
- CLI na `samples\suspicious.eml` → DANGEROUS 100/100.

## Zamknięte (z listy 20.10)
- Wykrywanie: 0.3.1 łapie 20/20 phishingów i 24/24 legalne jako SAFE na korpusie syntetycznym (`tests\corpus_more.py`); PR #2 scalony.
- LICENSE: MIT w repo (PR #1). PRIVACY.md (PL+EN).
- PR #1 scalony (zweryfikowane przez `gh`). Poczta prywatna przeniesiona.
- Rezerwacja Store: produkt 9MW1L4JPG8TD, PFN `3en4All.PhishingInspector_y9xfxpe5e9e12`. Nie używać tożsamości 3en4all (9MSN8N06QLPN).

## Otwarte — wymagają decyzji użytkownika
1. **PR #4** (`store-displayname` → `main`): DisplayName = zarezerwowana nazwa, wersja 0.3.1-beta, usunięty egg-info. MERGEABLE. Scalenie robi użytkownik.
2. **PR #5** (draft Codexa, `fix/store-manifest-display-name-20261020`): ta sama poprawka DisplayName co #4 + `prepare_store_upload.ps1` (tworzy .msixupload, domyślnie wskazuje paczkę 0.3.0) + sekcja „autor i linki” w STORE_LISTING + `ECOSYSTEM_LINKING.md`. Dubluje #4. Propozycja: zamknąć po scaleniu #4, ewentualnie przenieść tekst „O twórcy” do STORE_LISTING osobnym commitem.
3. **Supabase** (`bfvfunmbynqmmvrxueqj`, opinie z aplikacji): 5.11 domena projektu nie istnieje (NXDOMAIN) → projekt wstrzymany. Aplikacja nie zgłasza błędu, opinie przepadają po cichu („przekazana do wysyłki”). Wznowienie w panelu Supabase robi użytkownik; do rozważenia: wyłączenie opinii w wersji Store albo inny backend, bo plan darmowy pauzuje co tydzień.
4. **Partner Center**: stan zgłoszenia nieznany `[NIEPEWNE]`. Wiadomo tylko, że wersja 0.3.0.0 została już kiedyś wgrana (stąd 0.3.1). Sprawdzenie wymaga przeglądarki (zasada 33 — zgoda).
5. **Test zainstalowanej paczki**: `packaging\msix\zbuduj_msix.cmd` / `build_msix.ps1 -Test` wymaga Trybu dewelopera Windows i rejestruje aplikację (instalacja — zgoda). Błąd 0x800B010A przy dwukliku niepodpisanego .msix jest normalny; Store podpisuje paczkę sam.
6. **Wysyłka do Store** (paczka 0.3.1, listing `packaging\msix\STORE_LISTING.md`, zrzuty `store_screenshots\`) — tylko po zgodzie.
7. **Wydanie GitHub**: publiczne jest nadal v0.2.0-beta (README to opisuje zgodnie). Nowe wydanie 0.3.1 — decyzja o publikacji.

## W toku / następny krok (stop 2026-11-05 12:59)
- Przegląd zakończony; nic nie jest w toku. Następny krok: decyzja użytkownika o scaleniu PR #4 (i zamknięciu #5), potem Supabase i Partner Center.

## Drobne
- `store_screenshots\` (1,1 MB, generowane przez `tools\store_screenshots.py`) niezacommitowane.
- `dist\` zawiera też `PhishingInspector-przed-poprawkami.msix` i paczki 0.3.0 (≈220 MB łącznie) — do usunięcia tylko za zgodą.
- `build\verify\` (budowa testowa z 5.11) można usunąć.
