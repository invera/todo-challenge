version: "3.9"
services:
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: invera
      POSTGRES_USER: invera
      POSTGRES_PASSWORD: invera
    volumes:
      - pgdata:/var/lib/postgresql/data

  web:
    build: .
    env_file: .env
    depends_on:
      - db
    ports:
      - "8000:8000"
    command: bash -lc "./entrypoint.sh"

volumes:
  pgdata: