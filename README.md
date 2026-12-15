# Worship Team DB

This is the readme for Worship Team DB

## Getting it working

### Requirements

- MariaDB or MySQL server, running locally
- An account that can create databases and users (for example `root`)

### Build the database

The SQL files in `db/` are numbered and must run in order. `00` drops and
recreates the `worship_team` database, so running everything again always
gives you a clean copy with fresh sample data.

| File                         | What it does                                      |
| ---------------------------- | ------------------------------------------------- |
| `00-clean-db.sql`            | Drops and recreates the `worship_team` database   |
| `01-core-tables.sql`         | `Member`, `Team_Role`                             |
| `02-service-song-artist.sql` | `Service`, `Song`, `Artist`                       |
| `03-setlist-rehearsal.sql`   | `Setlist`, `Rehearsal`                            |
| `04-small-link-tables.sql`   | `Member_Instruments`, `Song_Themes`, `Written_By` |
| `05-relationships.sql`       | `Attends`, `Contains`                             |
| `06-serves-as.sql`           | `Serves_As`, `Service_Confirmation`               |
| `07-app-user.sql`            | Creates the limited `worship_app` user            |
| `08-sample-data.sql`         | Fills every table with sample data                |

From the project folder, run them all in order:

```bash
for f in db/0*.sql; do
  echo "Running $f"
  sudo mariadb < "$f" || break
done
```

If you use MySQL, replace `sudo mariadb` with `mysql -u root -p`.

### Check that it worked

```bash
sudo mariadb worship_team -e "SHOW TABLES; SELECT COUNT(*) FROM Song;"
```

You should see 14 tables and 8 songs.

### App user

`07-app-user.sql` creates `worship_app@localhost` with only
`SELECT`, `INSERT`, `UPDATE` and `DELETE` on `worship_team`. Its password
is `TEMPORARY`. Change it before using this anywhere real:

```sql
ALTER USER 'worship_app'@'localhost' IDENTIFIED BY 'a-new-password';
```

### Resetting

To start over, run the loop above again. Any data you added by hand will be
lost, because `00` drops the whole database.

## Getting it working

### Requirements

- MariaDB or MySQL server, running locally
- An account that can create databases and users (for example `root`)

### Build the database

The SQL files in `db/` are numbered and must run in order. `00` drops and
recreates the `worship_team` database, so running everything again always
gives you a clean copy with fresh sample data.

| File                         | What it does                                      |
| ---------------------------- | ------------------------------------------------- |
| `00-clean-db.sql`            | Drops and recreates the `worship_team` database   |
| `01-core-tables.sql`         | `Member`, `Team_Role`                             |
| `02-service-song-artist.sql` | `Service`, `Song`, `Artist`                       |
| `03-setlist-rehearsal.sql`   | `Setlist`, `Rehearsal`                            |
| `04-small-link-tables.sql`   | `Member_Instruments`, `Song_Themes`, `Written_By` |
| `05-relationships.sql`       | `Attends`, `Contains`                             |
| `06-serves-as.sql`           | `Serves_As`, `Service_Confirmation`               |
| `07-app-user.sql`            | Creates the limited `worship_app` user            |
| `08-sample-data.sql`         | Fills every table with sample data                |

From the project folder, run them all in order:

```bash
for f in db/0*.sql; do
  echo "Running $f"
  sudo mariadb < "$f" || break
done
```

If you use MySQL, replace `sudo mariadb` with `mysql -u root -p`.

### Check that it worked

```bash
sudo mariadb worship_team -e "SHOW TABLES; SELECT COUNT(*) FROM Song;"
```

You should see 14 tables and 8 songs.

### App user

`07-app-user.sql` creates `worship_app@localhost` with only
`SELECT`, `INSERT`, `UPDATE` and `DELETE` on `worship_team`. Its password
is `TEMPORARY`. Change it before using this anywhere real:

```sql
ALTER USER 'worship_app'@'localhost' IDENTIFIED BY 'a-new-password';
```

### Resetting

To start over, run the loop above again. Any data you added by hand will be
lost, because `00` drops the whole database.

To install necessary packages for python cli
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```