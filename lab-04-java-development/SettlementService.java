import com.sun.net.httpserver.HttpServer;
import java.io.IOException;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Map;
import java.util.stream.Collectors;

public class SettlementService {
    record Transaction(String id, String fare, String adjustment) {
        String json() {
            return "{\"order\":\"%s\",\"posted\":%s}".formatted(id, Order.settle(fare, adjustment).toPlainString());
        }
    }

    static Map<String, Transaction> load(Path store) throws IOException {
        try (var lines = Files.lines(store)) {
            return lines.map(line -> {
                String[] f = line.split(",", -1);
                if (f.length != 3 || !f[0].matches("[A-Z0-9-]{1,24}"))
                    throw new IllegalArgumentException("Invalid transaction");
                return new Transaction(f[0], f[1], f[2]);
            }).collect(Collectors.toUnmodifiableMap(Transaction::id, t -> t));
        }
    }

    public static void main(String[] args) throws IOException {
        var rows = load(Path.of(args[0]));
        var server = HttpServer.create(new InetSocketAddress("127.0.0.1", Integer.parseInt(args[1])), 8);
        server.createContext("/orders/", request -> {
            var row = rows.get(request.getRequestURI().getPath().substring("/orders/".length()));
            int code = !request.getRequestMethod().equals("GET") ? 405 : row == null ? 404 : 200;
            byte[] bytes = (code == 200 ? row.json() : "{\"error\":" + code + "}").getBytes(StandardCharsets.UTF_8);
            request.getResponseHeaders().set("Content-Type","application/json");
            request.sendResponseHeaders(code, bytes.length);
            try (var out = request.getResponseBody()) { out.write(bytes); }
        });
        server.start();
        System.out.println("Ready on " + server.getAddress().getPort());
    }
}
