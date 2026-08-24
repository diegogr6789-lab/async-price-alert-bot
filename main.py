import asyncio
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup
import requests

good_games = []

def enviar_alerta_discord():
    webhook_url = "https://discordapp.com/api/webhooks/1541466063219458278/YnNBEOOosFgPVBhm0-6F16NL70LlEnBKk_J4tXycqeIw8Wkl54bCFfkyiL5ue2GMHbdq"

    for game in good_games:
        message = (
                    f"**NEW GAME OPORTUNITY**\n\n"
                    f"**Name:** {game['title']}\n"
                    f"**Price:** {game['price']} €\n"
                    f"**Valoration:** {game['stars']}/5 stars\n"
                    f"-----------------------------------"
                )

        
        payload = {
            "content": message
        }
        
        try:
            respuesta = requests.post(webhook_url, json=payload)
            if respuesta.status_code == 204 or respuesta.status_code == 200:
                print("Success.")
            else:
                print(f"error code: {respuesta.status_code}")
                
        except Exception as e:
            print(f"API error: {e}")

async def run_real_estate_engine():
    print("Initializing Real-Estate Intelligence Engine...")

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        url = "https://sandbox.oxylabs.io/products/category/nintendo"
        print(f"Coneccting to: {url}")

        await page.goto(url)
        await page.wait_for_load_state("networkidle")

        loop = 1

        while loop <= 26:
            html = await page.content()
            sopa = BeautifulSoup(html, "html.parser")

            games = sopa.find_all(class_="product-card css-e8at8d eag3qlw10")
            print(f"Conxion sucscesful, conected to {len(games)} elemets.")
            
            for i, game in enumerate(games, 1):
                enlace = game.select_one('h4.css-7u5e79.eag3qlw7')
                titulo = enlace.text.strip() if enlace else "No disponible"

                precio_contenedor = game.select_one('div.price-wrapper.css-li4v8k.eag3qlw4')
                if precio_contenedor:
                    price_txt = precio_contenedor.text.strip()
                    price_num = price_txt.replace("€", "").replace(",", ".").strip()
                    price = float(price_num)
                else:
                    price = 0.00

                stars_container = game.select_one('div.rating.css-1lp4z4h.e15c0rei0')


                if stars_container:
                    stars_list = stars_container.select('svg.css-1cftdwf.eag3qlw6')
                    stars = len(stars_list)
                else:
                    stars = 0

                game_numb = ((loop - 1) * 32) + i
                print(f"{game_numb}. {titulo} | {price} | {stars}/5")

                if price <= 76 and stars >= 4:
                    good_games.append({
                        "title": titulo,
                        "price": price,
                        "stars": stars
                    })

            if loop != 26:
                await page.click("li.next a")

                await page.wait_for_load_state("networkidle")

                await asyncio.sleep(0.1) 

                loop += 1
                print(f"Next page {loop}/26")

            else:
                print("Ended")
                enviar_alerta_discord()
                break


if __name__ == "__main__":
    asyncio.run(run_real_estate_engine())