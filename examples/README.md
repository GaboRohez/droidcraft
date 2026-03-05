# DroidCraft - Examples

This directory contains example files to test the generator functionality.

## 📁 Files

### Base Classes
- **BaseFragment.java** - Example Java base Fragment with abstract methods
- **BaseFragment.kt** - Example Kotlin base Fragment with abstract methods
- **BaseActivity.java** - Example Java base Activity with abstract methods

### Test Scripts
- **test_scanner.py** - Unit tests for the AbstractMethodScanner

## 🧪 Running Tests

```bash
# From the examples directory
python test_scanner.py
```

The test script will:
1. Scan the example base classes
2. Detect abstract methods
3. Validate that all expected methods are found
4. Display results

Expected output:
```
🧪 DroidCraft - Test Suite

============================================================
Testing Java Abstract Method Scanner
============================================================

✓ Found 3 abstract methods:

1. String getTitle()
2. boolean requiresAuth()
3. String getScreenName()

Validation:
  ✓ getTitle - Found
  ✓ requiresAuth - Found
  ✓ getScreenName - Found

============================================================
Testing Kotlin Abstract Method Scanner
============================================================

✓ Found 3 abstract methods:

1. fun getTitle(): String
2. fun requiresAuth(): Boolean
3. fun getScreenName(): String

Validation:
  ✓ getTitle - Found
  ✓ requiresAuth - Found
  ✓ getScreenName - Found

============================================================
Test Results Summary
============================================================

Java Scanner: ✅ PASSED
Kotlin Scanner: ✅ PASSED

============================================================
🎉 All tests passed!
============================================================
```

## 💡 Using These Examples

### Testing the generator with custom base classes

1. Run the main generator:
   ```bash
   cd ..
   python droidcraft.py
   ```

2. When prompted for a base class, choose the custom option

3. Provide the path to one of these example files:
   - `examples/BaseFragment.java`
   - `examples/BaseFragment.kt`
   - `examples/BaseActivity.java`

4. The generator will detect the abstract methods and generate the overrides

### Expected behavior

For `BaseFragment.java`, the generated Fragment will include:

```java
@Override
public String getTitle() {
    // TODO: Implement getTitle
    return null;
}

@Override
public boolean requiresAuth() {
    // TODO: Implement requiresAuth
    return false;
}

@Override
public String getScreenName() {
    // TODO: Implement getScreenName
    return null;
}
```

## 🔧 Creating Your Own Test Cases

To create additional test cases:

1. Create a new `.java` or `.kt` file with abstract methods
2. Use standard Java/Kotlin syntax for abstract methods:
   - Java: `abstract ReturnType methodName(parameters);`
   - Kotlin: `abstract fun methodName(parameters): ReturnType`
3. Test with the scanner to verify detection

## 📚 Learning Resources

These examples demonstrate:
- Proper abstract method declaration
- Common Android base class patterns
- Best practices for Fragment/Activity architecture
- Template Method pattern implementation
