from collective.volto.otp import PACKAGE_NAME


class TestSetupInstall:
    def test_addon_installed(self, installer):
        """Test if collective.volto.otp is installed."""
        assert installer.is_product_installed(PACKAGE_NAME) is True

    def test_browserlayer(self, browser_layers):
        """Test that ICollectiveVoltoOtpLayer is registered."""
        from collective.volto.otp.interfaces import ICollectiveVoltoOtpLayer

        assert ICollectiveVoltoOtpLayer in browser_layers

    def test_latest_version(self, profile_last_version):
        """Test latest version of default profile."""
        assert profile_last_version(f"{PACKAGE_NAME}:default") == "1000"
