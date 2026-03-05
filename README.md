# 🎮 DroidCraft - Android Code Generator

**Crafting Android Features Like a Pro**

Generate complete Android features with MVVM architecture in seconds. Supports Java & Kotlin, ViewBinding, and multiple architecture patterns.

**Created by:** Gabo Rohez | **Version:** 1.4.1

---

## � Download

### Git Clone
```bash
git clone https://github.com/gabrohez/droidcraft.git
cd droidcraft
```

### Direct Download
Download [droidcraft.py](https://raw.githubusercontent.com/gabrohez/droidcraft/main/droidcraft.py) directly and run it.

---

## �🚀 Quick Start

### Installation

**Automated Install (Recommended):**

```bash
# Clone and install
git clone https://github.com/gabrohez/droidcraft.git
cd droidcraft
bash install.sh
```

This will:
- ✅ Install Python dependencies
- ✅ Make `droidcraft` command globally available
- ✅ Allow you to run it from any Android project

**Manual Install:**

```bash
# Install dependencies only
pip3 install questionary

# Run from the cloned directory
python3 droidcraft.py
```

### Usage

```bash
# Navigate to your Android project
cd /path/to/your/android-project

# Run DroidCraft
droidcraft
```

---

## 📋 What Gets Generated

DroidCraft creates complete, production-ready Android features with:

- ✅ **Functional MVVM flow** - Button → ViewModel → Repository → UI update
- ✅ **Working code** - No empty TODOs, includes `getGreeting()` example with real logic
- ✅ **Complete documentation** - JavaDoc/KDoc on every class and method
- ✅ **XML layouts** - ConstraintLayout with TextView and Button
- ✅ **Activity + Fragment integration** - Automatic `setupFragment()` with rotation handling

---

## 🎯 User Selections

When you run DroidCraft, you'll make these choices:

### 1. **UI Language**
   - English 🇺🇸
   - Español 🇲🇽

### 2. **Programming Language**
   - **Java** - Traditional syntax
   - **Kotlin** - Modern, concise syntax

### 3. **Feature Name**
   - Example: `Login`, `Profile`, `Payment`, `Dashboard`

### 4. **Architecture**
   - **Basic** - Simple structure (4-7 files)
     - `ui/` folder: Fragment/Activity, ViewModel
     - `data/` folder: Repository interface + implementation
   
   - **MVVM Improved** ⭐ (Recommended) - With UiState (5-8 files)
     - Everything from Basic +
     - `UiState` sealed class (Idle, Loading, Success, Error)
     - StateFlow for state management (Kotlin)
   
   - **Clean Architecture** - Enterprise-grade (6-9 files)
     - Everything from MVVM Improved +
     - `domain/` folder: UseCases for business logic
     - Maximum separation of concerns

### 5. **UI Components**
   - **Fragment only** - For NavComponent navigation
   - **Activity only** - For standalone screens
   - **Both** - Activity automatically shows Fragment with `setupFragment()`

### 6. **Base Classes**
   - **Fragment**: Choose standard (`Fragment`, `DialogFragment`) or custom class
   - **Activity**: Choose standard (`AppCompatActivity`) or custom class
   - Auto-detects custom classes in your project
   - Auto-implements abstract methods

### 7. **ViewBinding**
   - **Yes** ⭐ (Recommended) - Type-safe view access, no `findViewById()`
   - **No** - Traditional `findViewById()`

### 8. **DataAccess Integration**
   - **Yes** - Repository receives `DataAccess` for centralized DB/API access
   - **No** - Repository is independent

---

## 📊 Generated Files by Choice

### Example 1: Fragment Only (Basic Architecture)

**Your Choices:**
- Language: Kotlin
- Feature: Profile
- Architecture: Basic
- Components: Fragment
- ViewBinding: Yes
- DataAccess: No

**Generated (5 files):**
```
features/profile/
├── ui/
│   ├── ProfileFragment.kt       ← setupUI() + setupObservers()
│   └── ProfileViewModel.kt      ← loadGreeting() functional
└── data/
    ├── ProfileRepository.kt      ← Interface
    └── ProfileRepositoryImpl.kt  ← getGreeting() with real logic

res/layout/
└── fragment_profile.xml         ← TextView + Button
```

---

### Example 2: Activity + Fragment (MVVM Improved) ⭐

**Your Choices:**
- Language: Kotlin
- Feature: Login
- Architecture: MVVM Improved
- Components: Both (Activity + Fragment)
- ViewBinding: Yes
- DataAccess: Yes

**Generated (8 files):**
```
features/login/
├── ui/
│   ├── LoginActivity.kt         ← setupFragment() automatic!
│   ├── LoginFragment.kt         ← Full UI with observers
│   ├── LoginViewModel.kt        ← StateFlow<UiState>
│   └── LoginUiState.kt          ← 4 states (Idle, Loading, Success, Error)
└── data/
    ├── LoginRepository.kt        ← Interface
    └── LoginRepositoryImpl.kt    ← Functional getGreeting()

res/layout/
├── activity_login.xml           ← FragmentContainerView
└── fragment_login.xml           ← TextView + Button
```

**Activity Integration Code:**
```kotlin
private fun setupFragment(savedInstanceState: Bundle?) {
    savedInstanceState ?: run {
        val fragment = LoginFragment.newInstance()
        supportFragmentManager.beginTransaction().apply {
            replace(R.id.fragment_container, fragment)
            commit()
        }
    }
}
```

---

### Example 3: Activity Only (Clean Architecture)

**Your Choices:**
- Language: Java
- Feature: Payment
- Architecture: Clean
- Components: Activity
- ViewBinding: Yes
- DataAccess: Yes

**Generated (7 files):**
```
features/payment/
├── ui/
│   ├── PaymentActivity.java
│   ├── PaymentViewModel.java
│   └── PaymentUiState.java
├── domain/
│   └── PaymentUseCase.java      ← Business logic layer
└── data/
    ├── PaymentRepository.java
    └── PaymentRepositoryImpl.java

res/layout/
└── activity_payment.xml
```

---

## 🏗️ Architecture Comparison

| Feature | Basic | MVVM Improved | Clean |
|---------|-------|---------------|-------|
| **Complexity** | Low | Medium | High |
| **Files Generated** | 4-7 | 5-8 | 6-9 |
| **UI Folder** | ✅ | ✅ | ✅ |
| **Data Folder** | ✅ | ✅ | ✅ |
| **UiState** | ❌ | ✅ | ✅ |
| **Domain/UseCases** | ❌ | ❌ | ✅ |
| **Best For** | MVPs, Prototypes | Professional Apps | Enterprise, Large Teams |
| **Learning Curve** | Easy | Medium | Advanced |

---

## 💡 Features

### Functional Code from Day 1

**Repository Implementation:**
```kotlin
override fun getGreeting(): String {
    val currentTime = SimpleDateFormat("HH:mm:ss", Locale.getDefault()).format(Date())
    val hour = Date().hours
    val timeGreeting = when {
        hour in 5..11 -> "Good morning"
        hour in 12..19 -> "Good afternoon"
        else -> "Good evening"
    }
    return """
        $timeGreeting! 👋
        
        Welcome to the '$featureName' feature
        
        This is a functional MVVM example:
        • Repository gets/generates data
        • ViewModel manages state
        • Fragment/Activity shows UI
        
        Current time: $currentTime
    """.trimIndent()
}
```

**ViewModel:**
```kotlin
fun loadGreeting() {
    _isLoading.value = true
    val greetingMessage = repository.getGreeting()  // Calls repository
    _greeting.value = greetingMessage  // Updates LiveData
    _isLoading.value = false
}
```

**Fragment:**
```kotlin
// Button click
binding?.buttonLogin?.setOnClickListener {
    viewModel.loadGreeting()
}

// Observer automatically updates UI
viewModel.greeting.observe(viewLifecycleOwner) { greeting ->
    binding?.textViewLogin?.text = greeting
}
```

### Activity + Fragment Integration

When you select both components:
- Activity gets `setupFragment()` method automatically
- Handles screen rotations correctly (checks `savedInstanceState`)
- Activity layout includes `FragmentContainerView`
- Shared ViewModel between Activity and Fragment

### ViewBinding vs findViewById

**With ViewBinding (Recommended):**
```kotlin
binding?.buttonLogin?.setOnClickListener { ... }
binding?.textViewLogin?.text = greeting
```

**Without ViewBinding:**
```kotlin
val button = view.findViewById<Button>(R.id.buttonLogin)
val textView = view.findViewById<TextView>(R.id.textViewLogin)
```

### DataAccess Integration

**With DataAccess:**
```kotlin
class LoginRepositoryImpl(
    private val dataAccess: DataAccess  // Injected
) : LoginRepository {
    // Access: dataAccess.database, dataAccess.apiService
}
```

**Without DataAccess:**
```kotlin
class LoginRepositoryImpl : LoginRepository {
    // Independent implementation
}
```

---

## 📦 File Count Summary

| Architecture | Fragment | Activity | Both | Total Files |
|-------------|----------|----------|------|-------------|
| **Basic** | 4-5 | 4-5 | 6-7 | |
| **MVVM Improved** | 5-6 | 5-6 | 7-8 | ⭐ |
| **Clean** | 6-7 | 6-7 | 8-9 | |

*Note: Includes .java/.kt files + XML layouts*

---

## 🔧 Smart Features

- **Auto-detect** Android projects and suggest output folder
- **Scan custom base classes** and implement abstract methods automatically
- **Extract package name** from folder path
- **Generate layouts** if inside Android project (detects `res/layout/`)
- **Bilingual UI** - Choose English or Spanish interface

---

## 📝 Example Session

```bash
$ python3 droidcraft.py

Select your language / Selecciona tu idioma:
❯ English 🇺🇸
  Español 🇲🇽

============================================================
  🎮 DroidCraft - Android Code Generator
  Crafting Android Features Like a Pro ⚒️
  
  Created by: Gabo Rohez | v1.3.2
============================================================

✓ Android project detected
  Root: /Users/gabo/MyApp
  Package: com.example.myapp

In which language do you want to generate the feature?
❯ Java
  Kotlin

Feature name (e.g., Login, Dashboard): Login

Which architecture do you want to use?
  Basic - Simple and fast (flat structure)
❯ MVVM Improved - With UiState and ui/ folder (Recommended)
  Clean Architecture - With Domain and UseCases (Enterprise)

Which UI components do you want to generate?
❯ Fragment
  Activity
  Both (Activity + Fragment)

... (continues with base class selection, ViewBinding, etc.)

============================================================
  Generating files...
============================================================

✓ Fragment created: ui/LoginFragment.kt
✓ Fragment Layout created: fragment_login.xml
✓ ViewModel created: ui/LoginViewModel.kt
✓ UiState created: ui/LoginUiState.kt
✓ Repository Interface created: data/LoginRepository.kt
✓ Repository Implementation created: data/LoginRepositoryImpl.kt

============================================================
  ✅ Feature 'Login' generated successfully!
============================================================

Architecture: IMPROVED
Language: Kotlin
Files created: 6
ViewBinding: Yes
DataAccess: No

Location: /Users/gabo/MyApp/app/src/main/kotlin/com/example/myapp/features/login
```

---

## 🎯 Recommendations

✅ **Use MVVM Improved** for most professional projects (best balance)  
✅ **Enable ViewBinding** always (type-safe, modern)  
✅ **Use Activity + Fragment** for apps with complex navigation  
✅ **Choose Clean Architecture** for enterprise apps with large teams  
✅ **Review generated code** - it's educational with full documentation  

---

## 📚 What's Included in Generated Code

- **Complete MVVM flow** - Button click → ViewModel → Repository → UI update
- **Functional example** - `getGreeting()` with time-based logic, not empty TODOs
- **Full documentation** - JavaDoc/KDoc explaining every class and method
- **Best practices** - Lifecycle-aware observers, StateFlow, sealed classes
- **Commented examples** - Retrofit, Room, DataStore integration patterns
- **ASCII diagrams** - Visual flow explanations in comments

---

## 🐛 Troubleshooting

**"questionary module not found"**
```bash
pip3 install questionary
```

**"No module named 'questionary'"**
```bash
python3 -m pip install questionary
```

**Can't execute script**
```bash
chmod +x droidcraft.py
./droidcraft.py
```

---

## 📄 License

MIT License - Feel free to use in personal and commercial projects.

---

## 👨‍💻 Author

**Gabo Rohez**  
GitHub: [@gabrohez](https://github.com/gabrohez)  
Email: gabow95k@gmail.com

---

## 🔗 Quick Links

- [CHANGELOG.md](CHANGELOG.md) - Version history
- [CONTRIBUTING.md](CONTRIBUTING.md) - How to contribute
- [LICENSE](LICENSE) - MIT License
- [examples/](examples/) - Example base classes for testing

---

**DroidCraft v1.3.2** - Crafting Android Features Like a Pro 🎮⚒️
