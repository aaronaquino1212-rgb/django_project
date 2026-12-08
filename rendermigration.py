"""Apply committed migrations to Render only when explicitly executed."""
import sys

from render_manage import main


if __name__ == '__main__':
    main(['migrate', *sys.argv[1:]])
