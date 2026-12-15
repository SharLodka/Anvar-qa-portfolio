import os
from playwright.sync_api import Page, expect

HTML_FILENAME = "1.1 mob.html"
FILE_PATH = f"file://{os.path.abspath(HTML_FILENAME)}"

def test_navigation_tabs(page: Page):
    """Тест 1: Проверка переключения всех основных вкладок системы"""
    page.goto(FILE_PATH)

    tabs = ["Касса", "Чеки", "Выручка", "Товары", "Склад", "Разделка", "Калькулятор"]
    for tab_name in tabs:
        tab = page.get_by_role("tab", name=tab_name)
        expect(tab).to_be_visible()
        tab.click()
        expect(tab).to_have_attribute("aria-selected", "true")

def test_add_product_and_make_sale(page: Page):
    """Тест 2 (E2E): Добавление товара -> Ввод веса на весах -> Пробитие чека -> Проверка в Чеках"""
    page.goto(FILE_PATH)

    # 1. Переходим на вкладку «Товары» и открываем форму «+ Товар»
    page.get_by_role("tab", name="Товары").click()
    page.get_by_role("button", name="+ Товар").click()

    # Заполняем поля формы «Новый товар»
    page.get_by_placeholder("Например, Молоко 3,2% 1 л").fill("Говядина фермерская")
    page.get_by_label("ЦЕНА ПРОДАЖИ").fill("650")
    page.locator("#edCost").fill("450")
    page.get_by_label("НАЧАЛЬНЫЙ ОСТАТОК").fill("10")

    # Нажимаем зелёную кнопку «Добавить товар»
    page.get_by_role("button", name="Добавить товар").click()

    # 2. Возвращаемся на вкладку «Касса» и открываем категорию «Курица»
    page.get_by_role("tab", name="Касса").click()
    page.locator("#catGrid").get_by_text("Курица").click()

    # Кликаем по карточке добавленного товара внутри категории
    page.locator(".pbtn", has_text="Говядина фермерская").click()

    # В окне ввода веса нажимаем цифру «1» (1 кг) и «Добавить в чек»
    page.get_by_role("button", name="1", exact=True).click()
    page.get_by_role("button", name="Добавить в чек").click()

    # Закрываем окно категории кнопкой «Готово...»
    page.get_by_role("button", name="Готово").click()

    # Выбираем способ оплаты «Карта» и пробиваем чек
    page.get_by_text("Карта", exact=True).click()
    page.get_by_role("button", name="Пробить чек").click()

    # 3. Переходим во вкладку «Чеки» и проверяем, что продажа зафиксирована
    page.get_by_role("tab", name="Чеки").click()
    expect(page.get_by_text("Говядина фермерская").first).to_be_visible()
    expect(page.get_by_text("650").first).to_be_visible()

def test_butchering_tab_controls(page: Page):
    """Тест 3: Проверка интерфейса вкладки «Разделка»"""
    page.goto(FILE_PATH)

    page.get_by_role("tab", name="Разделка").click()
    expect(page.get_by_text("Поступление полутуши")).to_be_visible()
    expect(page.get_by_role("button", name="Провести разделку")).to_be_visible()

    cost_equal_btn = page.get_by_text("Затраты поровну на кг")
    cost_share_btn = page.get_by_text("Затраты по доле выручки")
    expect(cost_equal_btn).to_be_visible()
    cost_share_btn.click()
