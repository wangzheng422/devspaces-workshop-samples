import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvFileSource;
import static org.junit.jupiter.api.Assertions.assertEquals;
class SettlementTest {
    @ParameterizedTest
    @CsvFileSource(resources="/cases.csv")
    void settle(String fare, String adjustment, String posted) {
        assertEquals(posted, Order.settle(fare, adjustment).toPlainString());
    }
}
