import flet as ft


def app (page: ft.Page):
    button = ft.Button(content="Кнопка")

    plain_text = ft.Text(value="Hello world!")
    # page.theme_mode = ft.ThemeMode.LIGHT

    def change_theme(e):
        if page.theme_mode == ft.ThemeMode.DARK:
            page.theme_mode = ft.ThemeMode.LIGHT
        else:
            page.theme_mode = ft.ThemeMode.DARK
    icon_button = ft.IconButton(icon=ft.Icons.SMART_BUTTON, on_click=change_theme)

    def change(e):
        txt = user_input.value.strip()
        user_input.value = ""

        if txt:
            plain_text.color = None
            plain_text.value = f"Hello {user_input.value}"
        else:
            plain_text.value = "Введите правильно имя!"
            plain_text.color = ft.Colors.RED
    button.content = "Другая кнопка"
    button.color = ft.Colors.GREEN_900
    btn = ft.TextButton("Отправить", on_click=change)
    
    user_input = ft.TextField(label ="Enter name", on_submit=change)
    

    page.add(button,btn,user_input,plain_text,icon_button)

ft.run(app)