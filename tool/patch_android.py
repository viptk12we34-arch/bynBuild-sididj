from pathlib import Path
import shutil

app_gradle = Path("android/app/build.gradle.kts")
settings = Path("android/settings.gradle.kts")
if not app_gradle.exists() or not settings.exists():
    raise SystemExit("Flutter Android Gradle files were not generated.")

s = settings.read_text()
if "mavenCentral()" not in s:
    s = s.replace("repositories {", "repositories {\n        mavenCentral()", 1)
settings.write_text(s)

g = app_gradle.read_text()
if 'id("com.chaquo.python")' not in g:
    g = g.replace("plugins {", 'plugins {\n    id("com.chaquo.python") version "16.1.0"', 1)
if "chaquopy {" not in g:
    g += "\n\nchaquopy {\n    defaultConfig {\n        version = \"3.11\"\n    }\n}\n"
app_gradle.write_text(g)

src = Path("android/app/src/main")
kotlin = src / "kotlin/com/example/python_host/MainActivity.kt"
kotlin.parent.mkdir(parents=True, exist_ok=True)
(src / "python").mkdir(parents=True, exist_ok=True)
shutil.copy2("android_src/MainActivity.kt", kotlin)
shutil.copy2("android_src/runner.py", src / "python/runner.py")
