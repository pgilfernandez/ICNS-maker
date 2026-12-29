# NOTAS

## Empaquetado con PyInstaller
### macOS
pyinstaller --onedir --windowed --icon assets/icons/design_missing_icon.icns --add-data "assets/img:assets/img/" --add-data "assets/icons:assets/icons/" --add-data "assets/tkdnd:tkdnd/" --add-data "assets/icons:assets/icons/" "ICNS maker.py"

pyinstaller "ICNS maker.spec"

Para crear un "about" de la app dentro de info.plist:
    1) lanzar pyinstaller por primera vez para crear un .spec base
    2) editarlo y reemplazar la sección "app":
            app = BUNDLE(
                coll,
                name='ICNS Maker.app',
                icon='assets/icons/design_missing_icon.icns',
                bundle_identifier='com.dolphinboy.icnsmaker',
                info_plist={
                    'CFBundleName': 'ICNS Maker',
                    'CFBundleDisplayName': 'ICNS Maker',
                    'CFBundleIdentifier': 'com.dolphinboy.icnsmaker',
                    'CFBundleVersion': '10',
                    'CFBundleShortVersionString': '1.0',
                    'CFBundleDevelopmentRegion': 'en_US',
                    'CFBundleExecutable': 'ICNS Maker',
                    'CFBundlePackageType': 'APPL',
                    'CFBundleIconFile': 'design_missing_icon.icns',
                    'NSHumanReadableCopyright': '© 2024 Pablo Gil Fernández',
                    'LSApplicationCategoryType': 'public.app-category.utilities',
                    'CFBundleInfoDictionaryVersion': '6.0',
                    'CFBundleGetInfoString': 'ICNS Maker',
                },
            )
    3) lanzar el empaquetado de la app uusando ese .spec modificado:
        pyinstaller "ICNS maker.spec"

### Windows
pyinstaller --onedir --windowed --icon v6\img/icono_v02.ico --add-data "C:\Users\Administrador\Desktop\Pablo\Imagenes carnet Rayuela\v6\img;img/” --add-data "C:\Users\Administrador\Desktop\Pablo\Imagenes carnet Rayuela\v6\fonts;fonts/” --add-data "C:\Users\Administrador\Desktop\Pablo\Imagenes carnet Rayuela\v6\assets;assets/” "C:\Users\Administrador\Desktop\Pablo\Imagenes carnet Rayuela\v6\Procesar fotos.py”