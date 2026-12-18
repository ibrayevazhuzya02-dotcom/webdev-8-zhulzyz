# HTTP талдау — TourKZ

Жоба беттеріне жіберілген HTTP сұраныстарын
Chrome DevTools → Network арқылы талдау.

| URL | Әдіс | Күй коды | Content-Type | Өлшемі | Уақыты |
|---|---|---|---|---|---|
| / | GET | 200 OK | text/html | 2.8 kB | 6 ms |
| /tours/ | GET | 200 OK | text/html | 2.7 kB | 5 ms |
| /guides/ | GET | 200 OK | text/html | 2.4 kB | 4 ms |
| /contacts/ | GET | 200 OK | text/html | 2.4 kB | 7 ms |
| /unknown-page/ | GET | 404 Not Found | text/html |  2.5 kB | 5ms |

## Қорытынды

Chrome DevTools → Network құралы арқылы
жобаның бес HTTP сұранысы талданды.

Төрт негізгі бетке жіберілген сұраныстар
200 OK статус кодын қайтарды.

Ал жоқ бетке жіберілген сұраныс
404 Not Found статус кодын қайтарды.

Жоба HTML форматында жауап береді.