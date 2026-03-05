#!/usr/bin/env python3
"""
DroidCraft - Android Code Generator
Crafting Android Features Like a Pro ⚒️
Bilingual Support: Java & Kotlin | MVVM Architecture

Author: Gabo Rohez
GitHub: @gabrohez
Version: 1.3.2
"""

import os
import re
import questionary
from pathlib import Path
from typing import List, Dict, Optional, Tuple
import glob


# Language strings dictionary
LANG = {
    'en': {
        'title': 'DroidCraft - Android Code Generator',
        'subtitle': 'Crafting Android Features Like a Pro ⚒️',
        'android_detected': 'Android project detected',
        'root': 'Root',
        'package': 'Package',
        'language_prompt': 'In which language do you want to generate the feature?',
        'feature_name': 'Feature name (e.g., Login, Dashboard):',
        'architecture': 'Which architecture do you want to use?',
        'arch_basic': 'Basic - Simple and fast (flat structure)',
        'arch_improved': 'MVVM Improved - With UiState and ui/ folder (Recommended)',
        'arch_clean': 'Clean Architecture - With Domain and UseCases (Enterprise)',
        'arch_selected': 'Architecture selected',
        'components': 'Which UI components do you want to generate?',
        'comp_fragment': 'Fragment + ViewModel + Repository',
        'comp_activity': 'Activity + ViewModel + Repository',
        'comp_both': 'Both (Fragment and Activity)',
        'comp_selected': 'Components selected',
        'base_fragment': 'What class should the Fragment extend?',
        'base_activity': 'What class should the Activity extend?',
        'viewbinding': 'Do you want to use ViewBinding?',
        'viewbinding_yes': 'Yes (Recommended - Type-safe, eliminates findViewById)',
        'viewbinding_no': 'No (Traditional findViewById)',
        'dataaccess': 'Do you want to integrate with DataAccess?',
        'dataaccess_yes': 'Yes (Repository receives DataAccess for DB/API)',
        'dataaccess_no': 'No (Repository without dependencies)',
        'package_name': 'Package name (e.g., com.example.app.features):',
        'use_suggested': 'Use suggested folder?',
        'output_dir': 'Output directory:',
        'generating': 'Generating files...',
        'success': 'Feature generated successfully!',
        'files_created': 'Files created',
        'location': 'Location',
        'custom_fragments_found': 'custom Fragment classes found in the project',
        'custom_activities_found': 'custom Activity classes found in the project',
        'other_manual': 'Other (enter manually)',
        'fragment_extends': 'What class should the Fragment extend?',
        'activity_extends': 'What class should the Activity extend?',
        'base_class_name': 'Base class name:',
        'analyzing': 'Analyzing',
        'abstract_methods_found': 'abstract methods found.',
        'fragment_extends_manual': 'What class should the Fragment extend? (e.g., Fragment, BaseFragment):',
        'activity_extends_manual': 'What class should the Activity extend? (e.g., AppCompatActivity, BaseActivity):',
        'is_custom_class': "Is '{}' a custom class?",
        'file_path': 'Path to file {}{}:',
        'fragment_created': 'Fragment created',
        'activity_created': 'Activity created',
        'viewmodel_created': 'ViewModel created',
        'uistate_created': 'UiState created',
        'usecase_created': 'UseCase created',
        'repository_created': 'Repository Interface created',
        'repository_impl_created': 'Repository Implementation created',
        'fragment_layout_created': 'Fragment Layout created',
        'activity_layout_created': 'Activity Layout created',
        'layout_not_found': 'res/layout folder not found, layout XML not generated',
        'activity_setup_fragment': 'Activity configured to show',
        'layout_includes_container': 'Layout includes FragmentContainerView for Fragment',
        'architecture_label': 'Architecture',
        'language_label': 'Language',
        'yes': 'Yes',
        'no': 'No',
        'suggested_package': 'Suggested package',
        'suggested_folder': 'Suggested folder',
        'invalid_directory': 'Invalid directory.',
        'package_extracted': 'Package extracted from path',
        'package_extraction_failed': 'Could not extract package from path, using',
        'generated_structure': 'Generated structure',
        'operation_cancelled': 'Operation cancelled by user.',
        'error': 'Error'
    },
    'es': {
        'title': 'DroidCraft - Generador de Código Android',
        'subtitle': 'Creando Features de Android Como un Pro ⚒️',
        'android_detected': 'Proyecto Android detectado',
        'root': 'Root',
        'package': 'Package',
        'language_prompt': '¿En qué lenguaje deseas generar la feature?',
        'feature_name': 'Nombre de la feature (ej: Login, Dashboard):',
        'architecture': '¿Qué arquitectura deseas usar?',
        'arch_basic': 'Básica - Simple y rápida (estructura plana)',
        'arch_improved': 'MVVM Mejorado - Con UiState y carpeta ui/ (Recomendado)',
        'arch_clean': 'Clean Architecture - Con Domain y UseCases (Enterprise)',
        'arch_selected': 'Arquitectura seleccionada',
        'components': '¿Qué componentes UI deseas generar?',
        'comp_fragment': 'Fragment + ViewModel + Repository',
        'comp_activity': 'Activity + ViewModel + Repository',
        'comp_both': 'Ambos (Fragment y Activity)',
        'comp_selected': 'Componentes seleccionados',
        'base_fragment': '¿De qué clase debe extender el Fragment?',
        'base_activity': '¿De qué clase debe extender la Activity?',
        'viewbinding': '¿Deseas usar ViewBinding?',
        'viewbinding_yes': 'Sí (Recomendado - Type-safe, elimina findViewById)',
        'viewbinding_no': 'No (findViewById tradicional)',
        'dataaccess': '¿Deseas integrar con DataAccess?',
        'dataaccess_yes': 'Sí (Repository recibe DataAccess para DB/API)',
        'dataaccess_no': 'No (Repository sin dependencias)',
        'package_name': 'Package name (ej: com.example.app.features):',
        'use_suggested': '¿Usar la carpeta sugerida?',
        'output_dir': 'Carpeta de destino:',
        'generating': 'Generando archivos...',
        'success': 'Feature generada exitosamente!',
        'files_created': 'Archivos creados',
        'location': 'Ubicación',
        'custom_fragments_found': 'clases Fragment personalizadas encontradas en el proyecto',
        'custom_activities_found': 'clases Activity personalizadas encontradas en el proyecto',
        'other_manual': 'Otra (ingresar manualmente)',
        'fragment_extends': '¿De qué clase debe extender el Fragment?',
        'activity_extends': '¿De qué clase debe extender la Activity?',
        'base_class_name': 'Nombre de la clase base:',
        'analyzing': 'Analizando',
        'abstract_methods_found': 'métodos abstractos encontrados.',
        'fragment_extends_manual': '¿De qué clase debe extender el Fragment? (ej: Fragment, BaseFragment):',
        'activity_extends_manual': '¿De qué clase debe extender la Activity? (ej: AppCompatActivity, BaseActivity):',
        'is_custom_class': "¿'{}' es una clase personalizada?",
        'file_path': 'Ruta del archivo {}{}:',
        'fragment_created': 'Fragment creado',
        'activity_created': 'Activity creada',
        'viewmodel_created': 'ViewModel creado',
        'uistate_created': 'UiState creado',
        'usecase_created': 'UseCase creado',
        'repository_created': 'Repository Interface creado',
        'repository_impl_created': 'Repository Implementation creado',
        'fragment_layout_created': 'Fragment Layout creado',
        'activity_layout_created': 'Activity Layout creado',
        'layout_not_found': 'No se encontró carpeta res/layout, layout XML no generado',
        'activity_setup_fragment': 'Activity configurada para mostrar',
        'layout_includes_container': 'Layout incluye FragmentContainerView para el Fragment',
        'architecture_label': 'Arquitectura',
        'language_label': 'Lenguaje',
        'yes': 'Sí',
        'no': 'No',
        'suggested_package': 'Package sugerido',
        'suggested_folder': 'Carpeta sugerida',
        'invalid_directory': 'Directorio inválido.',
        'package_extracted': 'Package extraído de la ruta',
        'package_extraction_failed': 'No se pudo extraer el package de la ruta, usando',
        'generated_structure': 'Estructura generada',
        'operation_cancelled': 'Operación cancelada por el usuario.',
        'error': 'Error'
    }
}


class AndroidProjectAnalyzer:
    """Analyzes Android project structure and finds custom base classes"""
    
    def __init__(self, start_path: str = None):
        self.start_path = start_path or os.getcwd()
        self.project_root = self._find_project_root()
        self.src_dirs = self._find_source_directories()
        self.package_name = self._extract_package_name()
    
    def is_android_project(self) -> bool:
        """Check if current directory is part of an Android project"""
        return self.project_root is not None
    
    def _find_project_root(self) -> Optional[str]:
        """Find Android project root by looking for build.gradle or settings.gradle"""
        current = Path(self.start_path).absolute()
        
        # Look up the directory tree
        for parent in [current] + list(current.parents):
            # Check for Android project indicators
            if (parent / "build.gradle").exists() or \
               (parent / "build.gradle.kts").exists() or \
               (parent / "settings.gradle").exists() or \
               (parent / "settings.gradle.kts").exists():
                return str(parent)
        
        return None
    
    def _find_source_directories(self) -> List[str]:
        """Find all source directories in the project"""
        if not self.project_root:
            return []
        
        src_dirs = []
        
        # Common Android source paths
        patterns = [
            "app/src/main/java",
            "app/src/main/kotlin",
            "*/src/main/java",
            "*/src/main/kotlin"
        ]
        
        for pattern in patterns:
            full_pattern = os.path.join(self.project_root, pattern)
            src_dirs.extend(glob.glob(full_pattern))
        
        return src_dirs
    
    def _extract_package_name(self) -> Optional[str]:
        """Extract package name from AndroidManifest.xml or build.gradle"""
        if not self.project_root:
            return None
        
        # Try AndroidManifest.xml first
        manifest_patterns = [
            "app/src/main/AndroidManifest.xml",
            "*/src/main/AndroidManifest.xml"
        ]
        
        for pattern in manifest_patterns:
            for manifest_path in glob.glob(os.path.join(self.project_root, pattern)):
                try:
                    with open(manifest_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        match = re.search(r'package\s*=\s*["\']([^"\']+)["\']', content)
                        if match:
                            return match.group(1)
                except Exception:
                    continue
        
        # Try build.gradle as fallback
        build_gradle_patterns = [
            "app/build.gradle",
            "app/build.gradle.kts",
            "*/build.gradle"
        ]
        
        for pattern in build_gradle_patterns:
            for gradle_path in glob.glob(os.path.join(self.project_root, pattern)):
                try:
                    with open(gradle_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        match = re.search(r'applicationId\s+["\']([^"\']+)["\']', content)
                        if match:
                            return match.group(1)
                except Exception:
                    continue
        
        return None
    
    def find_base_classes(self, class_type: str, language: str) -> List[Dict[str, str]]:
        """
        Find custom base classes in the project
        
        Args:
            class_type: 'Fragment' or 'Activity'
            language: 'Java' or 'Kotlin'
        
        Returns:
            List of dicts with 'name', 'path', and 'package' keys
        """
        if not self.src_dirs:
            return []
        
        extension = ".java" if language == "Java" else ".kt"
        base_classes = []
        
        # Search patterns for base classes
        search_patterns = [
            f"**/Base{class_type}{extension}",
            f"**/*Base{class_type}{extension}",
            f"**/Abstract{class_type}{extension}",
        ]
        
        for src_dir in self.src_dirs:
            for pattern in search_patterns:
                full_pattern = os.path.join(src_dir, pattern)
                for file_path in glob.glob(full_pattern, recursive=True):
                    try:
                        # Verify it extends the right class
                        with open(file_path, 'r', encoding='utf-8') as f:
                            content = f.read()
                            
                            # Check if it extends Fragment or Activity
                            if language == "Java":
                                extends_pattern = rf'class\s+(\w+)\s+extends\s+.*{class_type}'
                            else:
                                extends_pattern = rf'class\s+(\w+)\s*:\s*.*{class_type}'
                            
                            match = re.search(extends_pattern, content)
                            if match:
                                class_name = match.group(1)
                                
                                # Extract package
                                package_match = re.search(r'package\s+([\w.]+)', content)
                                package = package_match.group(1) if package_match else ""
                                
                                base_classes.append({
                                    'name': class_name,
                                    'path': file_path,
                                    'package': package
                                })
                    except Exception:
                        continue
        
        return base_classes
    
    def suggest_feature_path(self, feature_name: str) -> Optional[str]:
        """Suggest a path for the new feature based on project structure"""
        if not self.src_dirs or not self.package_name:
            return None
        
        # Use the first source directory
        src_dir = self.src_dirs[0]
        
        # Convert package name to path
        package_path = self.package_name.replace('.', os.sep)
        
        # Create features subdirectory structure
        feature_path = os.path.join(
            src_dir,
            package_path,
            "features",
            feature_name.lower()
        )
        
        return feature_path
    
    def get_project_info(self) -> Dict[str, any]:
        """Get comprehensive project information"""
        return {
            'is_android_project': self.is_android_project(),
            'project_root': self.project_root,
            'package_name': self.package_name,
            'src_dirs': self.src_dirs,
            'suggested_features_dir': os.path.join(self.src_dirs[0], "features") if self.src_dirs else None
        }


class AbstractMethodScanner:
    """Scans Java/Kotlin files for abstract methods"""
    
    @staticmethod
    def scan_java_file(file_path: str) -> List[Dict[str, str]]:
        """Extract abstract methods from Java file"""
        if not os.path.exists(file_path):
            return []
        
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remove comments
        content = re.sub(r'//.*?$', '', content, flags=re.MULTILINE)
        content = re.sub(r'/\*.*?\*/', '', content, flags=re.DOTALL)
        
        # Pattern for abstract methods: abstract + return_type + method_name + parameters
        pattern = r'abstract\s+(?:public\s+|protected\s+|private\s+)?(\w+(?:<[^>]+>)?)\s+(\w+)\s*\(([^)]*)\)'
        
        abstract_methods = []
        for match in re.finditer(pattern, content):
            return_type = match.group(1)
            method_name = match.group(2)
            parameters = match.group(3).strip()
            
            abstract_methods.append({
                'return_type': return_type,
                'method_name': method_name,
                'parameters': parameters
            })
        
        return abstract_methods
    
    @staticmethod
    def scan_kotlin_file(file_path: str) -> List[Dict[str, str]]:
        """Extract abstract methods from Kotlin file"""
        if not os.path.exists(file_path):
            return []
        
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remove comments
        content = re.sub(r'//.*?$', '', content, flags=re.MULTILINE)
        content = re.sub(r'/\*.*?\*/', '', content, flags=re.DOTALL)
        
        # Pattern for abstract methods in Kotlin
        pattern = r'abstract\s+(?:fun\s+)?(\w+)\s*\(([^)]*)\)\s*:\s*(\w+(?:<[^>]+>)?)'
        
        abstract_methods = []
        for match in re.finditer(pattern, content):
            method_name = match.group(1)
            parameters = match.group(2).strip()
            return_type = match.group(3)
            
            abstract_methods.append({
                'return_type': return_type,
                'method_name': method_name,
                'parameters': parameters
            })
        
        return abstract_methods


class JavaCodeGenerator:
    """Generates Java code for Android features"""
    
    @staticmethod
    def generate_fragment(feature_name: str, package_name: str, base_class: str, 
                         use_view_binding: bool, abstract_methods: List[Dict]) -> str:
        """Generate Fragment Java code with functional MVVM example"""
        
        binding_field = ""
        binding_inflate = ""
        binding_cleanup = ""
        setup_ui_code = ""
        
        if use_view_binding:
            binding_field = f"    private Fragment{feature_name}Binding binding;\n"
            binding_inflate = f"""        binding = Fragment{feature_name}Binding.inflate(inflater, container, false);
        return binding.getRoot();"""
            binding_cleanup = """
    @Override
    public void onDestroyView() {
        super.onDestroyView();
        binding = null;
    }"""
            # Setup UI with ViewBinding
            setup_ui_code = f"""        // FLUJO COMPLETO: Configurar listener del botón con ViewBinding
        // Cuando el usuario presiona el botón, llamamos al ViewModel
        binding.button{feature_name}.setOnClickListener(v -> {{
            // El Fragment NO maneja lógica de negocio, solo delega al ViewModel
            viewModel.loadGreeting();
        }});"""
        else:
            binding_inflate = f"        return inflater.inflate(R.layout.fragment_{feature_name.lower()}, container, false);"
            # Setup UI with findViewById
            setup_ui_code = f"""        // FLUJO COMPLETO: Configurar listener del botón con findViewById
        View buttonGreeting = view.findViewById(R.id.button{feature_name});
        buttonGreeting.setOnClickListener(v -> {{
            // El Fragment NO maneja lógica de negocio, solo delega al ViewModel
            viewModel.loadGreeting();
        }});"""
        
        # Generate abstract method overrides
        abstract_overrides = ""
        if abstract_methods:
            abstract_overrides = "\n    // ==================== Abstract Method Implementations ====================\n"
            for method in abstract_methods:
                params = method['parameters']
                return_type = method['return_type']
                method_name = method['method_name']
                
                return_statement = ""
                if return_type != "void":
                    if return_type == "boolean":
                        return_statement = "\n        return false;"
                    elif return_type in ["int", "long", "short", "byte"]:
                        return_statement = "\n        return 0;"
                    elif return_type in ["float", "double"]:
                        return_statement = "\n        return 0.0;"
                    else:
                        return_statement = "\n        return null;"
                
                abstract_overrides += f"""    @Override
    public {return_type} {method_name}({params}) {{
        // TODO: Implement {method_name}{return_statement}
    }}
    
"""
        
        observe_code = ""
        if use_view_binding:
            observe_code = f"""        // FLUJO COMPLETO: Observar cambios en el ViewModel
        // Este es el corazón del patrón MVVM: la UI reacciona automáticamente
        // a los cambios en los datos del ViewModel
        
        // Observer 1: Observar el saludo
        viewModel.getGreeting().observe(getViewLifecycleOwner(), greeting -> {{
            // Cada vez que el ViewModel actualiza el saludo, este código se ejecuta
            // automáticamente y actualiza la UI
            if (greeting != null) {{
                binding.textView{feature_name}.setText(greeting);
            }}
        }});
        
        // Observer 2: Observar el estado de carga
        viewModel.getIsLoading().observe(getViewLifecycleOwner(), isLoading -> {{
            // Mostrar/ocultar loading indicator según el estado
            if (isLoading != null) {{
                binding.button{feature_name}.setEnabled(!isLoading);
                binding.button{feature_name}.setText(isLoading ? "Cargando..." : "Cargar Saludo");
            }}
        }});"""
        else:
            observe_code = f"""        // FLUJO COMPLETO: Observar cambios en el ViewModel
        TextView textView = view.findViewById(R.id.textView{feature_name});
        View button = view.findViewById(R.id.button{feature_name});
        
        viewModel.getGreeting().observe(getViewLifecycleOwner(), greeting -> {{
            if (greeting != null) {{
                textView.setText(greeting);
            }}
        }});
        
        viewModel.getIsLoading().observe(getViewLifecycleOwner(), isLoading -> {{
            if (isLoading != null) {{
                button.setEnabled(!isLoading);
            }}
        }});"""
        
        code = f"""package {package_name};

import android.os.Bundle;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.TextView;
import androidx.annotation.NonNull;
import androidx.annotation.Nullable;
import androidx.lifecycle.ViewModelProvider;
{"import " + package_name.rsplit('.', 1)[0] + ".databinding.Fragment" + feature_name + "Binding;" if use_view_binding else ""}

/**
 * Fragment para la feature {feature_name}
 * 
 * Este Fragment demuestra un FLUJO COMPLETO de MVVM:
 * 
 * ARQUITECTURA MVVM:
 * ┌─────────────┐
 * │  Fragment   │ ← UI Layer (esta clase)
 * │  (View)     │   - Muestra datos
 * └──────┬──────┘   - Captura eventos del usuario
 *        │          - NO contiene lógica de negocio
 *        ↓
 * ┌─────────────┐
 * │  ViewModel  │ ← Presentation Layer
 * │             │   - Gestiona estado de la UI
 * └──────┬──────┘   - Prepara datos para mostrar
 *        │          - Sobrevive a rotaciones de pantalla
 *        ↓
 * ┌─────────────┐
 * │ Repository  │ ← Data Layer
 * │             │   - Obtiene datos (API, DB, caché)
 * └─────────────┘   - Lógica de negocio de datos
 * 
 * FLUJO DE DATOS:
 * 1. Usuario presiona botón → onClick()
 * 2. Fragment llama a viewModel.loadGreeting()
 * 3. ViewModel llama a repository.getGreeting()
 * 4. Repository obtiene/genera el saludo
 * 5. Repository retorna saludo al ViewModel
 * 6. ViewModel actualiza LiveData
 * 7. Fragment observa el cambio → actualiza UI automáticamente
 * 
 * BENEFICIOS:
 * ✓ Separación de responsabilidades
 * ✓ Fácil de testear
 * ✓ Reutilizable
 * ✓ Mantenible
 */
public class {feature_name}Fragment extends {base_class} {{
    
{binding_field}    private {feature_name}ViewModel viewModel;
    
    /**
     * Factory method para crear instancias del Fragment
     * @return Nueva instancia de {feature_name}Fragment
     */
    public static {feature_name}Fragment newInstance() {{
        {feature_name}Fragment fragment = new {feature_name}Fragment();
        Bundle args = new Bundle();
        // TODO: Puedes pasar argumentos aquí si lo necesitas
        // args.putString("key", "value");
        fragment.setArguments(args);
        return fragment;
    }}
    
    /**
     * Ciclo de vida: onCreate
     * Aquí inicializamos el ViewModel
     */
    @Override
    public void onCreate(@Nullable Bundle savedInstanceState) {{
        super.onCreate(savedInstanceState);
        
        // Obtener instancia del ViewModel (o crearla si no existe)
        // ViewModelProvider se encarga de mantener el mismo ViewModel
        // incluso si el Fragment se recrea (ej: rotación de pantalla)
        viewModel = new ViewModelProvider(requireActivity()).get({feature_name}ViewModel.class);
        
        if (getArguments() != null) {{
            // TODO: Recuperar argumentos si existen
            // String value = getArguments().getString("key");
        }}
    }}
    
    /**
     * Ciclo de vida: onCreateView
     * Aquí inflamos el layout
     */
    @Override
    public View onCreateView(@NonNull LayoutInflater inflater, @Nullable ViewGroup container,
                             @Nullable Bundle savedInstanceState) {{
{binding_inflate}
    }}
    
    /**
     * Ciclo de vida: onViewCreated
     * Aquí configuramos la UI y los observers
     */
    @Override
    public void onViewCreated(@NonNull View view, @Nullable Bundle savedInstanceState) {{
        super.onViewCreated(view, savedInstanceState);
        
        // Configurar UI y observers
        setupUI(view);
        setupObservers(view);
    }}
    
    /**
     * Configura los elementos de la UI
     * Aquí se setean los listeners de clicks, textos iniciales, etc.
     */
    private void setupUI(View view) {{
{setup_ui_code}
    }}
    
    /**
     * Configura los observers del ViewModel
     * 
     * CONCEPTO CLAVE: LiveData + Observer Pattern
     * - LiveData es "observable": notifica cuando cambia
     * - Observer es "observador": se ejecuta cuando hay cambios
     * - Lifecycle-aware: se activa/desactiva con el ciclo de vida
     * 
     * Esto evita:
     * ✓ Memory leaks
     * ✓ Crashes por UI actualizada cuando el Fragment no está activo
     * ✓ Código boilerplate de unsubscribe/subscribe manual
     */
    private void setupObservers(View view) {{
{observe_code}
    }}{binding_cleanup}
{abstract_overrides}}}
"""
        return code
    
    @staticmethod
    def generate_activity(feature_name: str, package_name: str, base_class: str,
                         use_view_binding: bool, abstract_methods: List[Dict], 
                         creates_fragment: bool = False) -> str:
        """Generate Activity Java code"""
        
        binding_field = ""
        binding_inflate = ""
        
        if use_view_binding:
            binding_field = f"    private Activity{feature_name}Binding binding;\n"
            binding_inflate = f"""        binding = Activity{feature_name}Binding.inflate(getLayoutInflater());
        setContentView(binding.getRoot());"""
        else:
            binding_inflate = f"        setContentView(R.layout.activity_{feature_name.lower()});"
        
        # Generate abstract method overrides
        abstract_overrides = ""
        if abstract_methods:
            abstract_overrides = "\n    // Abstract method implementations\n"
            for method in abstract_methods:
                params = method['parameters']
                return_type = method['return_type']
                method_name = method['method_name']
                
                return_statement = ""
                if return_type != "void":
                    if return_type == "boolean":
                        return_statement = "\n        return false;"
                    elif return_type in ["int", "long", "short", "byte"]:
                        return_statement = "\n        return 0;"
                    elif return_type in ["float", "double"]:
                        return_statement = "\n        return 0.0;"
                    else:
                        return_statement = "\n        return null;"
                
                abstract_overrides += f"""    @Override
    public {return_type} {method_name}({params}) {{
        // TODO: Implement {method_name}{return_statement}
    }}
    
"""
        
        # Generate Fragment setup code if Fragment is also being created
        fragment_setup = ""
        fragment_import = ""
        if creates_fragment:
            fragment_import = "import androidx.fragment.app.FragmentTransaction;"
            fragment_setup = f"""
        // Setup Fragment
        setupFragment(savedInstanceState);"""
        
        fragment_method = ""
        if creates_fragment:
            fragment_method = f"""
    
    /**
     * FLUJO COMPLETO: Activity muestra el Fragment
     * 
     * Este método demuestra cómo un Activity actúa como contenedor
     * y muestra un Fragment:
     * 1. Verifica si ya existe una instancia del Fragment
     * 2. Si no existe (primera creación), crea una nueva instancia
     * 3. Usa FragmentManager para agregar el Fragment al contenedor
     * 
     * @param savedInstanceState Estado guardado (para verificar si es rotación)
     */
    private void setupFragment(Bundle savedInstanceState) {{
        // Solo crear el Fragment si no existe (evitar recreación en rotación)
        if (savedInstanceState == null) {{
            {feature_name}Fragment fragment = {feature_name}Fragment.newInstance();
            
            // Usar FragmentTransaction para agregar el Fragment
            FragmentTransaction transaction = getSupportFragmentManager().beginTransaction();
            transaction.replace(R.id.fragment_container, fragment, "{feature_name}Fragment");
            transaction.commit();
        }}
        // Si savedInstanceState != null, el Fragment ya fue restaurado automáticamente
    }}"""
        
        code = f"""package {package_name};

import android.os.Bundle;
import androidx.lifecycle.ViewModelProvider;
{"import " + package_name + ".databinding.Activity" + feature_name + "Binding;" if use_view_binding else ""}
{fragment_import}

public class {feature_name}Activity extends {base_class} {{
    
{binding_field}    private {feature_name}ViewModel viewModel;
    
    @Override
    protected void onCreate(Bundle savedInstanceState) {{
        super.onCreate(savedInstanceState);
{binding_inflate}{fragment_setup}
        
        viewModel = new ViewModelProvider(this).get({feature_name}ViewModel.class);
        setupObservers();
    }}
    
    private void setupObservers() {{
        // TODO: Observe ViewModel LiveData
    }}{fragment_method}
{abstract_overrides}}}
"""
        return code
    
    @staticmethod
    def generate_viewmodel(feature_name: str, package_name: str, uses_data_access: bool) -> str:
        """Generate ViewModel Java code with functional example"""
        
        constructor = ""
        repository_init = ""
        
        if uses_data_access:
            constructor = f"""    
    /**
     * Constructor del ViewModel
     * @param application Contexto de la aplicación
     */
    public {feature_name}ViewModel(@NonNull Application application) {{
        super(application);
        // Inicializar DataAccess y Repository
        DataAccess dataAccess = DataAccess.getInstance(application);
        this.repository = new {feature_name}RepositoryImpl(dataAccess);
    }}"""
            repository_init = f"    private final {feature_name}Repository repository;"
        else:
            constructor = f"""    
    /**
     * Constructor del ViewModel
     * @param application Contexto de la aplicación
     */
    public {feature_name}ViewModel(@NonNull Application application) {{
        super(application);
        // Inicializar Repository sin DataAccess
        this.repository = new {feature_name}RepositoryImpl();
    }}"""
            repository_init = f"    private final {feature_name}Repository repository;"
        
        code = f"""package {package_name};

import android.app.Application;
import androidx.annotation.NonNull;
import androidx.lifecycle.AndroidViewModel;
import androidx.lifecycle.MutableLiveData;
import {package_name.rsplit('.', 1)[0]}.data.{feature_name}Repository;
import {package_name.rsplit('.', 1)[0]}.data.{feature_name}RepositoryImpl;

/**
 * ViewModel para la feature {feature_name}
 * 
 * Este ViewModel sigue el patrón MVVM y actúa como intermediario entre
 * la UI (Fragment/Activity) y la capa de datos (Repository).
 * 
 * Responsabilidades:
 * - Gestionar el estado de la UI
 * - Comunicarse con el Repository
 * - Exponer datos observables (LiveData) a la UI
 * - Sobrevivir a cambios de configuración (rotación de pantalla)
 * 
 * Ejemplo de uso desde un Fragment:
 * <pre>
 * viewModel.getGreeting().observe(viewLifecycleOwner, greeting -> {{
 *     textView.setText(greeting);
 * }});
 * 
 * button.setOnClickListener(v -> viewModel.loadGreeting());
 * </pre>
 */
public class {feature_name}ViewModel extends AndroidViewModel {{
    
    // Repository para acceder a datos
{repository_init}
    
    // LiveData que expone el saludo a la UI
    // Usamos MutableLiveData internamente para poder modificarlo
    private final MutableLiveData<String> greeting = new MutableLiveData<>();
    
    // LiveData que indica si hay una operación en progreso
    private final MutableLiveData<Boolean> isLoading = new MutableLiveData<>(false);
{constructor}
    
    /**
     * Obtiene el LiveData del saludo
     * La UI observa este LiveData para recibir actualizaciones
     * @return LiveData con el mensaje de saludo
     */
    public MutableLiveData<String> getGreeting() {{
        return greeting;
    }}
    
    /**
     * Obtiene el LiveData del estado de carga
     * @return LiveData que indica si hay una operación en progreso
     */
    public MutableLiveData<Boolean> getIsLoading() {{
        return isLoading;
    }}
    
    /**
     * FLUJO COMPLETO: Carga un saludo desde el Repository
     * 
     * Este método demuestra el flujo completo MVVM:
     * 1. Fragment/Activity llama a este método cuando el usuario presiona el botón
     * 2. ViewModel marca el estado como "cargando"
     * 3. ViewModel solicita datos al Repository
     * 4. Repository obtiene/genera los datos
     * 5. ViewModel actualiza el LiveData con el resultado
     * 6. Fragment/Activity observa el cambio y actualiza la UI
     * 
     * Este es el patrón estándar para cualquier operación en MVVM.
     */
    public void loadGreeting() {{
        // Paso 1: Indicar que estamos cargando
        isLoading.setValue(true);
        
        // Paso 2: Solicitar datos al Repository
        // El Repository maneja la lógica de negocio y acceso a datos
        String greetingMessage = repository.getGreeting();
        
        // Paso 3: Actualizar el LiveData con el resultado
        // Esto notificará automáticamente a todos los observadores (UI)
        greeting.setValue(greetingMessage);
        
        // Paso 4: Finalizar estado de carga
        isLoading.setValue(false);
        
        // NOTA: En un caso real con operaciones asíncronas (red, DB), 
        // usarías Executors o Coroutines para no bloquear el hilo principal
    }}
    
    /**
     * Limpia recursos cuando el ViewModel es destruido
     * Sobrescribe este método si necesitas liberar recursos
     */
    @Override
    protected void onCleared() {{
        super.onCleared();
        // Aquí podrías cancelar operaciones en progreso, cerrar conexiones, etc.
    }}
}}
"""
        return code
    
    @staticmethod
    def generate_viewmodel_with_state(feature_name: str, package_name: str, uses_data_access: bool, architecture: str) -> str:
        """Generate ViewModel with StateFlow for improved/clean architecture (Java)"""
        
        constructor = ""
        repository_field = ""
        use_case_import = ""
        use_case_field = ""
        repository_imports = ""
        
        if architecture == "clean":
            # Clean Architecture uses UseCase instead of Repository
            use_case_import = f"import {package_name.rsplit('.', 1)[0]}.domain.{feature_name}UseCase;"
            use_case_field = f"    private final {feature_name}UseCase useCase;"
            repository_imports = f"""import {package_name.rsplit('.', 2)[0]}.data.{feature_name}Repository;
import {package_name.rsplit('.', 2)[0]}.data.{feature_name}RepositoryImpl;"""
            
            if uses_data_access:
                constructor = f"""    
    public {feature_name}ViewModel(@NonNull Application application) {{
        super(application);
        DataAccess dataAccess = DataAccess.getInstance(application);
        {feature_name}Repository repository = new {feature_name}RepositoryImpl(dataAccess);
        this.useCase = new {feature_name}UseCase(repository);
    }}"""
            else:
                constructor = f"""    
    public {feature_name}ViewModel(@NonNull Application application) {{
        super(application);
        {feature_name}Repository repository = new {feature_name}RepositoryImpl();
        this.useCase = new {feature_name}UseCase(repository);
    }}"""
        else:
            # Improved architecture uses Repository directly
            repository_field = f"    private final {feature_name}Repository repository;"
            repository_imports = f"""import {package_name.rsplit('.', 1)[0]}.data.{feature_name}Repository;
import {package_name.rsplit('.', 1)[0]}.data.{feature_name}RepositoryImpl;"""
            
            if uses_data_access:
                constructor = f"""    
    public {feature_name}ViewModel(@NonNull Application application) {{
        super(application);
        DataAccess dataAccess = DataAccess.getInstance(application);
        this.repository = new {feature_name}RepositoryImpl(dataAccess);
    }}"""
            else:
                constructor = f"""    
    public {feature_name}ViewModel(@NonNull Application application) {{
        super(application);
        this.repository = new {feature_name}RepositoryImpl();
    }}"""
        
        code = f"""package {package_name};

import android.app.Application;
import androidx.annotation.NonNull;
import androidx.lifecycle.AndroidViewModel;
{repository_imports}
{use_case_import}

public class {feature_name}ViewModel extends AndroidViewModel {{
    
{use_case_field}{repository_field}
    // State management with simple observable pattern
    private {feature_name}UiState currentState = {feature_name}UiState.Idle.INSTANCE;
    private StateChangeListener stateChangeListener;
    
    public interface StateChangeListener {{
        void onStateChanged({feature_name}UiState state);
    }}
{constructor}
    
    public {feature_name}UiState getCurrentState() {{
        return currentState;
    }}
    
    public void setStateChangeListener(StateChangeListener listener) {{
        this.stateChangeListener = listener;
    }}
    
    private void updateState({feature_name}UiState newState) {{
        this.currentState = newState;
        if (stateChangeListener != null) {{
            stateChangeListener.onStateChanged(newState);
        }}
    }}
    
    public void loadData() {{
        updateState({feature_name}UiState.Loading.INSTANCE);
        
        // TODO: Implement business logic
        try {{
            {"useCase.execute();" if architecture == "clean" else "repository.fetchData();"}
            updateState(new {feature_name}UiState.Success("Data loaded successfully"));
        }} catch (Exception e) {{
            updateState(new {feature_name}UiState.Error(e.getMessage()));
        }}
    }}
}}
"""
        return code
    
    @staticmethod
    def generate_repository_interface(feature_name: str, package_name: str) -> str:
        """Generate Repository Interface Java code"""
        
        code = f"""package {package_name};

/**
 * Repository Interface para la feature {feature_name}
 * 
 * El Repository es la capa de abstracción que se encarga de:
 * - Proveer datos a la capa de presentación (ViewModel)
 * - Decidir de dónde obtener los datos (API, Base de datos, caché)
 * - Implementar la lógica de negocio relacionada con datos
 * 
 * Usar una interfaz permite:
 * - Testear el ViewModel fácilmente (mocking)
 * - Cambiar la implementación sin afectar al ViewModel
 * - Aplicar Dependency Injection
 */
public interface {feature_name}Repository {{
    
    /**
     * Obtiene un mensaje de saludo
     * 
     * EJEMPLO FUNCIONAL: Este método retorna un saludo personalizado.
     * En una app real, podría:
     * - Consultar una API REST
     * - Leer de una base de datos local
     * - Usar SharedPreferences
     * - Combinar múltiples fuentes de datos
     * 
     * @return Mensaje de saludo para mostrar en la UI
     */
    String getGreeting();
    
    // TODO: Agrega más métodos según las necesidades de tu feature
    // Ejemplos:
    // User getUserById(int userId);
    // List<Item> getItems();
    // void saveData(Data data);
}}
"""
        return code
    
    @staticmethod
    def generate_repository_impl(feature_name: str, package_name: str, uses_data_access: bool) -> str:
        """Generate Repository Implementation Java code with functional example"""
        
        constructor = ""
        field = ""
        data_access_usage = ""
        
        if uses_data_access:
            field = "    // DataAccess para operaciones de base de datos o red\n    private final DataAccess dataAccess;\n"
            constructor = f"""    
    /**
     * Constructor con DataAccess
     * @param dataAccess Instancia de DataAccess para operaciones de datos
     */
    public {feature_name}RepositoryImpl(DataAccess dataAccess) {{
        this.dataAccess = dataAccess;
    }}"""
            data_access_usage = """        // Si necesitas usar DataAccess:
        // String userData = dataAccess.getUserName();
        // return "¡Hola " + userData + "! Bienvenido a " + featureName;"""
        else:
            constructor = f"""    
    /**
     * Constructor sin dependencias externas
     */
    public {feature_name}RepositoryImpl() {{
        // Inicializar sin dependencias externas
    }}"""
            data_access_usage = ""
        
        code = f"""package {package_name};

import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.Locale;

/**
 * Implementación del Repository para {feature_name}
 * 
 * Esta clase implementa la interfaz {feature_name}Repository y proporciona
 * la lógica real para obtener/guardar datos.
 * 
 * En una aplicación real, aquí harías:
 * - Llamadas a APIs REST (Retrofit, OkHttp)
 * - Consultas a base de datos local (Room, SQLite)
 * - Lecturas/escrituras en SharedPreferences
 * - Manejo de caché
 * - Transformación de datos (DTOs a modelos de dominio)
 */
public class {feature_name}RepositoryImpl implements {feature_name}Repository {{
    
{field}{constructor}
    
    /**
     * IMPLEMENTACIÓN FUNCIONAL: Obtiene un saludo personalizado
     * 
     * Este es un ejemplo completo y funcional que demuestra:
     * 1. Lógica de negocio (formato de hora, personalización)
     * 2. Generación dinámica de contenido
     * 3. Uso de recursos del sistema (fecha/hora)
     * 
     * En una app real, aquí podrías:
     * - Hacer una petición HTTP: api.getGreeting()
     * - Consultar BD: database.greetingDao().getGreeting()
     * - Leer preferencias: sharedPrefs.getString("greeting")
     * 
     * @return Mensaje de saludo personalizado con la hora actual
     */
    @Override
    public String getGreeting() {{
        // Obtener la hora actual
        SimpleDateFormat timeFormat = new SimpleDateFormat("HH:mm:ss", Locale.getDefault());
        String currentTime = timeFormat.format(new Date());
        
        // Determinar saludo según la hora del día
        int hour = new Date().getHours();
        String timeGreeting;
        
        if (hour >= 5 && hour < 12) {{
            timeGreeting = "Buenos días";
        }} else if (hour >= 12 && hour < 20) {{
            timeGreeting = "Buenas tardes";
        }} else {{
            timeGreeting = "Buenas noches";
        }}
        
        // Nombre de la feature para personalizar el mensaje
        String featureName = "{feature_name}";
        
{data_access_usage}
        
        // Construir mensaje completo
        String greeting = String.format(
            "%s! 👋\\n\\n" +
            "Bienvenido a la feature '%s'\\n\\n" +
            "Este es un ejemplo funcional del patrón MVVM:\\n" +
            "• Repository obtiene/genera datos\\n" +
            "• ViewModel gestiona el estado\\n" +
            "• Fragment/Activity muestra la UI\\n\\n" +
            "Hora actual: %s",
            timeGreeting,
            featureName,
            currentTime
        );
        
        return greeting;
        
        // EJEMPLO DE LLAMADA A API (comentado):
        /*
        try {{
            Response<Greeting> response = apiService.getGreeting().execute();
            if (response.isSuccessful() && response.body() != null) {{
                return response.body().getMessage();
            }}
        }} catch (IOException e) {{
            Log.e("{feature_name}Repository", "Error getting greeting", e);
            return "Error al obtener saludo: " + e.getMessage();
        }}
        */
        
        // EJEMPLO DE CONSULTA A BD (comentado):
        /*
        Greeting greeting = database.greetingDao().getLatestGreeting();
        return greeting != null ? greeting.getMessage() : "Sin saludos guardados";
        */
    }}
    
    // TODO: Implementa más métodos según necesites
    // Ejemplos:
    // public void saveGreeting(String greeting) {{ ... }}
    // public List<String> getAllGreetings() {{ ... }}
}}
"""
        return code
    
    @staticmethod
    def generate_ui_state(feature_name: str, package_name: str) -> str:
        """Generate UiState sealed class for Java"""
        
        code = f"""package {package_name};

/**
 * Represents the different states of the {feature_name} feature UI
 */
public abstract class {feature_name}UiState {{
    
    private {feature_name}UiState() {{}}
    
    /**
     * Initial idle state
     */
    public static class Idle extends {feature_name}UiState {{
        public static final Idle INSTANCE = new Idle();
        private Idle() {{}}
    }}
    
    /**
     * Loading state - operation in progress
     */
    public static class Loading extends {feature_name}UiState {{
        public static final Loading INSTANCE = new Loading();
        private Loading() {{}}
    }}
    
    /**
     * Success state - operation completed successfully
     */
    public static class Success extends {feature_name}UiState {{
        private final String message;
        
        public Success(String message) {{
            this.message = message;
        }}
        
        public String getMessage() {{
            return message;
        }}
    }}
    
    /**
     * Error state - operation failed
     */
    public static class Error extends {feature_name}UiState {{
        private final String errorMessage;
        
        public Error(String errorMessage) {{
            this.errorMessage = errorMessage;
        }}
        
        public String getErrorMessage() {{
            return errorMessage;
        }}
    }}
}}
"""
        return code
    
    @staticmethod
    def generate_use_case(feature_name: str, package_name: str) -> str:
        """Generate UseCase for Clean Architecture (Java)"""
        
        code = f"""package {package_name};

import {package_name.rsplit('.', 2)[0]}.data.{feature_name}Repository;

/**
 * Use case for {feature_name} business logic
 * Handles the main operation of the {feature_name} feature
 */
public class {feature_name}UseCase {{
    
    private final {feature_name}Repository repository;
    
    public {feature_name}UseCase({feature_name}Repository repository) {{
        this.repository = repository;
    }}
    
    /**
     * Executes the {feature_name} operation
     * @return Result of the operation
     */
    public void execute() {{
        // TODO: Implement use case logic
        // Validate input
        // Call repository
        // Transform data
        repository.fetchData();
    }}
}}
"""
        return code


class KotlinCodeGenerator:
    """Generates Kotlin code for Android features"""
    
    @staticmethod
    def generate_fragment(feature_name: str, package_name: str, base_class: str,
                         use_view_binding: bool, abstract_methods: List[Dict]) -> str:
        """Generate Fragment Kotlin code with functional MVVM example"""
        
        binding_field = ""
        binding_inflate = ""
        binding_cleanup = ""
        setup_ui_code = ""
        observe_code = ""
        
        if use_view_binding:
            binding_field = f"    private var binding: Fragment{feature_name}Binding? = null\n"
            binding_inflate = f"""        binding = Fragment{feature_name}Binding.inflate(inflater, container, false)
        return binding!!.root"""
            binding_cleanup = """
    override fun onDestroyView() {
        super.onDestroyView()
        binding = null
    }"""
            setup_ui_code = f"""        // FLUJO COMPLETO: Configurar listener del botón con ViewBinding
        binding?.button{feature_name}?.setOnClickListener {{
            // El Fragment NO maneja lógica, solo delega al ViewModel
            viewModel.loadGreeting()
        }}"""
            observe_code = f"""        // FLUJO COMPLETO: Observar cambios en el ViewModel
        // Este es el corazón del patrón MVVM: la UI reactiva
        
        // Observer 1: Observar el saludo
        viewModel.greeting.observe(viewLifecycleOwner) {{ greeting ->
            // Cada vez que el ViewModel actualiza el saludo,
            // este bloque se ejecuta automáticamente
            greeting?.let {{
                binding?.textView{feature_name}?.text = it
            }}
        }}
        
        // Observer 2: Observar estado de carga
        viewModel.isLoading.observe(viewLifecycleOwner) {{ isLoading ->
            binding?.button{feature_name}?.apply {{
                isEnabled = !isLoading
                text = if (isLoading) "Cargando..." else "Cargar Saludo"
            }}
        }}"""
        else:
            binding_inflate = f"        return inflater.inflate(R.layout.fragment_{feature_name.lower()}, container, false)"
            setup_ui_code = f"""        // FLUJO COMPLETO: Configurar listener con findViewById
        view.findViewById<View>(R.id.button{feature_name})?.setOnClickListener {{
            viewModel.loadGreeting()
        }}"""
            observe_code = f"""        // FLUJO COMPLETO: Observar cambios en el ViewModel
        viewModel.greeting.observe(viewLifecycleOwner) {{ greeting ->
            greeting?.let {{
                view.findViewById<TextView>(R.id.textView{feature_name})?.text = it
            }}
        }}
        
        viewModel.isLoading.observe(viewLifecycleOwner) {{ isLoading ->
            view.findViewById<View>(R.id.button{feature_name})?.isEnabled = !isLoading
        }}"""
        
        # Generate abstract method overrides
        abstract_overrides = ""
        if abstract_methods:
            abstract_overrides = "\n    // ==================== Abstract Method Implementations ====================\n"
            for method in abstract_methods:
                params = method['parameters']
                return_type = method['return_type']
                method_name = method['method_name']
                
                # Convert Java types to Kotlin
                return_type = return_type.replace("String", "String").replace("void", "Unit")
                
                return_statement = ""
                if return_type != "Unit":
                    if return_type == "Boolean":
                        return_statement = "\n        return false"
                    elif return_type in ["Int", "Long", "Short", "Byte"]:
                        return_statement = "\n        return 0"
                    elif return_type in ["Float", "Double"]:
                        return_statement = "\n        return 0.0"
                    else:
                        return_statement = "\n        return null"
                
                abstract_overrides += f"""    override fun {method_name}({params}): {return_type} {{
        // TODO: Implement {method_name}{return_statement}
    }}
    
"""
        
        code = f"""package {package_name}

import android.os.Bundle
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.TextView
import androidx.lifecycle.ViewModelProvider
{"import " + package_name.rsplit('.', 1)[0] + ".databinding.Fragment" + feature_name + "Binding" if use_view_binding else ""}

/**
 * Fragment para la feature {feature_name}
 * 
 * Este Fragment demuestra un FLUJO COMPLETO de MVVM en Kotlin:
 * 
 * ARQUITECTURA MVVM:
 * ```
 * ┌─────────────┐
 * │  Fragment   │ ← UI Layer (esta clase)
 * │  (View)     │   - Muestra datos
 * └──────┬──────┘   - Captura eventos
 *        │          - NO contiene lógica de negocio
 *        ↓
 * ┌─────────────┐
 * │  ViewModel  │ ← Presentation Layer
 * │             │   - Gestiona estado de la UI
 * └──────┬──────┘   - Prepara datos para mostrar
 *        │          - Sobrevive a rotaciones
 *        ↓
 * ┌─────────────┐
 * │ Repository  │ ← Data Layer
 * │             │   - Obtiene datos (API, DB, caché)
 * └─────────────┘   - Lógica de negocio de datos
 * ```
 * 
 * FLUJO DE DATOS:
 * 1. Usuario presiona botón → onClick()
 * 2. Fragment llama viewModel.loadGreeting()
 * 3. ViewModel llama repository.getGreeting()
 * 4. Repository obtiene/genera el saludo
 * 5. Repository retorna saludo al ViewModel
 * 6. ViewModel actualiza LiveData
 * 7. Fragment observa el cambio → actualiza UI automáticamente
 * 
 * VENTAJAS DE MVVM:
 * ✓ Separación de responsabilidades
 * ✓ Fácil de testear
 * ✓ Código maintainable
 * ✓ Reutilizable
 */
class {feature_name}Fragment : {base_class}() {{
    
{binding_field}    private lateinit var viewModel: {feature_name}ViewModel
    
    companion object {{
        /**
         * Factory method para crear instancias del Fragment
         * @return Nueva instancia de {feature_name}Fragment
         */
        fun newInstance() = {feature_name}Fragment().apply {{
            arguments = Bundle().apply {{
                // TODO: Puedes pasar argumentos aquí si lo necesitas
                // putString("key", "value")
            }}
        }}
    }}
    
    /**
     * Ciclo de vida: onCreate
     * Aquí inicializamos el ViewModel
     */
    override fun onCreate(savedInstanceState: Bundle?) {{
        super.onCreate(savedInstanceState)
        
        // Obtener/crear instancia del ViewModel
        // ViewModelProvider mantiene el mismo ViewModel incluso
        // si el Fragment se recrea (ej: rotación de pantalla)
        viewModel = ViewModelProvider(requireActivity())[{feature_name}ViewModel::class.java]
        
        arguments?.let {{
            // TODO: Recuperar argumentos si existen
            // val value = it.getString("key")
        }}
    }}
    
    /**
     * Ciclo de vida: onCreateView
     * Aquí inflamos el layout
     */
    override fun onCreateView(
        inflater: LayoutInflater,
        container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View? {{
{binding_inflate}
    }}
    
    /**
     * Ciclo de vida: onViewCreated
     * Aquí configuramos la UI y los observers
     */
    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {{
        super.onViewCreated(view, savedInstanceState)
        setupUI(view)
        setupObservers(view)
    }}
    
    /**
     * Configura los elementos de la UI
     * Aquí se setean los listeners de clicks, textos iniciales, etc.
     */
    private fun setupUI(view: View) {{
{setup_ui_code}
    }}
    
    /**
     * Configura los observers del ViewModel
     * 
     * CONCEPTO CLAVE: LiveData + Observer Pattern en Kotlin
     * - LiveData es "observable": notifica cuando cambia
     * - Lambda es el "observer": se ejecuta cuando hay cambios
     * - Lifecycle-aware: se activa/desactiva automáticamente
     * 
     * Ventajas en Kotlin:
     * ✓ Sintaxis concisa con lambdas
     * ✓ Null-safety con ?.let
     * ✓ Scope functions (apply, let, also)
     * ✓ Extension functions
     */
    private fun setupObservers(view: View) {{
{observe_code}
    }}{binding_cleanup}
{abstract_overrides}}}
"""
        return code
    
    @staticmethod
    def generate_activity(feature_name: str, package_name: str, base_class: str,
                         use_view_binding: bool, abstract_methods: List[Dict],
                         creates_fragment: bool = False) -> str:
        """Generate Activity Kotlin code"""
        
        binding_field = ""
        binding_inflate = ""
        
        if use_view_binding:
            binding_field = f"    private lateinit var binding: Activity{feature_name}Binding\n"
            binding_inflate = f"""        binding = Activity{feature_name}Binding.inflate(layoutInflater)
        setContentView(binding.root)"""
        else:
            binding_inflate = f"        setContentView(R.layout.activity_{feature_name.lower()})"
        
        # Generate abstract method overrides
        abstract_overrides = ""
        if abstract_methods:
            abstract_overrides = "\n    // Abstract method implementations\n"
            for method in abstract_methods:
                params = method['parameters']
                return_type = method['return_type']
                method_name = method['method_name']
                
                # Convert Java types to Kotlin
                return_type = return_type.replace("String", "String").replace("void", "Unit")
                
                return_statement = ""
                if return_type != "Unit":
                    if return_type == "Boolean":
                        return_statement = "\n        return false"
                    elif return_type in ["Int", "Long", "Short", "Byte"]:
                        return_statement = "\n        return 0"
                    elif return_type in ["Float", "Double"]:
                        return_statement = "\n        return 0.0"
                    else:
                        return_statement = "\n        return null"
                
                abstract_overrides += f"""    override fun {method_name}({params}): {return_type} {{
        // TODO: Implement {method_name}{return_statement}
    }}
    
"""
        
        # Generate Fragment setup code if Fragment is also being created
        fragment_setup = ""
        if creates_fragment:
            fragment_setup = f"""
        
        // Setup Fragment
        setupFragment(savedInstanceState)"""
        
        fragment_method = ""
        if creates_fragment:
            fragment_method = f"""
    
    /**
     * FLUJO COMPLETO: Activity muestra el Fragment
     * 
     * Este método demuestra cómo un Activity actúa como contenedor
     * y muestra un Fragment usando Kotlin idiomático:
     * 1. Verifica si ya existe una instancia del Fragment
     * 2. Si no existe (primera creación), crea una nueva instancia
     * 3. Usa FragmentManager con apply scope function
     * 
     * @param savedInstanceState Estado guardado (para verificar si es rotación)
     */
    private fun setupFragment(savedInstanceState: Bundle?) {{
        // Solo crear el Fragment si no existe (evitar recreación en rotación)
        savedInstanceState ?: run {{
            val fragment = {feature_name}Fragment.newInstance()
            
            // Usar FragmentTransaction con Kotlin idioms
            supportFragmentManager.beginTransaction().apply {{
                replace(R.id.fragment_container, fragment, "{feature_name}Fragment")
                commit()
            }}
        }}
        // Si savedInstanceState != null, el Fragment ya fue restaurado automáticamente
    }}"""
        
        code = f"""package {package_name}

import android.os.Bundle
import androidx.lifecycle.ViewModelProvider
{"import " + package_name + ".databinding.Activity" + feature_name + "Binding" if use_view_binding else ""}

class {feature_name}Activity : {base_class}() {{
    
{binding_field}    private lateinit var viewModel: {feature_name}ViewModel
    
    override fun onCreate(savedInstanceState: Bundle?) {{
        super.onCreate(savedInstanceState)
{binding_inflate}{fragment_setup}
        
        viewModel = ViewModelProvider(this)[{feature_name}ViewModel::class.java]
        setupObservers()
    }}
    
    private fun setupObservers() {{
        // TODO: Observe ViewModel LiveData
    }}{fragment_method}
{abstract_overrides}}}
"""
        return code
    
    @staticmethod
    def generate_viewmodel(feature_name: str, package_name: str, uses_data_access: bool) -> str:
        """Generate ViewModel Kotlin code with functional example"""
        
        constructor = ""
        repository_init = ""
        
        if uses_data_access:
            constructor = f"""
    /**
     * Inicialización del Repository con DataAccess
     */
    init {{
        val dataAccess = DataAccess.getInstance(application)
        repository = {feature_name}RepositoryImpl(dataAccess)
    }}"""
            repository_init = f"    private val repository: {feature_name}Repository"
        else:
            constructor = f"""
    /**
     * Inicialización del Repository sin DataAccess
     */
    init {{
        repository = {feature_name}RepositoryImpl()
    }}"""
            repository_init = f"    private val repository: {feature_name}Repository"
        
        code = f"""package {package_name}

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.MutableLiveData
import {package_name.rsplit('.', 1)[0]}.data.{feature_name}Repository
import {package_name.rsplit('.', 1)[0]}.data.{feature_name}RepositoryImpl

/**
 * ViewModel para la feature {feature_name}
 * 
 * Este ViewModel implementa el patrón MVVM y actúa como puente entre
 * la UI (Fragment/Activity) y los datos (Repository).
 * 
 * Responsabilidades:
 * - Gestionar el estado de la UI
 * - Realizar llamadas al Repository
 * - Exponer datos observables (LiveData) a la UI
 * - Sobrevivir a cambios de configuración
 * 
 * Uso desde un Fragment:
 * ```
 * viewModel.greeting.observe(viewLifecycleOwner) {{ greeting ->
 *     binding.textView.text = greeting
 * }}
 * 
 * binding.button.setOnClickListener {{
 *     viewModel.loadGreeting()
 * }}
 * ```
 */
class {feature_name}ViewModel(application: Application) : AndroidViewModel(application) {{
    
    // Repository para acceso a datos
{repository_init}
    
    // LiveData privado (mutable) para uso interno
    private val _greeting = MutableLiveData<String>()
    
    // LiveData público (inmutable) que observa la UI
    val greeting: MutableLiveData<String> = _greeting
    
    // Estado de carga
    private val _isLoading = MutableLiveData<Boolean>(false)
    val isLoading: MutableLiveData<Boolean> = _isLoading
{constructor}
    
    /**
     * FLUJO COMPLETO MVVM: Carga un saludo desde el Repository
     * 
     * Este método demuestra el flujo completo:
     * 1. Fragment/Activity llama a este método (onClick del botón)
     * 2. ViewModel marca estado como "cargando"
     * 3. ViewModel solicita datos al Repository
     * 4. Repository procesa/obtiene los datos
     * 5. ViewModel actualiza el LiveData
     * 6. Fragment/Activity observa el cambio → actualiza UI automáticamente
     * 
     * Este patrón se aplica a TODAS las operaciones en MVVM.
     */
    fun loadGreeting() {{
        // Paso 1: Indicar que estamos cargando
        _isLoading.value = true
        
        // Paso 2: Solicitar datos al Repository
        // El Repository maneja toda la lógica de obtención de datos
        val greetingMessage = repository.getGreeting()
        
        // Paso 3: Actualizar LiveData con el resultado
        // Esto notifica automáticamente a todos los observadores
        _greeting.value = greetingMessage
        
        // Paso 4: Finalizar carga
        _isLoading.value = false
        
        // NOTA: En operaciones asíncronas reales (red, DB), usarías:
        // viewModelScope.launch {{
        //     _isLoading.value = true
        //     try {{
        //         val result = withContext(Dispatchers.IO) {{
        //             repository.getGreeting()
        //         }}
        //         _greeting.value = result
        //     }} catch (e: Exception) {{
        //         _greeting.value = "Error: ${{e.message}}"
        //     }} finally {{
        //         _isLoading.value = false
        //     }}
        // }}
    }}
    
    /**
     * Limpia recursos cuando el ViewModel es destruido
     */
    override fun onCleared() {{
        super.onCleared()
        // Aquí podrías cancelar coroutines, cerrar conexiones, etc.
    }}
}}
"""
        return code
    
    @staticmethod
    def generate_viewmodel_with_state(feature_name: str, package_name: str, uses_data_access: bool, architecture: str) -> str:
        """Generate ViewModel with StateFlow for improved/clean architecture (Kotlin)"""
        
        constructor = ""
        repository_field = ""
        use_case_import = ""
        use_case_field = ""
        repository_imports = ""
        load_impl = ""
        
        if architecture == "clean":
            # Clean Architecture uses UseCase
            use_case_import = f"import {package_name.rsplit('.', 1)[0]}.domain.{feature_name}UseCase"
            use_case_field = f"    private val useCase: {feature_name}UseCase"
            repository_imports = f"""import {package_name.rsplit('.', 2)[0]}.data.{feature_name}Repository
import {package_name.rsplit('.', 2)[0]}.data.{feature_name}RepositoryImpl"""
            
            if uses_data_access:
                constructor = f"""
    init {{
        val dataAccess = DataAccess.getInstance(application)
        val repository = {feature_name}RepositoryImpl(dataAccess)
        useCase = {feature_name}UseCase(repository)
    }}"""
            else:
                constructor = f"""
    init {{
        val repository = {feature_name}RepositoryImpl()
        useCase = {feature_name}UseCase(repository)
    }}"""
            load_impl = "useCase.execute()"
        else:
            # Improved architecture uses Repository
            repository_field = f"    private val repository: {feature_name}Repository"
            repository_imports = f"""import {package_name.rsplit('.', 1)[0]}.data.{feature_name}Repository
import {package_name.rsplit('.', 1)[0]}.data.{feature_name}RepositoryImpl"""
            
            if uses_data_access:
                constructor = f"""
    init {{
        val dataAccess = DataAccess.getInstance(application)
        repository = {feature_name}RepositoryImpl(dataAccess)
    }}"""
            else:
                constructor = f"""
    init {{
        repository = {feature_name}RepositoryImpl()
    }}"""
            load_impl = "repository.fetchData()"
        
        code = f"""package {package_name}

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
{repository_imports}
{use_case_import}

class {feature_name}ViewModel(application: Application) : AndroidViewModel(application) {{
    
{use_case_field}{repository_field}
    
    // State management with StateFlow
    private val _uiState = MutableStateFlow<{feature_name}UiState>({feature_name}UiState.Idle)
    val uiState: StateFlow<{feature_name}UiState> = _uiState.asStateFlow(){constructor}
    
    fun loadData() {{
        _uiState.value = {feature_name}UiState.Loading
        
        // TODO: Implement business logic
        try {{
            {load_impl}
            _uiState.value = {feature_name}UiState.Success("Data loaded successfully")
        }} catch (e: Exception) {{
            _uiState.value = {feature_name}UiState.Error(e.message ?: "Unknown error")
        }}
    }}
}}
"""
        return code
    
    @staticmethod
    def generate_repository_interface(feature_name: str, package_name: str) -> str:
        """Generate Repository Interface Kotlin code"""
        
        code = f"""package {package_name}

/**
 * Repository Interface para la feature {feature_name}
 * 
 * El Repository es la capa que abstrae el acceso a datos:
 * - Provee datos al ViewModel
 * - Decide el origen de datos (API, DB, caché)
 * - Implementa lógica de negocio de datos
 * 
 * Ventajas de usar interface:
 * - Fácil testeo (mocking)
 * - Intercambiabilidad de implementaciones
 * - Inyección de dependencias
 */
interface {feature_name}Repository {{
    
    /**
     * Obtiene un mensaje de saludo
     * 
     * EJEMPLO FUNCIONAL: Este método retorna un saludo personalizado
     * En una app real podría:
     * - Consultar API REST (suspend fun + Retrofit)
     * - Leer de Room Database
     * - Usar DataStore/SharedPreferences
     * - Combinar múltiples fuentes
     * 
     * @return Mensaje de saludo para la UI
     */
    fun getGreeting(): String
    
    // TODO: Agrega más métodos según tu feature
    // suspend fun getUserById(userId: Int): User
    // suspend fun saveData(data: Data)
}}
"""
        return code
    
    @staticmethod
    def generate_repository_impl(feature_name: str, package_name: str, uses_data_access: bool) -> str:
        """Generate Repository Implementation Kotlin code with functional example"""
        
        constructor = ""
        data_access_comment = ""
        
        if uses_data_access:
            constructor = f"""/**
 * Implementación del Repository con DataAccess
 * @param dataAccess Instancia para operaciones de datos
 */
class {feature_name}RepositoryImpl(private val dataAccess: DataAccess) : {feature_name}Repository {{"""
            data_access_comment = """        // Si necesitas usar DataAccess:
        // val userData = dataAccess.getUserName()
        // return \\"¡Hola $userData! Bienvenido a $featureName\\"""""
        else:
            constructor = f"""/**
 * Implementación del Repository sin dependencias externas
 */
class {feature_name}RepositoryImpl : {feature_name}Repository {{"""
            data_access_comment = ""
        
        code = f"""package {package_name}

import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

{constructor}
    
    /**
     * IMPLEMENTACIÓN FUNCIONAL: Obtiene un saludo personalizado
     * 
     * Este ejemplo completo demuestra:
     * 1. Lógica de negocio (formato de hora)
     * 2. Generación dinámica de contenido
     * 3. Uso de recursos del sistema
     * 
     * En una app real, aquí harías:
     * - Petición HTTP: `suspend fun getGreeting() = api.getGreeting()`
     * - Consulta DB: `suspend fun getGreeting() = dao.getGreeting()`
     * - DataStore: `dataStore.data.map {{ it[GREETING_KEY] }}`
     * 
     * @return Mensaje de saludo personalizado
     */
    override fun getGreeting(): String {{
        // Obtener hora actual
        val currentTime = SimpleDateFormat("HH:mm:ss", Locale.getDefault())
            .format(Date())
        
        // Determinar saludo según la hora
        val hour = Date().hours
        val timeGreeting = when {{
            hour in 5..11 -> "Buenos días"
            hour in 12..19 -> "Buenas tardes"
            else -> "Buenas noches"
        }}
        
        // Nombre de la feature
        val featureName = "{feature_name}"
        
{data_access_comment}
        
        // Construir mensaje completo
        return \"\"\"
            $timeGreeting! 👋
            
            Bienvenido a la feature '$featureName'
            
            Este es un ejemplo funcional del patrón MVVM:
            • Repository obtiene/genera datos
            • ViewModel gestiona el estado
            • Fragment/Activity muestra la UI
            
            Hora actual: $currentTime
        \"\"\".trimIndent()
        
        // EJEMPLO DE SUSPEND FUN con Retrofit (comentado):
        /*
        suspend fun getGreeting(): String = withContext(Dispatchers.IO) {{
            try {{
                val response = apiService.getGreeting()
                if (response.isSuccessful) {{
                    response.body()?.message ?: "Sin mensaje"
                }} else {{
                    "Error: ${{response.code()}}"
                }}
            }} catch (e: Exception) {{
                "Error: ${{e.message}}"
            }}
        }}
        */
        
        // EJEMPLO con Room Database (comentado):
        /*
        suspend fun getGreeting(): String = withContext(Dispatchers.IO) {{
            database.greetingDao().getLatestGreeting()?.message
                ?: "Sin saludos guardados"
        }}
        */
    }}
    
    // TODO: Implementa más métodos
    // suspend fun saveGreeting(greeting: String) {{ dao.insert(greeting) }}
}}
"""
        return code
    
    @staticmethod
    def generate_ui_state(feature_name: str, package_name: str) -> str:
        """Generate UiState sealed class for Kotlin"""
        
        code = f"""package {package_name}

/**
 * Represents the different states of the {feature_name} feature UI
 */
sealed class {feature_name}UiState {{
    
    /**
     * Initial idle state
     */
    object Idle : {feature_name}UiState()
    
    /**
     * Loading state - operation in progress
     */
    object Loading : {feature_name}UiState()
    
    /**
     * Success state - operation completed successfully
     */
    data class Success(val message: String) : {feature_name}UiState()
    
    /**
     * Error state - operation failed
     */
    data class Error(val errorMessage: String) : {feature_name}UiState()
}}
"""
        return code
    
    @staticmethod
    def generate_use_case(feature_name: str, package_name: str) -> str:
        """Generate UseCase for Clean Architecture (Kotlin)"""
        
        code = f"""package {package_name}

import {package_name.rsplit('.', 2)[0]}.data.{feature_name}Repository

/**
 * Use case for {feature_name} business logic
 * Handles the main operation of the {feature_name} feature
 */
class {feature_name}UseCase(private val repository: {feature_name}Repository) {{
    
    /**
     * Executes the {feature_name} operation
     * @return Result of the operation
     */
    fun execute() {{
        // TODO: Implement use case logic
        // Validate input
        // Call repository
        // Transform data
        repository.fetchData()
    }}
}}
"""
        return code


class LayoutGenerator:
    """Generates XML layout files"""
    
    @staticmethod
    def generate_fragment_layout(feature_name: str) -> str:
        """Generate Fragment XML layout with TextView and Button"""
        layout_name = f"fragment_{feature_name.lower()}"
        
        xml = f"""<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    tools:context=".{feature_name}Fragment">

    <TextView
        android:id="@+id/textView{feature_name}"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="@string/{feature_name.lower()}_title"
        android:textSize="24sp"
        android:textStyle="bold"
        app:layout_constraintBottom_toTopOf="@+id/button{feature_name}"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toTopOf="parent"
        app:layout_constraintVertical_chainStyle="packed" />

    <Button
        android:id="@+id/button{feature_name}"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="@string/{feature_name.lower()}_button"
        app:layout_constraintBottom_toBottomOf="parent"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toBottomOf="@+id/textView{feature_name}" />

</androidx.constraintlayout.widget.ConstraintLayout>
"""
        return xml
    
    @staticmethod
    def generate_activity_layout(feature_name: str, contains_fragment: bool = False) -> str:
        """Generate Activity XML layout"""
        layout_name = f"activity_{feature_name.lower()}"
        
        if contains_fragment:
            # Layout con FragmentContainerView para alojar el Fragment
            xml = f"""<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    tools:context=".{feature_name}Activity">

    <!-- FragmentContainerView: Contenedor para el Fragment
         Este contenedor es donde el Activity mostrará el Fragment.
         El ID 'fragment_container' se usa en setupFragment() -->
    <androidx.fragment.app.FragmentContainerView
        android:id="@+id/fragment_container"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        tools:layout="@layout/fragment_{feature_name.lower()}" />

</androidx.constraintlayout.widget.ConstraintLayout>
"""
        else:
            # Layout básico sin Fragment
            xml = f"""<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    tools:context=".{feature_name}Activity">

    <TextView
        android:id="@+id/textView{feature_name}"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="@string/{feature_name.lower()}_activity_title"
        android:textSize="24sp"
        android:textStyle="bold"
        app:layout_constraintBottom_toTopOf="@+id/button{feature_name}"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toTopOf="parent"
        app:layout_constraintVertical_chainStyle="packed" />

    <Button
        android:id="@+id/button{feature_name}"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="@string/{feature_name.lower()}_activity_button"
        app:layout_constraintBottom_toBottomOf="parent"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toBottomOf="@+id/textView{feature_name}" />

</androidx.constraintlayout.widget.ConstraintLayout>
"""
        return xml


class AndroidFeatureGenerator:
    """Main orchestrator for Android feature generation"""
    
    def __init__(self):
        self.scanner = AbstractMethodScanner()
        self.java_generator = JavaCodeGenerator()
        self.kotlin_generator = KotlinCodeGenerator()
        self.project_analyzer = AndroidProjectAnalyzer()
        self.layout_generator = LayoutGenerator()
    
    @staticmethod
    def extract_package_from_path(output_dir: str, src_base: str = "java") -> Optional[str]:
        """
        Extract package name from output directory path
        
        Args:
            output_dir: The output directory path
            src_base: 'java' or 'kotlin' to determine source root
            
        Returns:
            Package name or None
        """
        # Normalize path
        norm_path = os.path.normpath(output_dir)
        
        # Look for src/main/java or src/main/kotlin in the path
        patterns = [
            f"src{os.sep}main{os.sep}{src_base}",
            f"src{os.sep}main{os.sep}kotlin",
            f"src{os.sep}main{os.sep}java"
        ]
        
        for pattern in patterns:
            if pattern in norm_path:
                # Split the path and take everything after the pattern
                parts = norm_path.split(pattern)
                if len(parts) > 1:
                    # Get the package path (everything after src/main/java)
                    package_path = parts[1].strip(os.sep)
                    # Convert path separators to dots
                    package_name = package_path.replace(os.sep, '.')
                    return package_name
        
        return None
    
    def run(self):
        """Main execution flow"""
        # Step 0: Select UI language
        ui_lang = questionary.select(
            "Select your language / Selecciona tu idioma:",
            choices=[
                questionary.Choice("English 🇺🇸", value="en"),
                questionary.Choice("Español 🇲🇽", value="es")
            ]
        ).ask()
        
        if ui_lang is None:
            return
        
        lang = LANG[ui_lang]
        
        print("\n" + "="*60)
        print(f"  🎮 {lang['title']}")
        print(f"  {lang['subtitle']}")
        print("  ")
        print("  Created by: Gabo Rohez | v1.3.2")
        print("="*60 + "\n")
        
        # Check if we're in an Android project
        if self.project_analyzer.is_android_project():
            project_info = self.project_analyzer.get_project_info()
            print(f"✓ {lang['android_detected']}")
            print(f"  {lang['root']}: {project_info['project_root']}")
            if project_info['package_name']:
                print(f"  {lang['package']}: {project_info['package_name']}")
            print()
        
        # Step 1: Select programming language
        language = questionary.select(
            lang['language_prompt'],
            choices=[
                "Java",
                "Kotlin"
            ]
        ).ask()
        
        if language is None:
            return
        
        file_extension = ".java" if language == "Java" else ".kt"
        generator = self.java_generator if language == "Java" else self.kotlin_generator
        
        # Step 2: Feature name
        feature_name = questionary.text(
            lang['feature_name'],
            validate=lambda text: len(text) > 0
        ).ask()
        
        if feature_name is None:
            return
        
        # Step 3: Architecture selection
        architecture = questionary.select(
            lang['architecture'],
            choices=[
                questionary.Choice(lang['arch_basic'], value="basic"),
                questionary.Choice(lang['arch_improved'], value="improved"),
                questionary.Choice(lang['arch_clean'], value="clean")
            ]
        ).ask()
        
        if architecture is None:
            return
        
        # Step 4: Component type
        component_type = questionary.select(
            lang['components'],
            choices=[
                lang['comp_fragment'],
                lang['comp_activity'],
                lang['comp_both']
            ]
        ).ask()
        
        if component_type is None:
            return
        
        # Step 4: Base class for Fragment
        fragment_base = None
        fragment_abstract_methods = []
        if "Fragment" in component_type:
            # Try to find custom Fragment classes in the project
            found_fragments = []
            if self.project_analyzer.is_android_project():
                found_fragments = self.project_analyzer.find_base_classes("Fragment", language)
            
            if found_fragments:
                print(f"\n✓ {len(found_fragments)} {lang['custom_fragments_found']}")
                
                # Prepare choices with standard options + found classes
                choices = ["Fragment", "DialogFragment", "BottomSheetDialogFragment", "---"]
                for frag in found_fragments:
                    choices.append(f"{frag['name']} ({frag['package']})")
                choices.append(lang['other_manual'])
                
                selection = questionary.select(
                    lang['fragment_extends'],
                    choices=choices
                ).ask()
                
                if selection is None:
                    return
                
                if selection == lang['other_manual']:
                    fragment_base = questionary.text(
                        lang['base_class_name'],
                        default="Fragment"
                    ).ask()
                elif selection == "---":
                    # Separator, ask again
                    fragment_base = "Fragment"
                elif selection in ["Fragment", "DialogFragment", "BottomSheetDialogFragment"]:
                    fragment_base = selection
                else:
                    # Extract class name from selection
                    fragment_base = selection.split(" (")[0]
                    # Find the full info
                    selected_frag = next(f for f in found_fragments if f['name'] == fragment_base)
                    
                    # Automatically scan for abstract methods
                    print(f"  {lang['analyzing']} {selected_frag['path']}...")
                    if language == "Java":
                        fragment_abstract_methods = self.scanner.scan_java_file(selected_frag['path'])
                    else:
                        fragment_abstract_methods = self.scanner.scan_kotlin_file(selected_frag['path'])
                    
                    if fragment_abstract_methods:
                        print(f"  ✓ {len(fragment_abstract_methods)} {lang['abstract_methods_found']}")
            else:
                # No custom classes found, use simple text input
                fragment_base = questionary.text(
                    lang['fragment_extends_manual'],
                    default="Fragment"
                ).ask()
                
                if fragment_base is None:
                    return
                
                # Check if custom base class
                if fragment_base not in ["Fragment", "DialogFragment", "BottomSheetDialogFragment"]:
                    custom = questionary.confirm(
                        lang['is_custom_class'].format(fragment_base),
                        default=True
                    ).ask()
                    
                    if custom:
                        file_path = questionary.path(
                            lang['file_path'].format(fragment_base, file_extension),
                            only_directories=False
                        ).ask()
                        
                        if file_path and os.path.exists(file_path):
                            if language == "Java":
                                fragment_abstract_methods = self.scanner.scan_java_file(file_path)
                            else:
                                fragment_abstract_methods = self.scanner.scan_kotlin_file(file_path)
                            
                            if fragment_abstract_methods:
                                print(f"\n✓ {len(fragment_abstract_methods)} {lang['abstract_methods_found']}")
        
        # Step 5: Base class for Activity
        activity_base = None
        activity_abstract_methods = []
        if "Activity" in component_type:
            # Try to find custom Activity classes in the project
            found_activities = []
            if self.project_analyzer.is_android_project():
                found_activities = self.project_analyzer.find_base_classes("Activity", language)
            
            if found_activities:
                print(f"\n✓ {len(found_activities)} {lang['custom_activities_found']}")
                
                # Prepare choices with standard options + found classes
                choices = ["Activity", "AppCompatActivity", "FragmentActivity", "---"]
                for act in found_activities:
                    choices.append(f"{act['name']} ({act['package']})")
                choices.append(lang['other_manual'])
                
                selection = questionary.select(
                    lang['activity_extends'],
                    choices=choices
                ).ask()
                
                if selection is None:
                    return
                
                if selection == lang['other_manual']:
                    activity_base = questionary.text(
                        lang['base_class_name'],
                        default="AppCompatActivity"
                    ).ask()
                elif selection == "---":
                    # Separator, ask again
                    activity_base = "AppCompatActivity"
                elif selection in ["Activity", "AppCompatActivity", "FragmentActivity"]:
                    activity_base = selection
                else:
                    # Extract class name from selection
                    activity_base = selection.split(" (")[0]
                    # Find the full info
                    selected_act = next(a for a in found_activities if a['name'] == activity_base)
                    
                    # Automatically scan for abstract methods
                    print(f"  {lang['analyzing']} {selected_act['path']}...")
                    if language == "Java":
                        activity_abstract_methods = self.scanner.scan_java_file(selected_act['path'])
                    else:
                        activity_abstract_methods = self.scanner.scan_kotlin_file(selected_act['path'])
                    
                    if activity_abstract_methods:
                        print(f"  ✓ {len(activity_abstract_methods)} {lang['abstract_methods_found']}")
            else:
                # No custom classes found, use simple text input
                activity_base = questionary.text(
                    lang['activity_extends_manual'],
                    default="AppCompatActivity"
                ).ask()
                
                if activity_base is None:
                    return
                
                # Check if custom base class
                if activity_base not in ["Activity", "AppCompatActivity", "FragmentActivity"]:
                    custom = questionary.confirm(
                        lang['is_custom_class'].format(activity_base),
                        default=True
                    ).ask()
                    
                    if custom:
                        file_path = questionary.path(
                            lang['file_path'].format(activity_base, file_extension),
                            only_directories=False
                        ).ask()
                        
                        if file_path and os.path.exists(file_path):
                            if language == "Java":
                                activity_abstract_methods = self.scanner.scan_java_file(file_path)
                            else:
                                activity_abstract_methods = self.scanner.scan_kotlin_file(file_path)
                            
                            if activity_abstract_methods:
                                print(f"\n✓ {len(activity_abstract_methods)} {lang['abstract_methods_found']}")
        
        # Step 6: ViewBinding
        use_view_binding = questionary.confirm(
            lang['viewbinding'],
            default=True
        ).ask()
        
        # Step 7: DataAccess
        uses_data_access = questionary.confirm(
            lang['dataaccess'],
            default=False
        ).ask()
        
        # Step 8: Package name
        default_package = None
        if self.project_analyzer.is_android_project() and self.project_analyzer.package_name:
            # Suggest package with features subdirectory
            default_package = f"{self.project_analyzer.package_name}.features.{feature_name.lower()}"
            print(f"\n✓ {lang['suggested_package']}: {default_package}")
        
        package_name = questionary.text(
            lang['package_name'],
            default=default_package if default_package else "",
            validate=lambda text: len(text) > 0 and '.' in text
        ).ask()
        
        if package_name is None:
            return
        
        # Step 9: Output directory
        default_output_dir = None
        if self.project_analyzer.is_android_project():
            suggested_path = self.project_analyzer.suggest_feature_path(feature_name)
            if suggested_path:
                default_output_dir = suggested_path
                print(f"\n✓ {lang['suggested_folder']}: {suggested_path}")
        
        if default_output_dir and questionary.confirm(
            lang['use_suggested'],
            default=True
        ).ask():
            output_dir = default_output_dir
            # Create directory if it doesn't exist
            os.makedirs(output_dir, exist_ok=True)
        else:
            output_dir = questionary.path(
                lang['output_dir'],
                only_directories=True
            ).ask()
        
        if output_dir is None or not os.path.exists(output_dir):
            print(f"\n❌ {lang['invalid_directory']}")
            return
        
        # Extract package name from output directory path
        src_base = "kotlin" if language == "Kotlin" else "java"
        extracted_package = self.extract_package_from_path(output_dir, src_base)
        
        if extracted_package:
            package_name = extracted_package
            print(f"\n✓ {lang['package_extracted']}: {package_name}")
        else:
            # Fallback to the manual input if extraction fails
            print(f"\n⚠️  {lang['package_extraction_failed']}: {package_name}")
        
        # Create data subfolder for Repository files
        data_dir = os.path.join(output_dir, "data")
        os.makedirs(data_dir, exist_ok=True)
        
        # Create ui/ folder for ALL architectures (v1.3.1 change)
        ui_dir = os.path.join(output_dir, "ui")
        os.makedirs(ui_dir, exist_ok=True)
        
        # Create domain/ folder only for clean architecture
        domain_dir = None
        if architecture == "clean":
            domain_dir = os.path.join(output_dir, "domain")
            os.makedirs(domain_dir, exist_ok=True)
        
        # Adjust package names - all architectures now use ui/ subfolder
        ui_package = f"{package_name}.ui"
        data_package = f"{package_name}.data"
        domain_package = f"{package_name}.domain" if architecture == "clean" else None
        
        # Find layout directory (res/layout)
        layout_dir = None
        if self.project_analyzer.is_android_project() and self.project_analyzer.project_root:
            # Try to find res/layout directory
            potential_layout_dirs = [
                os.path.join(self.project_analyzer.project_root, "app", "src", "main", "res", "layout"),
                os.path.join(self.project_analyzer.project_root, "src", "main", "res", "layout")
            ]
            for potential_dir in potential_layout_dirs:
                if os.path.exists(potential_dir):
                    layout_dir = potential_dir
                    break
        
        # Generate files
        print("\n" + "="*60)
        print(f"  {lang['generating']}")
        print("="*60 + "\n")
        
        files_created = []
        
        # Generate Fragment
        if fragment_base:
            fragment_code = generator.generate_fragment(
                feature_name, ui_package, fragment_base, 
                use_view_binding, fragment_abstract_methods
            )
            fragment_path = os.path.join(ui_dir, f"{feature_name}Fragment{file_extension}")
            with open(fragment_path, 'w', encoding='utf-8') as f:
                f.write(fragment_code)
            files_created.append(fragment_path)
            print(f"✓ {lang['fragment_created']}: ui/{feature_name}Fragment{file_extension}")
            
            # Generate Fragment Layout XML
            if layout_dir:
                fragment_layout_xml = self.layout_generator.generate_fragment_layout(feature_name)
                fragment_layout_path = os.path.join(layout_dir, f"fragment_{feature_name.lower()}.xml")
                with open(fragment_layout_path, 'w', encoding='utf-8') as f:
                    f.write(fragment_layout_xml)
                files_created.append(fragment_layout_path)
                print(f"✓ {lang['fragment_layout_created']}: fragment_{feature_name.lower()}.xml")
            else:
                print(f"⚠️  {lang['layout_not_found']}")
        
        # Generate Activity
        if activity_base:
            # Check if Fragment is also being created
            creates_fragment = (fragment_base is not None)
            
            activity_code = generator.generate_activity(
                feature_name, ui_package, activity_base,
                use_view_binding, activity_abstract_methods, creates_fragment
            )
            activity_path = os.path.join(ui_dir, f"{feature_name}Activity{file_extension}")
            with open(activity_path, 'w', encoding='utf-8') as f:
                f.write(activity_code)
            files_created.append(activity_path)
            print(f"✓ {lang['activity_created']}: ui/{feature_name}Activity{file_extension}")
            
            if creates_fragment:
                print(f"  → {lang['activity_setup_fragment']} {feature_name}Fragment")
            
            # Generate Activity Layout XML
            if layout_dir:
                activity_layout_xml = self.layout_generator.generate_activity_layout(feature_name, creates_fragment)
                activity_layout_path = os.path.join(layout_dir, f"activity_{feature_name.lower()}.xml")
                with open(activity_layout_path, 'w', encoding='utf-8') as f:
                    f.write(activity_layout_xml)
                files_created.append(activity_layout_path)
                print(f"✓ {lang['activity_layout_created']}: activity_{feature_name.lower()}.xml")
                
                if creates_fragment:
                    print(f"  → {lang['layout_includes_container']}")
            else:
                print(f"⚠️  {lang['layout_not_found']}")
        
        # Generate ViewModel
        if architecture == "basic":
            viewmodel_code = generator.generate_viewmodel(feature_name, ui_package, uses_data_access)
        else:  # improved or clean
            viewmodel_code = generator.generate_viewmodel_with_state(feature_name, ui_package, uses_data_access, architecture)
        
        viewmodel_path = os.path.join(ui_dir, f"{feature_name}ViewModel{file_extension}")
        with open(viewmodel_path, 'w', encoding='utf-8') as f:
            f.write(viewmodel_code)
        files_created.append(viewmodel_path)
        print(f"✓ {lang['viewmodel_created']}: ui/{feature_name}ViewModel{file_extension}")
        
        # Generate UiState for improved and clean architectures
        if architecture in ["improved", "clean"]:
            ui_state_code = generator.generate_ui_state(feature_name, ui_package)
            ui_state_path = os.path.join(ui_dir, f"{feature_name}UiState{file_extension}")
            with open(ui_state_path, 'w', encoding='utf-8') as f:
                f.write(ui_state_code)
            files_created.append(ui_state_path)
            print(f"✓ {lang['uistate_created']}: ui/{feature_name}UiState{file_extension}")
        
        # Generate UseCase for clean architecture
        if architecture == "clean":
            use_case_code = generator.generate_use_case(feature_name, domain_package)
            use_case_path = os.path.join(domain_dir, f"{feature_name}UseCase{file_extension}")
            with open(use_case_path, 'w', encoding='utf-8') as f:
                f.write(use_case_code)
            files_created.append(use_case_path)
            print(f"✓ {lang['usecase_created']}: domain/{feature_name}UseCase{file_extension}")
        
        # Generate Repository Interface (in data folder)
        repo_interface_code = generator.generate_repository_interface(feature_name, data_package)
        repo_interface_path = os.path.join(data_dir, f"{feature_name}Repository{file_extension}")
        with open(repo_interface_path, 'w', encoding='utf-8') as f:
            f.write(repo_interface_code)
        files_created.append(repo_interface_path)
        print(f"✓ {lang['repository_created']}: data/{feature_name}Repository{file_extension}")
        
        # Generate Repository Implementation (in data folder)
        repo_impl_code = generator.generate_repository_impl(feature_name, data_package, uses_data_access)
        repo_impl_path = os.path.join(data_dir, f"{feature_name}RepositoryImpl{file_extension}")
        with open(repo_impl_path, 'w', encoding='utf-8') as f:
            f.write(repo_impl_code)
        files_created.append(repo_impl_path)
        print(f"✓ {lang['repository_impl_created']}: data/{feature_name}RepositoryImpl{file_extension}")
        
        # Summary
        print("\n" + "="*60)
        success_msg = f"Feature '{feature_name}' {lang['success'].lower()}" if ui_lang == 'en' else lang['success'].replace('generada', f"'{feature_name}' generada")
        print(f"  ✅ {success_msg}")
        print("="*60)
        print(f"\n{lang['architecture_label']}: {architecture.upper()}")
        print(f"{lang['language_label']}: {language}")
        print(f"{lang['files_created']}: {len(files_created)}")
        print(f"ViewBinding: {lang['yes'] if use_view_binding else lang['no']}")
        print(f"DataAccess: {lang['yes'] if uses_data_access else lang['no']}")
        print(f"\n{lang['location']}: {output_dir}")
        if layout_dir:
            print(f"Layouts: {layout_dir}")
        
        # Show folder structure based on architecture
        if architecture == "basic":
            print(f"\n{lang['generated_structure']}:")
            print(f"  ├── ui/")
            print(f"  │   ├── {feature_name}Fragment/Activity{file_extension}")
            print(f"  │   └── {feature_name}ViewModel{file_extension}")
            print(f"  └── data/")
            print(f"      ├── {feature_name}Repository{file_extension}")
            print(f"      └── {feature_name}RepositoryImpl{file_extension}")
        elif architecture == "improved":
            print(f"\n{lang['generated_structure']}:")
            print(f"  ├── ui/")
            print(f"  │   ├── {feature_name}Fragment/Activity{file_extension}")
            print(f"  │   ├── {feature_name}ViewModel{file_extension}")
            print(f"  │   └── {feature_name}UiState{file_extension}")
            print(f"  └── data/")
            print(f"      ├── {feature_name}Repository{file_extension}")
            print(f"      └── {feature_name}RepositoryImpl{file_extension}")
        else:  # clean
            print(f"\n{lang['generated_structure']}:")
            print(f"  ├── ui/")
            print(f"  │   ├── {feature_name}Fragment/Activity{file_extension}")
            print(f"  │   ├── {feature_name}ViewModel{file_extension}")
            print(f"  │   └── {feature_name}UiState{file_extension}")
            print(f"  ├── domain/")
            print(f"  │   └── {feature_name}UseCase{file_extension}")
            print(f"  └── data/")
            print(f"      ├── {feature_name}Repository{file_extension}")
            print(f"      └── {feature_name}RepositoryImpl{file_extension}")


def main():
    """Entry point"""
    try:
        generator = AndroidFeatureGenerator()
        generator.run()
    except KeyboardInterrupt:
        print("\n\n❌ Operación cancelada por el usuario.")
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
