# Contributing to DroidCraft

First off, thanks for taking the time to contribute! 🎉

## How Can I Contribute?

### Reporting Bugs 🐛

Before creating bug reports, please check existing issues to avoid duplicates. When creating a bug report, include:

- **Clear description** of the issue
- **Steps to reproduce** the behavior
- **Expected vs actual behavior**
- **Screenshots** if applicable
- **Environment details**: OS, Python version, questionary version
- **Generated code sample** if the issue is with code generation

**Example:**
```
Bug: Fragment layout not generated in MVVM Improved architecture

Steps to reproduce:
1. Run droidcraft.py
2. Select: Kotlin, Login, MVVM Improved, Fragment, ViewBinding: Yes
3. Check output folder

Expected: fragment_login.xml created in res/layout/
Actual: No layout file generated

Environment:
- macOS Sonoma 14.2
- Python 3.11.2
- questionary 2.0.1
```

### Suggesting Enhancements 💡

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:

- **Clear title** and description
- **Use case** - why is this useful?
- **Examples** of how it would work
- **Alternative solutions** you've considered

### Pull Requests 🔧

#### Process

1. **Fork** the repository
2. **Create a branch** from `main`:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make your changes**
4. **Test thoroughly**:
   - Run the script with different combinations
   - Test both Java and Kotlin generation
   - Test all architectures (Basic, MVVM Improved, Clean)
   - Verify bilingual support (EN/ES)
5. **Commit** with clear messages:
   ```bash
   git commit -m "feat: add support for Compose UI generation"
   ```
6. **Push** to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```
7. **Open a Pull Request**

#### Commit Message Convention

Use conventional commits:

- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation only
- `style:` - Formatting, missing semicolons, etc.
- `refactor:` - Code change that neither fixes a bug nor adds a feature
- `test:` - Adding or updating tests
- `chore:` - Updating build tasks, package manager configs, etc.

**Examples:**
```
feat: add support for Jetpack Compose generation
fix: correct package name extraction from nested paths
docs: update README with new architecture examples
refactor: simplify repository template generation
```

### Code Guidelines 📋

#### Python Style
- Follow **PEP 8** style guide
- Use **type hints** where possible
- Add **docstrings** to classes and methods
- Keep functions **focused and small**

#### Code Structure
- Add new generators in dedicated classes
- Update both `JavaCodeGenerator` and `KotlinCodeGenerator`
- Maintain bilingual support (add keys to `LANG` dictionary)
- Keep generated code **functional and documented**

#### Example:
```python
def generate_new_component(
    self, 
    feature_name: str, 
    package_name: str,
    use_view_binding: bool = True
) -> str:
    """
    Generate a new Android component.
    
    Args:
        feature_name: Name of the feature (e.g., "Login")
        package_name: Full package name
        use_view_binding: Whether to use ViewBinding
        
    Returns:
        Generated component code as string
    """
    # Implementation
    pass
```

### Testing 🧪

Before submitting:

1. **Manual testing**:
   ```bash
   python3 droidcraft.py
   ```
   - Test all language combinations (EN/ES)
   - Test all architecture types
   - Verify generated code compiles

2. **Syntax check**:
   ```bash
   python3 -m py_compile droidcraft.py
   ```

3. **Verify bilingual keys**:
   - Ensure all new UI strings have both EN and ES translations
   - Check that format strings work correctly

### What to Contribute? 🎯

#### Good First Issues
- Fix typos in documentation
- Improve error messages
- Add more examples to README
- Update CHANGELOG

#### Intermediate
- Add support for new base classes
- Improve package name detection
- Add new layout templates
- Optimize code generation

#### Advanced
- Add Jetpack Compose support
- Implement Dagger/Hilt integration
- Add custom architecture templates
- Multi-module project support

## Project Structure

```
android-tools/
├── droidcraft.py          # Main script (2600+ lines)
│   ├── LANG               # Bilingual dictionary (lines 20-163)
│   ├── AndroidProjectAnalyzer
│   ├── AbstractMethodScanner
│   ├── JavaCodeGenerator
│   ├── KotlinCodeGenerator
│   ├── LayoutGenerator
│   └── AndroidFeatureGenerator
├── README.md              # Project documentation
├── CHANGELOG.md           # Version history
├── requirements.txt       # Python dependencies
└── examples/              # Test files
```

## Questions?

- Open an issue with the `question` label
- Email: gabow95k@gmail.com
- Check existing issues and discussions

## Recognition 🌟

Contributors will be added to CHANGELOG.md under each version they contribute to.

---

**Thank you for contributing to DroidCraft!** 🎮⚒️
