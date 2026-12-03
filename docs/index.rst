Bank OCR Documentation
======================

Bank OCR is a Python 3.12 command-line implementation of the classic
Bank OCR kata: it reads pipe-and-underscore glyph records, recognizes
nine-digit account numbers, validates them with a weighted mod-11
checksum, attempts single-segment correction, and reports valid,
ambiguous (AMB), and illegible (ILL) outcomes.

.. toctree::
   :maxdepth: 2
   :caption: Overview:

   README

.. toctree::
   :maxdepth: 2
   :caption: Architecture:

   architecture/01-introduction-and-goals
   architecture/02-constraints
   architecture/03-context-and-scope
   architecture/04-solution-strategy
   architecture/05-building-block-view
   architecture/06-runtime-view
   architecture/07-deployment-view
   architecture/08-cross-cutting-concepts
   architecture/09-architecture-decisions
   architecture/10-quality-requirements
   architecture/11-risks-and-technical-debts
   architecture/12-glossary

.. toctree::
   :maxdepth: 2
   :caption: User Stories:

   user-stories/README
   user-stories/input-processing
   user-stories/digit-recognition
   user-stories/account-validation
   user-stories/correction
   user-stories/reporting

Indices and tables
==================

* :ref:`genindex`
* :ref:`search`
