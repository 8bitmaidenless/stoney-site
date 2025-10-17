import os
from pathlib import Path
from random import choice

from django.conf import settings
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Configures the current theme for Bulma CSS. May either provide a valid theme name to "--theme" or run with the "--random" flag.'

    def add_arguments(self, parser):
        theme_path = settings.BASE_DIR / 'frontend/static/css/'
        try:
            themes = os.listdir(theme_path)
            themes = [f for f in themes if f.endswith('.css')]
            themes = [t.replace('.min.css', '') for t in themes]
            themes.sort()
            self.theme_choices = themes
        except Exception as err:
            self.theme_choices = []
        parser.add_argument(
            '--theme',
            dest='theme',
            required=False,
            type=str,
            choices=self.theme_choices
        )
        parser.add_argument(
            '--random',
            dest='random',
            action='store_true'
        )

    def handle(self, *args, **options):
        is_random = options.get('random', False)
        all_themes = self.theme_choices.copy()
        theme_env = settings.BULMA_ENV_PATH
        theme_env = Path(theme_env)
        if theme_env.exists():
            with open(theme_env, 'r') as file:
                current = file.read().strip().lower()
        else:
            current = 'none'
        theme = options.get('theme', None)
        if is_random or theme is None:
            if current in all_themes:
                all_themes.remove(current)
            theme = choice(all_themes)
        if not theme:
            self.stderr.write(
                f'\n\n{"-"*48}\nERROR: Could not parse theme name from the provided arguments. Aborting.'
            )
            return False
        theme = theme.lower()
        all_themes.append(current)
        if theme not in all_themes:
            self.stderr.write(
                f'\n\n{"-"*48}\nERROR: "{theme}" is not a valid theme.'
            )
            return False
        with open(theme_env, 'w') as file:
            file.write(f'{theme}')
        self.stdout.write(
            f'\n\n{"-"*48}\nSUCCESS: Successfully configured this project to use the "{theme}" theme for Bulma CSS.'
        )