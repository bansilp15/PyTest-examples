import pytest;

class TestBrowserPage:

    @pytest.mark.parametrize("browser", ["chrome", "safari", "edge"])
    @pytest.mark.parametrize("viewport", ["webBrowser", "mobile", "tablet"])
    def test_browser_param(self, browser, viewport):
        print(f"Browser is {browser}")
        print(f"Viewport is {viewport}")
        assert True

    @pytest.mark.parametrize("browser", [
        pytest.param("chrome"), 
        pytest.param("safari"),
        pytest.param("edge", marks=pytest.mark.skip(reason="Edge is not supported at the moment"))
    ])
    @pytest.mark.parametrize("viewport", ["webBrowser", "mobile", "tablet"])
    def test_browser_param_another(self, browser, viewport):
        print(f"Browser is {browser}")
        print(f"Viewport is {viewport}")
        assert True