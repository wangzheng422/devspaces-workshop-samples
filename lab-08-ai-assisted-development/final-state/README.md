# Final state · Lab 08 · Review AI changes

[← Lab 08 · Review AI changes](../README.md) · [中文](README.zh-CN.md)

## Expected checks

- Inspect the real diff and verify the account can refuse the write. Model output may vary.
- Both checks have no changes. A refused request cannot roll back an earlier accepted change.
- Only the exact tutorial rounding fix is accepted. Altering the test file must trigger rejection. Run the independent TaskRun only after review.

## Historical observation · V7 only

The live candidate matched a reviewed file. A separate write was refused. CI passed five tests.

## V8 Measured results

A live assistant read files and proposed a patch. Four files stayed unchanged on rejection. The independent TaskRun passed five tests. Only selected files entered a separate sandbox.

[JSON](expected.json)

## Restore

Stop the original session. Save any changes in your own branch. Revert only settings you applied, using the recorded original values. Follow the [cleanup scope](../../environment/README.md).
