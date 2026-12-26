<div align="center">
    <h1 align="center">collective.volto.otp</h1>
</div>
<div align="center">

[![PyPI](https://img.shields.io/pypi/v/collective.volto.otp)](https://pypi.org/project/collective.volto.otp/)
[![PyPI - Python Version](https://img.shields.io/pypi/pyversions/collective.volto.otp)](https://pypi.org/project/collective.volto.otp/)
[![PyPI - Wheel](https://img.shields.io/pypi/wheel/collective.volto.otp)](https://pypi.org/project/collective.volto.otp/)
[![PyPI - License](https://img.shields.io/pypi/l/collective.volto.otp)](https://pypi.org/project/collective.volto.otp/)
[![PyPI - Status](https://img.shields.io/pypi/status/collective.volto.otp)](https://pypi.org/project/collective.volto.otp/)


[![PyPI - Plone Versions](https://img.shields.io/pypi/frameworkversions/plone/collective.volto.otp)](https://pypi.org/project/collective.volto.otp/)

[![CI](https://github.com/collective/collective.volto.otp/actions/workflows/main.yml/badge.svg)](https://github.com/collective/collective.volto.otp/actions/workflows/main.yml)
![Code Style](https://img.shields.io/badge/Code%20Style-Black-000000)

[![GitHub contributors](https://img.shields.io/github/contributors/collective/collective.volto.otp)](https://github.com/collective/collective.volto.otp)
[![GitHub Repo stars](https://img.shields.io/github/stars/collective/collective.volto.otp?style=social)](https://github.com/collective/collective.volto.otp)

</div>

OTP validator for emails

## Features

-   Email validation by OTP: a one-time password (OTP) is sent to the given email address, and the address is only accepted once the code is validated.

## REST API

### `@validate-email-address`

Send a message to the passed email with an OTP code to verify the address.
Returns HTTP 204 in case of success or HTTP 400 in case the email is badly composed.

```shell
curl -i -X POST http://localhost:8080/Plone/my-form/@validate-email-address \
    --data-raw '{"email": "email@email.com", "uid": "ffffffff"}' \
    -H 'Accept: application/json' \
    -H 'Content-Type: application/json'
```

Parameters:

-   `email`: email address.
-   `uid`: uid related to the email field.

### `@validate-email-token`

Validate the OTP code received by the user via email.
Returns HTTP 204 in case of success or HTTP 400 in case of failure.

```shell
curl -i -X POST http://localhost:8080/Plone/my-form/@validate-email-token \
    --data-raw '{"email": "email@email.com", "uid": "ffffffff", "otp": "blahblahblah"}' \
    -H 'Accept: application/json' \
    -H 'Content-Type: application/json'
```

Parameters:

-   `email`: email address.
-   `uid`: uid used to generate the OTP.
-   `otp`: OTP code.

## Translations

This product has been translated into:

-   English
-   Italian
-   Spanish
-   Brazilian Portuguese

## Installation

Install collective.volto.otp with `pip`:

```shell
pip install collective.volto.otp
```

And to create the Plone site:

```shell
make create-site
```

## Contribute

- [Issue tracker](https://github.com/collective/collective.volto.otp/issues)
- [Source code](https://github.com/collective/collective.volto.otp/)

### Prerequisites ✅

-   An [operating system](https://6.docs.plone.org/install/create-project-cookieplone.html#prerequisites-for-installation) that runs all the requirements mentioned.
-   [uv](https://6.docs.plone.org/install/create-project-cookieplone.html#uv)
-   [Make](https://6.docs.plone.org/install/create-project-cookieplone.html#make)
-   [Git](https://6.docs.plone.org/install/create-project-cookieplone.html#git)
-   [Docker](https://docs.docker.com/get-started/get-docker/) (optional)

### Installation 🔧

1.  Clone this repository, then change your working directory.

    ```shell
    git clone git@github.com:collective/collective.volto.otp.git
    cd collective.volto.otp
    ```

2.  Install this code base.

    ```shell
    make install
    ```

3.  Run the tests.

    ```shell
    make test
    ```


### Add features using `plonecli` or `bobtemplates.plone`

This package provides markers as strings (`<!-- extra stuff goes here -->`) that are compatible with [`plonecli`](https://github.com/plone/plonecli) and [`bobtemplates.plone`](https://github.com/plone/bobtemplates.plone).
These markers act as hooks to add all kinds of subtemplates, including behaviors, control panels, upgrade steps, or other subtemplates from `plonecli`.

To run `plonecli` with configuration to target this package, run the following command.

```shell
make add <template_name>
```

For example, you can add a content type to your package with the following command.

```shell
make add content_type
```

You can add a behavior with the following command.

```shell
make add behavior
```

```{seealso}
You can check the list of available subtemplates in the [`bobtemplates.plone` `README.md` file](https://github.com/plone/bobtemplates.plone/?tab=readme-ov-file#provided-subtemplates).
See also the documentation of [Mockup and Patternslib](https://6.docs.plone.org/classic-ui/mockup.html) for how to build the UI toolkit for Classic UI.
```

## Support

If you are having issues, please let us know by opening an issue in the [issue tracker](https://github.com/collective/collective.volto.otp/issues).

## License

The project is licensed under [GPLv2](LICENSE.md).

## Credits and acknowledgements 🙏

This product was originally developed by RedTurtle.
A special thanks to all [contributors](CONTRIBUTORS.md) and supporters!

Generated using [Cookieplone (2.0.3)](https://github.com/plone/cookieplone) and [cookieplone-templates (0e897c2)](https://github.com/plone/cookieplone-templates/commit/0e897c2464c61f043d61580111e11877cdfb4af8) on 2026-12-25 10:51:05.735666. A special thanks to all contributors and supporters!
