import java.math.BigDecimal;
import java.math.RoundingMode;

public final class Order {
    public static BigDecimal settle(String fare, String adjustment) {
        BigDecimal gross = new BigDecimal(fare).add(new BigDecimal(adjustment));
        return gross.setScale(2, RoundingMode.DOWN);
    }
}
