# Final Project API Automation - Airport Gap

API test automation untuk [Airport Gap](https://airportgap.com/docs) menggunakan **Pytest**, **Requests** dan **Allure Report**, dengan lapisan **API client**, **test data** terpisah dan **fixtures**.

## Endpoint yang Diuji

| No | Method | Endpoint | Auth | Positif | Negatif |
|---|---|---|---|---|---|
| 1 | GET | `/airports` | - | Halaman 1 dan 2 | Halaman di luar jangkauan, nomor halaman tidak valid |
| 2 | GET | `/airports/:id` | - | Kode IATA valid | Kode tidak ada, kode huruf kecil |
| 3 | POST | `/airports/distance` | - | Dua kode bandara valid | Parameter `to` kosong, kode tidak valid |
| 4 | POST | `/tokens` | - | Email dan password valid | Password salah, email tidak terdaftar |
| 5 | GET | `/favorites` | Token | Favorite baru muncul di list | Tanpa token, token tidak valid |
| 6 | GET | `/favorites/:id` | Token | Data favorite sesuai | Id tidak ada, tanpa token |
| 7 | POST | `/favorites` | Token | Dengan note, tanpa note | Airport duplikat, airport tidak valid, airport kosong, tanpa token |
| 8 | PATCH | `/favorites/:id` | Token | Note berubah dan tersimpan | Id tidak ada, tanpa token |
| 9 | DELETE | `/favorites/:id` | Token | Favorite terhapus | Id tidak ada, tanpa token |
| 10 | DELETE | `/favorites/clear_all` | Token | Semua favorite terhapus | Tanpa token, token tidak valid |

Total 34 test case. Data favorite yang dibuat saat test dihapus kembali setelah test selesai.

## Struktur Project

```
final_project_api/
├── api/
│   ├── base_client.py       # requests.Session, base URL, token, Allure step + lampiran response
│   ├── airports_api.py      # /airports, /airports/:id, /airports/distance
│   ├── tokens_api.py        # /tokens
│   └── favorites_api.py     # /favorites dan turunannya
├── data/                    # test data per resource
├── fixtures/api.py          # fixture client API dan favorite yang otomatis dibersihkan
├── tests/                   # test case, satu file per endpoint
├── utils/
│   ├── config.py            # base URL dan kredensial dari .env
│   └── http_method.py       # enum HTTP method
└── conftest.py              # registrasi fixtures
```

## Prasyarat

- Python 3.13
- Allure CLI (`brew install allure`)
- Akun Airport Gap ([daftar di sini](https://airportgap.com/tokens/new))

## Instalasi

```bash
git clone https://github.com/Abikayusri/final-project-nusacodes-api.git
cd final-project-nusacodes-api
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Konfigurasi

Salin `.env.example` menjadi `.env`, lalu isi dengan akun Airport Gap:

```bash
cp .env.example .env
```

| Variabel | Keterangan |
|---|---|
| `AG_EMAIL` | Email akun Airport Gap |
| `AG_PASSWORD` | Password akun Airport Gap |
| `AG_TOKEN` | Token dari halaman akun Airport Gap |

> Test `DELETE /favorites/clear_all` menghapus semua favorite di akun. Gunakan akun khusus untuk testing.

## Menjalankan Test

```bash
# semua test
pytest --alluredir=allure-results

# satu endpoint
pytest tests/test_get_airports.py --alluredir=allure-results
```

Airport Gap membatasi 100 request per menit per IP. Satu kali run memakai sekitar 60 request, jadi beri jeda sekitar satu menit sebelum menjalankan ulang.

## Allure Report

```bash
allure serve allure-results
```

Setiap request tampil sebagai step dengan response yang dilampirkan. Response `/tokens` tidak dilampirkan supaya token tidak muncul di report.
