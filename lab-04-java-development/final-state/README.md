# Final state · Lab 04 · Fix the one-cent error

[← Lab 04 · Fix the one-cent error](../README.md) · [中文](README.zh-CN.md)

## Expected checks

- Two failures are expected. The first sale and third refund each differ by a cent.
- All five pass. Posted values are 130.01 and -130.01. Leave the tests unchanged. Stop the server with Ctrl+C.
- JUnit reports five cases, two failures before the edit and none after it.

## Historical observation · V7 only

Five tests passed after the change. Sale 130.01, refund −130.01.

## V8 Measured results

Java and Maven both went from two failures to five passes. The browser displayed 130.01 and −130.01.

[JSON](expected.json)

## Restore

Stop the original session. Save any changes in your own branch. Revert only settings you applied, using the recorded original values. Follow the [cleanup scope](../../environment/README.md).
