import json
import os

from nicegui import ui

colors = ["red", "black", "green", "yellow", "blue", "purple", "magenta", "cyan"]


@ui.page('/')
def home_page():
    with ui.card().classes('w-full max-w-2xl'):
        ui.markdown(
            '**MyNiceGUI** serves as an example of how a Python program with NiceGUI can be '
            'transformed into a web application—one that can also be easily launched locally '
            'by running `python main.py`. It generates a JSON file based on the checkboxes '
            'selected by the user.'
        ).classes('text-justify')

    ui.label('Color selection').classes('text-2xl font-bold')
    ui.label('Version 0.0.0').classes('fixed bottom-0 left-0 m-2 text-sm text-gray-500')

    with ui.grid(columns='repeat(4, max-content)').classes('gap-x-4 gap-y-1'):
        color_checkboxes = {color: ui.checkbox(color) for color in colors}

    with ui.dialog() as preview_dialog, ui.card().classes('w-full max-w-2xl'):
        ui.label('JSON preview').classes('text-xl font-bold')
        json_preview = ui.code('', language='json').classes('w-full')

        def download_json():
            ui.download.content(json_preview.content, 'colors.json', 'application/json')
            preview_dialog.close()

        with ui.row().classes('w-full justify-end'):
            ui.button('Close', on_click=preview_dialog.close).props('flat')
            ui.button('Download', on_click=download_json)

    def submit():
        selected_colors = [color for color, box in color_checkboxes.items() if box.value]
        if not selected_colors:
            ui.notify('Please select at least one color', type='warning')
            return
        json_content = json.dumps({'colors': selected_colors}, ensure_ascii=False, indent=2)
        json_preview.set_content(json_content)
        preview_dialog.open()

    ui.button('Submit', on_click=submit)


IS_PRODUCTION = os.environ.get('PRODUKTION') == '1'

ui.run(
    title='Color Selection',
    host='127.0.0.1',
    port=int(os.environ.get('PORT', '3015')),
    reload=not IS_PRODUCTION,
    show=not IS_PRODUCTION,
)