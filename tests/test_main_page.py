from pages.main_page import MainPage


def test_main_page_title(page, base_url):
    main = MainPage(page, base_url)
    main.open_main()

    assert "The Internet" in main.get_title()


def test_main_page_github_banner(page, base_url):
    main = MainPage(page, base_url)
    main.open_main()

    github_banner = page.get_by_alt_text("Fork me on GitHub")
    assert github_banner.is_visible(), "Баннер GitHub не виден на главной странице"


def test_main_page_links_count(page, base_url):
    main = MainPage(page, base_url)
    main.open_main()

    assert main.get_links_count() == 44
