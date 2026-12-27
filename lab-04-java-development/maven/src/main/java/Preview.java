import com.sun.net.httpserver.HttpServer;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;

public class Preview {
    public static void main(String[] args) throws Exception {
        HttpServer server = HttpServer.create(new InetSocketAddress(System.getProperty("bind", "0.0.0.0"), Integer.getInteger("port", 8080)), 0);
        server.createContext("/", request -> {
            String total = Order.settle("129.99", "0.015").toPlainString();
            String refund = Order.settle("-130", "-0.005").toPlainString();
            String content = """
                <!doctype html><html lang="en"><meta charset="utf-8"><title>Order settlement</title>
                <style>body{font:22px system-ui;margin:8vh auto;width:min(850px,90vw);color:#162e44}
                header{border-top:6px solid #c8141e;padding-top:24px;letter-spacing:.14em;font-size:16px}
                h1{font-size:44px}table{border-collapse:collapse;width:100%%}td,th{text-align:right;
                padding:20px 8px;border-bottom:1px solid #bcc6cf}td:first-child,th:first-child{text-align:left}
                strong{font-size:28px}small{color:#576979}p{margin-top:36px}</style>
                <header>FLIGHT OPERATIONS &nbsp; / &nbsp; TRAINING DATA</header>
                <h1>Order settlement</h1><table><tr><th>Transaction</th><th>Fare</th><th>Adjustment</th><th>Posted</th></tr>
                <tr><td>Sale</td><td>129.99</td><td>+0.015</td><td><strong>%s</strong></td></tr>
                <tr><td>Refund</td><td>−130.00</td><td>−0.005</td><td><strong>%s</strong></td></tr></table>
                <p><small>Exercise DS-07 · Sum first, round once to the nearest cent. Ties round away from zero.</small></p></html>
                """.formatted(total, refund);
            byte[] bytes = content.getBytes(StandardCharsets.UTF_8);
            request.getResponseHeaders().set("Content-Type", "text/html; charset=utf-8");
            request.sendResponseHeaders(200, bytes.length);
            try (var out = request.getResponseBody()) { out.write(bytes); }
        });
        server.start();
    }
}
