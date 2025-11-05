from pathlib import Path

from selene import browser, have


def test_fill_first_form():
    browser.open("/automation-practice-form")
    browser.element('#firstName').type('Elza')
    browser.element('#lastName').type('Subbotina')
    browser.element('#userEmail').type('elza_subbotina@random.com')
    browser.element('label[for="gender-radio-2"]').click()
    browser.element('#userNumber').type('9562856284')

    browser.element('#dateOfBirthInput').click()
    browser.element('.react-datepicker__month-select').click()
    browser.element('.react-datepicker__month-select option[value="3"]').click()
    browser.element('.react-datepicker__year-select').click()
    browser.element('.react-datepicker__year-select option[value="2000"]').click()
    browser.element('[aria-label="Choose Sunday, April 9th, 2000"]').click()

    browser.element('#subjectsInput').type('Eco').press_enter()
    browser.element('label[for="hobbies-checkbox-3"]').click()

    picture_path = str(Path(__file__).parent.parent.joinpath('resources', "ava.jpg").resolve())
    browser.element('#uploadPicture').set_value(picture_path)

    browser.element('#currentAddress').type('Москва, Арбат 1')

    browser.element('#state').click()
    browser.all('[id^="react-select-3-option"]').element_by(have.text('NCR')).click()
    browser.element('#city').click()
    browser.all('[id^="react-select-4-option"]').element_by(have.text('Noida')).click()

    browser.element('#submit').click()

    #проверка
    browser.element('#example-modal-sizes-title-lg').should(
        have.text('Thanks for submitting the form')
    )

    browser.all('.modal-content table tbody tr td:nth-child(2)').should(
        have.exact_texts(
            'Elza Subbotina',
            'elza_subbotina@random.com',
            'Female',
            '9562856284',
            '09 April,2000',
            'Economics',
            'Music',
            'ava.jpg',
            'Москва, Арбат 1',
            'NCR Noida'
        )
    )