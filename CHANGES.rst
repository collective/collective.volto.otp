Changelog
=========


1.1.1 (unreleased)
------------------

- Load ``plone.rest``'s ``meta.zcml`` before using the ``plone:service`` directive and
  declare ``plone.rest`` and ``plone.restapi`` as dependencies. Without it, loading the
  package failed with ``Unknown directive plone:service`` unless another package had
  loaded ``plone.restapi`` first (e.g. in test layers, which disable autoinclude).
  [arybakov05]


1.1.0 (2026-11-14)
------------------

* Added Brazilian Portuguese translations.
  [wesleybl]

* Updated README file.
  [macagua]

* Added Spanish translations.
  [macagua]

1.0.1 (2024-07-10)
------------------

- Alignments.
  [folix-01]


1.0.0 (2024-06-13)
------------------

- Initial release.
  [folix-01]
