set -eu
export PATH=/tmp/android-15:$PATH
sdk=/tmp/android-35/android.jar
lib=/tmp/kc/kotlin-stdlib-2.1.0.jar
dir=$(mktemp -d)
out=/workspace/shared/downloads/TB216-3D-4.9.16.apk
python panel.py
aapt2 compile --dir res -o "$dir/res.zip"
aapt2 link -I "$sdk" --manifest AndroidManifest.xml -A assets -o "$dir/raw.apk" "$dir/res.zip"
java -cp '/tmp/kc/*' org.jetbrains.kotlin.cli.jvm.K2JVMCompiler -no-stdlib -no-reflect -classpath "$sdk:$lib" -jvm-target 1.8 -d "$dir/app.jar" *.kt
cd "$dir"
d8 --min-api 26 --lib "$sdk" --output . app.jar "$lib"
zip -q raw.apk classes*.dex
zipalign -p 4 raw.apk aligned.apk
apksigner sign --ks /workspace/scratch/tb216-debug.jks --ks-pass env:TB216_KS_PASS --out "$out" aligned.apk
apksigner verify --verbose "$out"
aapt dump badging "$out" | head -15
