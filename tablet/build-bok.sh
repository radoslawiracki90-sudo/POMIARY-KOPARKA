set -eu
: "${ANDROID_JAR:?}" "${KEYSTORE:?}" "${KS_PASS:?}"
dir=$(mktemp -d)
out="$(pwd)/../wydania/TB216-Bok-4.9.22.apk"
mkdir "$dir/assets"
python bok.py "$dir/assets/index.html"
sed 's/pl.tb216.tablet"/pl.tb216.tablet.bok"/;s/".MainActivity"/"pl.tb216.tablet.MainActivity"/;s/40916/40922/;s/4.9.16/4.9.22/;s/TB216 3D/TB216 Bok/' AndroidManifest.xml > "$dir/AndroidManifest.xml"
aapt2 compile --dir res -o "$dir/res.zip"
aapt2 link -I "$ANDROID_JAR" --manifest "$dir/AndroidManifest.xml" -A "$dir/assets" -o "$dir/raw.apk" "$dir/res.zip"
unzip -p ../wydania/TB216-3D-4.9.16.apk classes.dex > "$dir/classes.dex"
cd "$dir"
zip -q raw.apk classes.dex
zipalign -p 4 raw.apk aligned.apk
apksigner sign --ks "$KEYSTORE" --ks-pass env:KS_PASS --out "$out" aligned.apk
apksigner verify --verbose "$out"
aapt dump badging "$out" |grep -E 'package:|launchable-activity'
