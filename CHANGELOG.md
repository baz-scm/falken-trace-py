# Changelog

## [0.3.1](https://github.com/baz-scm/falken-trace-py/compare/v0.3.0...v0.3.1) (2026-12-16)


### 🐛 Bug Fixes

* **utils:** require directory boundary in normalize_path prefix strip ([#102](https://github.com/baz-scm/falken-trace-py/issues/102)) ([35e3b28](https://github.com/baz-scm/falken-trace-py/commit/35e3b28182f768592e9a9cd3772600b1e808daa4))

## [0.3.0](https://github.com/baz-scm/falken-trace-py/compare/v0.2.2...v0.3.0) (2025-12-05)


### ⚠ BREAKING CHANGES

* drop Python 3.9 support ([#69](https://github.com/baz-scm/falken-trace-py/issues/69))

### ✨ New Features

* support ddtrace v4 ([#70](https://github.com/baz-scm/falken-trace-py/issues/70)) ([0e887bc](https://github.com/baz-scm/falken-trace-py/commit/0e887bc98073165a42f8f297d233c90b080884e5))
* support Python 3.14 ([#65](https://github.com/baz-scm/falken-trace-py/issues/65)) ([8b739e9](https://github.com/baz-scm/falken-trace-py/commit/8b739e977a639ce66ccc92be7c781d1be43e4e75))


### 🔄 Refactoring

* drop Python 3.9 support ([#69](https://github.com/baz-scm/falken-trace-py/issues/69)) ([003c55e](https://github.com/baz-scm/falken-trace-py/commit/003c55e20627716aba3972f439f7d11e9c50ee0e))

## [0.2.2](https://github.com/baz-scm/falken-trace-py/compare/v0.2.1...v0.2.2) (2025-06-24)


### ✨ New Features

* add API path cache ([#55](https://github.com/baz-scm/falken-trace-py/issues/55)) ([75a19a8](https://github.com/baz-scm/falken-trace-py/commit/75a19a841ed27856639278625bdc4799cc31fbff))

## [0.2.1](https://github.com/baz-scm/falken-trace-py/compare/v0.2.0...v0.2.1) (2025-03-11)


### ✨ New Features

* support ddtrace v3 ([#45](https://github.com/baz-scm/falken-trace-py/issues/45)) ([07696f9](https://github.com/baz-scm/falken-trace-py/commit/07696f929748026b68de7404613e481d8bde2270))

## [0.2.0](https://github.com/baz-scm/falken-trace-py/compare/v0.1.2...v0.2.0) (2025-02-23)


### ⚠ BREAKING CHANGES

* drop Python 3.8 support ([#43](https://github.com/baz-scm/falken-trace-py/issues/43))

### 🔄 Refactoring

* drop Python 3.8 support ([#43](https://github.com/baz-scm/falken-trace-py/issues/43)) ([51d22ed](https://github.com/baz-scm/falken-trace-py/commit/51d22edda4766f270d42dd0e8bd46fb5b12e80fc))

## [0.1.2](https://github.com/baz-scm/falken-trace-py/compare/v0.1.1...v0.1.2) (2025-02-18)


### 🐛 Bug Fixes

* only patch FastAPI when it is used ([#27](https://github.com/baz-scm/falken-trace-py/issues/27)) ([0fddf7d](https://github.com/baz-scm/falken-trace-py/commit/0fddf7da7832bfa55626949a4cb09868c6471e43))


### ✨ New Features

* add FastAPI entrypoint parameters to span ([#17](https://github.com/baz-scm/falken-trace-py/issues/17)) ([b70863c](https://github.com/baz-scm/falken-trace-py/commit/b70863c67650d8346986a646a223795bc4bd65a8))


### 📚 Documentation

* Readme upgrade https://baz-scm.atlassian.net/browse/CR-763 ([#38](https://github.com/baz-scm/falken-trace-py/issues/38)) ([37e6d1e](https://github.com/baz-scm/falken-trace-py/commit/37e6d1e401be46995355ba2b32e2fc880579ecfe))


### 🚀 Performance

* improve frame info extraction ([#42](https://github.com/baz-scm/falken-trace-py/issues/42)) ([b5bc8d9](https://github.com/baz-scm/falken-trace-py/commit/b5bc8d92af963d66f9f31aae93bfb8bd5ccd682e))

## [0.1.1](https://github.com/baz-scm/falken-trace-py/compare/v0.1.0...v0.1.1) (2024-08-19)


### ✨ New Features

* add code metadata to FastAPI entrypoints ([#15](https://github.com/baz-scm/falken-trace-py/issues/15)) ([89c88f4](https://github.com/baz-scm/falken-trace-py/commit/89c88f4e17f719d8ea9a3c7de5089215c863b558))
* improve support for DD decorator ([#13](https://github.com/baz-scm/falken-trace-py/issues/13)) ([f16106a](https://github.com/baz-scm/falken-trace-py/commit/f16106af6eb2ea35e55823aeb48b4a9f1c18ba1a))

## [0.1.0](https://github.com/baz-scm/falken-trace-py/compare/v0.0.9...v0.1.0) (2024-08-07)


### ⚠ BREAKING CHANGES

* fix pypi release and revert previous release attempt ([#9](https://github.com/baz-scm/falken-trace-py/issues/9))

### 🐛 Bug Fixes

* fix pypi release and revert previous release attempt ([#9](https://github.com/baz-scm/falken-trace-py/issues/9)) ([9969d78](https://github.com/baz-scm/falken-trace-py/commit/9969d783359c42c0d40bcda0734df5eb9f8b2e3e))

### 📚 Documentation

* add example ([#7](https://github.com/baz-scm/falken-trace-py/issues/7)) ([976d72e](https://github.com/baz-scm/falken-trace-py/commit/976d72e79faad57c843f218551fd60d7a69797fc))
