#!/usr/bin/env python3
"""Phase 2C: Python inventory with dynamic interfaces.
Scans KING-WEN-I-CHING-IMMUTABLE-TABLES/src for all callable and structural interfaces."""

import os
import ast
import inspect
import sys
from dataclasses import dataclass, field
from typing import Any

REPO = 'C:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES'

# In-scope directories for Phase 2C
IN_SCOPE = [
    'scripts',
    'scripts/evaluation',
    'src',
    'src/openjarvis',
    'src/openjarvis/hermes_bridge',
    'src/openjarvis/memory_card_adapter',
    'src/openjarvis/runtime',
    'src/openjarvis/core',
    'src/openjarvis/event',
    'src/openjarvis/speech',
    'src/openjarvis/cli',
    'src/openjarvis/tools',
    'src/openjarvis/blueprints',
    'src/openjarvis/routing',
    'src/openjarvis/emotion',
    'src/openjarvis/learn',
    'src/openjarvis/blueprints',
    'src/openjarvis/memory_card_adapter',
]

# Source directories to ignore
IGNORE_DIRS = {'.git', 'node_modules', '.venv', '__pycache__', '.pytest_cache', '.mypy_cache', '.hermes', 'dist', 'build'}

@dataclass
class PythonModule:
    path: str
    module_name: str
    package: str
    imports: list
    constants: list
    functions: list
    classes: list
    dynamic_interfaces: list
    file_size: int

@dataclass
class FunctionInfo:
    name: str
    qualified_name: str
    signature: str
    annotations: dict
    defaults: dict
    decorators: list
    is_async: bool
    source_lines: int
    callers: list

@dataclass
class ClassInfo:
    name: str
    bases: list
    methods: list
    attributes: list
    is_dataclass: bool
    is_protocol: bool
    is_abc: bool
    decorators: list

@dataclass
class FieldInfo:
    name: str
    type_hint: str
    default: str
    is_required: bool

@dataclass
class PydanticModelInfo:
    name: str
    fields: list
    aliases: list
    validators: list
    serialization: dict

@dataclass
class EnumInfo:
    name: str
    members: list
    values: list
    consumers: list

@dataclass
class TypedDictInfo:
    name: str
    keys: list
    required: dict
    value_types: dict

@dataclass
class CLIConfig:
    name: str
    args: list
    dispatch_targets: list
    env_vars: list
    fallback_behavior: str

@dataclass
class Package:
    """Python package directory wrapper."""
    name: str
    path: str
    modules: list
    submodules: list

def extract_imports(tree, module_path):
    """Extract import statements from AST."""
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(f"import {alias.name}")
            else:
                if node.module:
                    imports.append(f"from {node.module} import {', '.join(alias.name for alias in node.names)}")
    return imports

def analyze_module(filepath):
    """Analyze a Python module and return its structural info."""
    result = {
        'path': filepath,
        'module_name': os.path.splitext(os.path.basename(filepath))[0],
        'package': '',
        'imports': [],
        'constants': [],
        'functions': [],
        'classes': [],
        'dynamic_interfaces': [],
        'file_size': 0,
    }
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            source = f.read()
    except Exception as e:
        return None
    
    result['file_size'] = len(source.encode('utf-8'))
    
    try:
        tree = ast.parse(source)
    except SyntaxError as e:
        return None
    
    # Determine package
    rel_path = os.path.relpath(filepath, REPO)
    parts = rel_path.split(os.sep)
    if len(parts) > 1:
        result['package'] = parts[0]
    
    # Extract imports
    result['imports'] = extract_imports(tree, filepath)
    
    # Extract constants (module-level assignments to simple names)
    for node in tree.body:
        if isinstance(node, ast.Assign):
            if isinstance(node.value, (ast.Constant, ast.Name)):
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        result['constants'].append(target.id)
        elif isinstance(node, ast.AnnAssign):
            if isinstance(node.target, ast.Name):
                result['constants'].append(node.target.id)
    
    # Extract functions
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            sig = ast.unparse(node)
            annotations = {}
            defaults = {}
            if hasattr(node.args, 'annotations') and node.args.annotations:
                for i, arg in enumerate(node.args.args):
                    if arg.annotation:
                        annotations[arg.arg] = ast.unparse(arg.annotation)
            if node.args.kw_defaults:
                for i, arg in enumerate(node.args.kwonlyargs):
                    if arg.annotation:
                        annotations[arg.arg] = ast.unparse(arg.annotation)
            for i, arg in enumerate(node.args.kwonlyargs):
                if arg.annotation:
                    annotations[arg.arg] = ast.unparse(arg.annotation)
            if node.args.defaults:
                for i, default in enumerate(node.args.defaults):
                    defaults[f"arg_{i}"] = ast.unparse(default)
            
            result['functions'].append({
                'name': node.name,
                'qualified_name': f"{result['package']}.{node.name}" if result['package'] else node.name,
                'signature': sig,
                'annotations': annotations,
                'defaults': defaults,
                'decorators': [ast.unparse(d) for d in node.decorator_list],
                'is_async': isinstance(node, ast.AsyncFunctionDef),
                'source_lines': node.end_lineno - node.lineno + 1 if node.end_lineno else 1,
            })
    
    # Extract classes
    for node in tree.body:
        if isinstance(node, ast.ClassDef):
            bases = []
            for base in node.bases:
                if isinstance(base, ast.Name):
                    bases.append(base.id)
                elif isinstance(base, ast.Attribute):
                    bases.append(ast.unparse(base))
            
            methods = []
            attributes = []
            for item in node.body:
                if isinstance(item, ast.FunctionDef):
                    methods.append(item.name)
                elif isinstance(item, ast.Assign):
                    if isinstance(item.targets[0], ast.Name):
                        attributes.append(item.targets[0].id)
            
            # Check for dataclass decorator
            is_dataclass = any(
                isinstance(d, ast.Name) and d.id == 'dataclass' for d in node.decorator_list
            )
            # Check for Protocol
            is_protocol = isinstance(node, ast.ClassDef) and node.bases and any(
                isinstance(b, ast.Name) and b.id == 'Protocol' for b in node.bases
            )
            is_abc = any(
                isinstance(b, ast.Name) and b.id in ('ABC', 'Protocol') for b in node.bases
            )
            # Special case: enum classes
            is_enum = isinstance(node, ast.ClassDef) and any(
                isinstance(b, ast.Name) and b.id == 'Enum' for b in node.bases
            )
            
            result['classes'].append({
                'name': node.name,
                'bases': bases,
                'methods': methods,
                'attributes': attributes,
                'is_dataclass': is_dataclass,
                'is_protocol': is_protocol,
                'is_abc': is_abc,
                'is_enum': is_enum,
                'decorators': [ast.unparse(d) for d in node.decorator_list],
            })
    
    # Dynamic interfaces (detection heuristics)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if 'getattr' in ast.unparse(node).lower():
                    result['dynamic_interfaces'].append(f"dynamic_import: {alias.name}")
        if isinstance(node, ast.Attribute):
            if isinstance(node.value, ast.Name) and node.attr in ('getattr', 'setattr', 'hasattr'):
                result['dynamic_interfaces'].append(f"reflection: {node.attr}")
    
    # Check for **kwargs in signature
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            for arg in node.args.args:
                if arg.annotation and 'Any' in ast.unparse(arg.annotation):
                    result['dynamic_interfaces'].append(f"dynamic_type: {node.name}() -> Any")
            if node.args.vararg:
                result['dynamic_interfaces'].append(f"**kwargs: {ast.unparse(node.args.vararg)}")
            if node.args.kwarg:
                result['dynamic_interfaces'].append(f"**kwargs: {ast.unparse(node.args.kwarg)}")
    
    return result

def find_python_modules(root_dir):
    """Find all Python modules in the repository."""
    modules = []
    for dirpath, dirnames, filenames in os.walk(root_dir):
        # Skip ignored directories
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
        
        for filename in filenames:
            if filename.endswith('.py'):
                filepath = os.path.join(dirpath, filename)
                full_path = os.path.join(root_dir, filepath)
                if os.path.exists(full_path):
                    info = analyze_module(full_path)
                    if info:
                        modules.append(info)
    return modules

def main():
    print("Phase 2C: Python Source Inventory")
    print("=" * 60)
    print(f"Scanning: {REPO}")
    print(f"Scan date: 2026-11-13")
    print()
    
    # Get all Python modules (excluding test and cache dirs)
    python_files = []
    for root, dirs, files in os.walk(REPO):
        # Skip ignored directories
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]
        for f in files:
            if f.endswith('.py'):
                full = os.path.join(root, f)
                rel = os.path.relpath(full, REPO)
                python_files.append(rel)
    
    print(f"Total Python files scanned: {len(python_files)}")
    print()
    
    # Analyze each module
    modules = []
    for filepath in python_files:
        full_path = os.path.join(REPO, filepath)
        if os.path.exists(full_path):
            info = analyze_module(full_path)
            if info:
                modules.append(info)
    
    print(f"Analyzed modules: {len(modules)}")
    print()
    
    # Summary statistics
    total_functions = sum(len(m['functions']) for m in modules)
    total_classes = sum(len(m['classes']) for m in modules)
    total_dynamic = sum(len(m['dynamic_interfaces']) for m in modules)
    
    print("=== SUMMARY ===")
    print(f"Total modules: {len(modules)}")
    print(f"Total functions: {total_functions}")
    print(f"Total classes: {total_classes}")
    print(f"Total dynamic interfaces: {total_dynamic}")
    print()
    
    # Print first 20 modules with details
    print("=== MODULE DETAILS (first 20) ===")
    for mod in modules[:20]:
        print(f"\n  Module: {mod['module_name']} ({mod['path']})")
        print(f"    Imports: {len(mod['imports'])}")
        for imp in mod['imports'][:5]:
            print(f"      - {imp}")
        if len(mod['imports']) > 5:
            print(f"      ... (+{len(mod['imports'])-5} more)")
        print(f"    Functions: {len(mod['functions'])}")
        for fn in mod['functions'][:3]:
            print(f"      - {fn['name']}{fn['signature'][:80]}")
        if len(mod['functions']) > 3:
            print(f"      ... (+{len(mod['functions'])-3} more)")
        print(f"    Classes: {len(mod['classes'])}")
        for cls in mod['classes'][:2]:
            print(f"      - {cls['name']} (bases: {cls['bases']}, methods: {len(cls['methods'])})")
        if len(mod['classes']) > 2:
            print(f"      ... (+{len(mod['classes'])-2} more)")
        print(f"    Dynamic interfaces: {len(mod['dynamic_interfaces'])}")
    
    # Identify dynamic interfaces
    print("\n=== DYNAMIC INTERFACE DETECTION ===")
    dynamic_found = set()
    for mod in modules:
        for di in mod['dynamic_interfaces']:
            dynamic_found.add(di)
    for di in sorted(dynamic_found):
        print(f"  - {di}")
    
    print("\nPhase 2C complete")
    return modules

if __name__ == '__main__':
    main()
