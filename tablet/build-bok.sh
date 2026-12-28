set -eu
: "${ANDROID_JAR:?}" "${KEYSTORE:?}" "${KS_PASS:?}"
dir=$(mktemp -d)
out="$(pwd)/../wydania/TB216-Bok-4.9.24.apk"
mkdir "$dir/assets"
python bok.py "$dir/assets/index.html"
sed 's/pl.tb216.tablet"/pl.tb216.tablet.bok"/;s/".MainActivity"/"pl.tb216.tablet.MainActivity"/;s/40916/40924/;s/4.9.16/4.9.24/;s/TB216 3D/TB216 Bok/' AndroidManifest.xml > "$dir/AndroidManifest.xml"
python bok/android.py "$dir"
aapt2 compile --dir res -o "$dir/res.zip"
aapt2 link -I "$ANDROID_JAR" --manifest "$dir/AndroidManifest.xml" -A "$dir/assets" -o "$dir/raw.apk" "$dir/res.zip"
kc=${KOTLIN_LIB:-/tmp/kc}
lib="$kc/kotlin-stdlib-2.1.0.jar"
java -cp "$kc/*" org.jetbrains.kotlin.cli.jvm.K2JVMCompiler -no-stdlib -no-reflect -classpath "$ANDROID_JAR:$lib" -jvm-target 1.8 -d "$dir/app.jar" "$dir/MainActivity.kt" bok/Measurement.kt
d8 --min-api 26 --lib "$ANDROID_JAR" --output "$dir" "$dir/app.jar" "$lib"
cd "$dir"
zip -q raw.apk classes.dex
zipalign -p 4 raw.apk aligned.apk
apksigner sign --ks "$KEYSTORE" --ks-pass env:KS_PASS --out "$out" aligned.apk
apksigner verify --verbose "$out"
aapt dump badging "$out" |grep -E 'package:|launchable-activity'
