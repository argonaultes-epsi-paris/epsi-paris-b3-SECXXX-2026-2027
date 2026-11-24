# Exemple injection SQL

```java
String query = "SELECT * FROM accounts WHERE custID='' OR 'toto' = 'toto'";
```

Pour tester, quelques commandes pour créer une instance postgres

```bash
docker run --rm -d -e POSTGRES_PASSWORD=password postgres:latest
docker exec -it 0 psql -h localhost -U postgres
```

En SQL

```sql
create database test_injection;
create table accounts (custId serial primary key, username text);
insert into accounts (username) values ('user1'),('user2'),('gael');
```

Illustration de l'injection

```sql
select * from accounts where custid = 0 or 'toto'='toto';
```