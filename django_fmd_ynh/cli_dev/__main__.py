"""
Allow dev CLI to be executable through `python -m django_fmd_ynh.cli_dev`.
"""

from django_fmd_ynh.cli_dev import main


if __name__ == '__main__':
    main()
