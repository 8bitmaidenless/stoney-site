# import os
# import subprocess
# from pathlib import Path

# from django.conf import settings
# from django.core.management.base import BaseCommand


# class Command(BaseCommand):
#     help = '''
# Runs the SASS preprocessor'''

#     def add_arguments(self, parser):
#         parent_dir = settings.BASE_DIR.absolute().parent
#         theme_dir = parent_dir / 'themes'
#         try:
#             theme_list = os.listdir(theme_dir)
#             theme_paths = [theme_dir / theme for theme in theme_list]
#             theme_list = [t.stem for t in theme_paths if t.is_dir()]
#             theme_list.sort()
#             self.theme_choices = theme_list
#             self.theme_dir = theme_dir
#         except:
#             self.theme_choices = []
#             self.theme_dir = None
#         parser.add_argument(
#             '--theme',
#             dest='theme',
#             required=False,
#             type=str,
#             choices=self.theme_choices
#         )
#         parser.add_argument(
#             '--missing',
#             dest='missing',
#             action='store_true'
#         )
#         parser.add_argument(
#             '--make-all',
#             dest='make_all',
#             action='store_true'
#         )

#     def handle(self, *args, **options):
#         theme = options.get('theme', None)
#         missing = options.get('missing', False)
#         make_all = options.get('make_all', False)
#         targets = []
#         if not (make_all or missing):
#             if not theme:
#                 self.stderr.write(
#                     f'Missing arguments. Must provide "--theme", "--missing", or "--make-all"'
#                 )
#                 return False
#             targets.append(theme)
#             css_files = os.listdir(self.theme_dir)
#             css_files = [c.replace('.min.css', '') for c in css_files]
#             if theme in css_files:
#                 existing = 1
#         else:
#             existing = 0
#             if missing:
#                 targets = self.theme_choices.copy()
#                 css_files = os.listdir(self.theme_dir)
#                 css_files = [c.replace('.min.css', '') for c in css_files]
#                 for css in css_files:
#                     if css in targets:
#                         targets.remove(css)
#                         existing += 1
#             else:
#                 targets = self.theme_choices.copy()
#                 existing = len(os.listdir(self.theme_dir))
#         self.stdout.write(
#             f'\nReady to run the SASS tool on {len(targets)} targets.'
#         )

#         targets = [
#             self.theme_dir / target
#             for target in targets
#         ]
#         targets = [target for target in targets if target.is_dir()]
#         failures = 0
#         finished = []
#         for t in targets:
#             self.stdout.write(f'\n\n{"-"*70}\n')
#             scss_path = t / 'theme.scss'
#             if not scss_path.exists():
#                 self.stderr.write(
#                     f'\n\nERROR: Theme "{t}" is missing required "theme.scss" file. Skipping.'
#                 )
#                 failures += 1
#                 continue
#             out_path = settings.BASE_DIR / 'frontend/static/css'
#             if not out_path.is_dir():
#                 self.stderr.write(
#                     f'\n\nERROR: Missing the required destination folder: "{out_path.as_posix()}"'
#                 )
#                 return False
#             out_file = f'{t.stem}.min.css'
#             out_path = out_path / out_file
#             command = f'sass --no-source-map --style=compressed {scss_path.as_posix()} {out_path.as_posix()}'
#             try:
#                 subprocess.call(
#                     command,
#                     shell=True,
#                     stderr=subprocess.STDOUT,
#                     cwd=Path('.').absolute().parent
#                 )
#             except Exception as err:
#                 self.stderr.write(
#                     f'\n\nERROR: Encountered error processing theme "{t}". Skipping.\nERROR: {err}'
#                 )
#                 failures += 1
#                 continue
#             css_path = Path(f'frontend/static/css/{t.stem}.min.css')
#             if not css_path.exists():
#                 self.stderr.write(
#                     f'\n\nERROR: CSS generation failed for theme "{t}". Skipping'
#                 )
#                 failures += 1
#                 continue
#             finished.append

import os
import subprocess
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = '''
Runs the SSASS preprocessor on any specified (or all) of the detected SASS configurations located in the
"themes" folder. The generated (and minified) CSS resource for each processed SASS theme will be written to the
"frontend/static/css/" directory, named according to the name of the folder containing its SASS resources.
Use the "--theme" arg to specify a specific SASS target to process, "--make-all" will run SASS on every configuration 
found in the "themes" folder. Finally, you may also use the "--missing" flag instead to run SASS on **any** theme that does not
appear to already have a CSS resource already.'''

    def add_arguments(self, parser):
        parent_dir = settings.BASE_DIR.absolute().parent
        theme_dir = parent_dir / 'themes'
        try:
            theme_list = os.listdir(theme_dir)
            theme_paths = [theme_dir / theme for theme in theme_list]
            theme_list = [t.stem for t in theme_paths if t.is_dir()]
            theme_list.sort()
            self.theme_choices = theme_list
            self.theme_dir = theme_dir
        except:
            self.theme_choices = []
            self.theme_dir = None
        parser.add_argument(
            '--theme',
            dest='theme',
            required=False,
            type=str,
            choices=self.theme_choices
        )
        parser.add_argument(
            '--missing',
            dest='missing',
            action='store_true'
        )
        parser.add_argument(
            '--make-all',
            dest='make_all',
            action='store_true'
        )

    def handle(self, *args, **options):
        theme = options.get('theme', None)
        missing = options.get('missing', False)
        make_all = options.get('make_all', False)
        targets = []
        if not (make_all or missing):
            if not theme:
                self.stderr.write(
                    f'\n\n{"-"*48}\nERROR: Missing required arguments. Please provide a "--theme" or the flags: "--missing"/"--make-all".'
                )
                return False
            targets.append(theme)
            css_files = os.listdir(self.theme_dir)
            css_files = [css.replace('.min.css', '') for css in css_files]
            if theme in css_files:
                existing = 1
        else:
            existing = 0
            if missing:
                targets = self.theme_choices
                css_files = os.listdir(self.theme_dir)
                css_files = [css.replace('.min.css', '') for css in css_files]
                for css in css_files:
                    if css in targets:
                        targets.remove(css)
                        existing += 1
            else:
                targets = self.theme_choices
                existing = len(os.listdir(self.theme_dir))
        self.stdout.write(
            f'\n\n{"-"*48}\nINFO: Ready to run SASS on {len(targets)} theme configs.\n{existing} themes are already located in the static location.'
        )
        targets = [
            self.theme_dir / target
            for target in targets
        ]
        targets = [target for target in targets if target.is_dir()]
        failures = 0
        finished = []
        for target in targets:
            self.stdout.write(f'{"-"*48}\n\n')
            scss_path = target / 'theme.scss'
            if not scss_path.exists():
                self.stderr.write(
                    f'\n\n{"-"*48}\nERROR: The "theme.scss" file cannot be found for target theme: "{target.stem}". Please make sure all of your '
                    'SASS configurations are properly configured and try again. Skipping.'
                )
                failures += 1
                continue
            out_path = settings.BASE_DIR / 'frontend/static/css'
            if not out_path.is_dir():
                self.stderr.write(
                    f'\n\n{"-"*48}\nERROR: Cannot locate "frontend" folder! Aborting!'
                )
                return False
            outfile = f'{target.stem}.min.css'
            out_path = out_path / outfile
            command = f'sass --no-source-map --style=compressed {scss_path.as_posix()} {out_path.as_posix()}'
            try:
                subprocess.call(
                    command,
                    shell=True,
                    stderr=subprocess.STDOUT,
                    cwd=Path('.').absolute().parent
                )
            except Exception as err:
                self.stderr.write(
                    f'\n\n{"-"*48}\nERROR: The following error ocurred during operation:\n{err}\nWARNING: Skipping'
                )
                failures += 1
                continue
            css_path = Path(f'frontend/static/css/{target.stem}.min.css')
            try:
                assert css_path.exists()
            except AssertionError:
                self.stderr.write(f'\n\n{"-"*48}\nERROR: Operation failed for unknown reason for "{target.stem}". Skipping.')
                failures += 1
                continue
            finished.append(target)
        self.stdout.write(
            f'\n\n{"-"*48}\nSUCCESS: Finished processing {len(finished)} themes into ready-to-use CSS resources. Set the theme with the "set_theme" command.'
        )
        return True
    