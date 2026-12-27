# java — collections streams optional lambda records exception handling

- Category: Core_Other_Languages
- Library ID: /websites/geeksforgeeks_java
- Source: Context7 MCP

### Program Using Optional - map() and orElse()

Source: https://www.geeksforgeeks.org/java/java-8-optional-class/

Uses Optional.ofNullable(), map(), and orElse() to handle a missing value safely, printing a default message instead of throwing an exception.

```Java
import java.util.Optional;

public class OptionalDemo{
    public static void main(String[] args){
         String[] words = new String[10];
         // Handle a potentially null value
         String result = Optional.ofNullable(words[5])
                 .map(String::toLowerCase)
                 .orElse("Word is null");
         System.out.println(result);
    }
}
```

```Output
Word is null
```

--------------------------------

### Basic Syntax for try-catch-finally Blocks

Source: https://www.geeksforgeeks.org/java/handle-an-ioexception-in-java/

Shows the general structure for handling exceptions in Java: code that may throw an exception goes in the try block, handling code in the catch block, and optional cleanup code in the finally block. The finally block is not mandatory, but try and catch are required.

```java
try{
         // Code where Exception may occur
}
catch(Exception e){
        // Piece of code to handle issue
}
finally{
       // Code that must be execute no matter issue occurred or not
}
```

--------------------------------

### Example 1: Get the Longest String

Source: https://www.geeksforgeeks.org/java/stream-reduce-java-examples/

Uses reduce with a lambda to find the longest string in a list. Returns an Optional because the list might be empty. Output: GeeksforGeeks.

```java
// Implementation of reduce method
// to get the longest String
import java.util.*;

class GFG {
    public static void main(String[] args) {
        // Creating a list of Strings
        List<String> words = Arrays.asList("GFG", "Geeks", "for", "GeeksQuiz", "GeeksforGeeks");

        // Using reduce to find the longest string in the list
        Optional<String> longestString = words.stream()
            .reduce((word1, word2) -> word1.length() > word2.length() ? word1 : word2);

        // Displaying the longest String
        longestString.ifPresent(System.out::println);

    }
}
```

```text
GeeksforGeeks
```

--------------------------------

### Optional.stream()

Source: https://www.geeksforgeeks.org/java/java-8-optional-class/

Returns a stream containing zero or one element. If a value is present, returns a stream with that value; otherwise returns an empty stream. Available in Java 9 and later.

```APIDOC
## [INSTANCE] Optional.stream()

### Description
Returns a stream containing zero or one element. Available in Java 9+.

### Returns
- **Stream<T>** - A stream with the value if present, otherwise an empty stream.
```

--------------------------------

### Lambda with Stream API for filtering and mapping

Source: https://www.geeksforgeeks.org/java/lambda-expressions-java-8/

Uses lambda expressions with the Stream API to filter names starting with 'A', map them to uppercase, and print each result. The output is 'AKSHAT' and 'ANU'.

```Java
import java.util.Arrays;
import java.util.List;

class GFG{
    public static void main(String[] args){
         List<String> names = Arrays.asList("Akshat", "Ram", "Nisha", "Anu");
         // Filter and transform names
        names.stream().filter(name -> name.startsWith("A"))
            .map(name -> name.toUpperCase())
            .forEach(System.out::println);
    }
}
```

```Output
AKSHAT
ANU
```
