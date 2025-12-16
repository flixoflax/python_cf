# python-cf

Eine einfache Python-Anwendung für SAP BTP Cloud Foundry (Basiert zum größten Teil auf [diesem](https://developers.sap.com/tutorials/btp-cf-buildpacks-python-create..html) Tutorial).

## Voraussetzungen

- Python ≥ 3.11
- [uv](https://docs.astral.sh/uv/) installiert
- [Cloud Foundry CLI](https://docs.cloudfoundry.org/cf-cli/install-go-cli.html) installiert
- SAP BTP Account (Trial oder Enterprise)

## Setup

### Lokale Entwicklung mit UV

```bash
# Virtuelle Umgebung erstellen und Abhängigkeiten installieren
uv sync

# Entwicklungsserver starten
uv run python main.py
```

Die Anwendung läuft dann auf `http://localhost:3000`.

### Development Dependencies

```bash
# Linter ausführen
uv run ruff check .

# Auto-fix
uv run ruff check --fix .
```

## Deployment zu Cloud Foundry

### 1. Requirements generieren

Cloud Foundry benötigt eine `requirements.txt`:

```bash
uv pip compile pyproject.toml -o requirements.txt --no-annotate --no-header
```

**Wichtig:** Nach jeder Änderung der Dependencies muss `requirements.txt` neu generiert werden.

### 2. Bei Cloud Foundry anmelden

```bash
cf login
```

### 3. Anwendung deployen

```bash
cf push
```

Die Anwendung wird unter der generierten Route verfügbar sein (siehe Console-Output).

## Projektstruktur

```
.
├── pyproject.toml      # UV Projekt-Konfiguration
├── requirements.txt    # Generierte Dependencies für CF (nicht bearbeiten!)
├── runtime.txt         # Python-Version für CF Buildpack
├── manifest.yml        # Cloud Foundry Deployment-Konfiguration
├── main.py           # Flask-Anwendung
└── README.md
```

## Konfiguration

### manifest.yml

Enthält die Cloud Foundry Deployment-Konfiguration:

- App-Name: `python_cf`
- Memory: 128M
- Buildpack: `python_buildpack`

### runtime.txt

Spezifiziert die Python-Version für das CF Buildpack: `python-3.11.x`

## Nützliche Befehle

```bash
# App-Status prüfen
cf app python_cf

# Logs anzeigen
cf logs python_cf --recent

# App stoppen
cf stop python_cf

# App starten
cf start python_cf

# App löschen
cf delete python_cf
```
