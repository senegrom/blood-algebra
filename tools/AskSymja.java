import java.io.*;
import java.nio.charset.StandardCharsets;
import org.matheclipse.core.eval.ExprEvaluator;
import org.matheclipse.core.expression.F;

/** What Symja makes of expressions, for term_table.py, eval_table.py and others of their kind. A line is "read", for which nothing is worked out, or "work", then a tab and an expression. The answer is its text, a tab and its FullForm, or "!" and why. An empty line begins anew, without the definitions of the lines before it. */
public class AskSymja {
    /** Symja breaks a long line, inside a number with a backslash. */
    static String inOneLine(String text) { return text.replace("\\\n", "").replace("\n", ""); }

    static void answer() {
        // Its messages are no answers.
        System.setOut(System.err);
        try {
            F.await();
            var symja = new ExprEvaluator(true, (short) 100);
            var in = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
            var out = new PrintStream(new FileOutputStream(FileDescriptor.out), true, StandardCharsets.UTF_8);
            for (String line; (line = in.readLine()) != null; ) {
                if (line.isEmpty()) { symja = new ExprEvaluator(true, (short) 100); out.print("\n"); continue; }
                var typed = line.substring(line.indexOf('\t') + 1);
                try {
                    var x = line.startsWith("read") ? symja.parse(typed) : symja.eval(typed);
                    out.print(inOneLine(x.toString()) + "\t" + inOneLine(x.fullFormString()) + "\n");
                } catch (RuntimeException e) {
                    out.print("!\t" + inOneLine(String.valueOf(e.getMessage())).replace('\t', ' ') + "\n");
                }
            }
            out.flush();
            System.exit(0);
        } catch (Throwable e) {
            e.printStackTrace();
            System.exit(1);
        }
    }

    public static void main(String[] args) {
        // What needs itself without an end takes more stack than the main thread has before Symja gives it up.
        new Thread(null, AskSymja::answer, "answer", 256L << 20).start();
    }
}
