"""Run an explicitly requested management command on Render PostgreSQL."""
import json
import os
from pathlib import Path
import subprocess
import sys


def main(arguments=None):
    arguments = list(sys.argv[1:] if arguments is None else arguments)
    if not arguments:
        raise SystemExit('Usage: python render_manage.py <command> [arguments]')
    root = Path(__file__).resolve().parent
    environment = os.environ.copy()
    credentials_path = root / 'render-db.local.json'
    if credentials_path.is_file():
        try:
            credentials = json.loads(credentials_path.read_text(encoding='utf-8'))
        except (ValueError, OSError):
            raise SystemExit('Unable to read render-db.local.json.') from None
        if not isinstance(credentials, dict):
            raise SystemExit('Local database configuration must be a JSON object.')
    else:
        credentials = {}
    required = ('DB_HOST', 'DB_PORT', 'DB_NAME', 'DB_USER', 'DB_PASSWORD')
    for key in required:
        value = environment.get(key) or credentials.get(key)
        if not isinstance(value, str) or not value.strip():
            raise SystemExit(f'Set {key} in the environment or render-db.local.json.')
        environment[key] = value
    environment['PGSSLMODE'] = 'require'
    environment['DJANGO_SETTINGS_MODULE'] = 'student_information_system.settings'
    print('Target: configured PostgreSQL database; TLS required.', flush=True)
    result = subprocess.run(
        [sys.executable, str(root / 'student_information_system' / 'manage.py'), *arguments],
        cwd=root,
        env=environment,
    )
    raise SystemExit(result.returncode)


if __name__ == '__main__':
    main()
