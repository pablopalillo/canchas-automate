from playwright.async_api import expect

async def page_login(browser):

    user = "1035873392"
    password = "Emilymc290"
    id_type = "Cédula de Ciudadanía"

    webpage = "https://simon.inder.gov.co"
    page = await browser.new_page()

    # wait until espera hasta que no existan conexiones con carga
    await page.goto(webpage, wait_until="networkidle")



    open_btn = page.get_by_role("button", name="Open")
    await open_btn.wait_for(state="visible", timeout=45000)
    await open_btn.click()

    await page.get_by_role("option", name=id_type, exact=False).click()

    await page.get_by_placeholder("Ejemplo: 1020304050").fill(user)
    await page.locator('input[type="password"]').fill(password)
    await page.get_by_role("button", name="INGRESAR").click()

    # espera el logeo
    await expect(page.locator('.MuiTypography-h6').first).to_be_visible(timeout=30000)
    print("¡Logueo exitoso!")