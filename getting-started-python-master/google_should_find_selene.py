from selene import browser, be, have


browser.open('https://google.com')
browser.element('[name="q"]').should(be.blank).type('qa.guru').press_enter()
browser.element('html').should(have.text('Об этой странице'))

#browser.element('[id="search"]').should(have.text('QA.GURU: Курсы тестировщиков'))
