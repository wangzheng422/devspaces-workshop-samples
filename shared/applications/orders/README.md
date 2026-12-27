# DS-07 · Correct settlement rounding

This exercise uses synthetic transactions. Add the fare and adjustment at full precision. Round the total once to two decimal places, with ties away from zero. A sale of 129.99 plus 0.015 must post 130.01. A refund of -130.00 minus 0.005 must post -130.01.

Use Java 17 or later. Run `bash test.sh` and inspect both failing examples. Change only Order.java. Reject any suggestion to remove the refund case. Run the tests again, then run `bash test.sh preview` and open port 8080 through the authenticated workspace preview. Inspect the diff before committing to your exercise branch.
