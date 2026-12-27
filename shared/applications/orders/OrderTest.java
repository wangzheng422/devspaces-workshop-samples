public class OrderTest {
    public static void main(String[] args) {
        String[][] examples = {
            {"129.99", "0.015", "130.01"},
            {"89.99", "0.014", "90.00"},
            {"-130", "-0.005", "-130.01"},
            {"0.005", "0.005", "0.01"},
            {"11.000", "0", "11.00"}
        };
        int failures = 0;
        for (String[] row : examples) {
            String got = Order.settle(row[0], row[1]).toPlainString();
            boolean ok = got.equals(row[2]);
            System.out.printf("%s  %s + %s   expected %s   actual %s%n",
                              ok ? "PASS" : "FAIL", row[0], row[1], row[2], got);
            if (!ok) failures++;
        }
        if (failures != 0) throw new AssertionError(failures + " settlement errors");
    }
}
