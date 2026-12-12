#!/usr/bin/env python3
"""Apply a reproducible UI-only derivative to a pinned DeepDenoiser checkout."""
from pathlib import Path
import hashlib
import json
import math
import re
import struct
import sys
import zlib

UPSTREAM = 'https://github.com/sayampy/deepdenoiser'
OURS = 'https://github.com/alwaysahmedansari/AudioFlow'
REVISION = '3449a75316998d494d7f91731fe58759b2053968'


def replace_once(s, before, after):
    if s.count(before) != 1:
        raise ValueError(f'Expected exactly one anchor: {before[:100]!r}; got {s.count(before)}')
    return s.replace(before, after, 1)


def set_defaults(s):
    for key in ('analytics', 'crashlytics', 'checkForUpdates', 'donationReminder', 'useSystemTheme'):
        s = replace_once(s, f'{key}: true,', f'{key}: false,')
    return replace_once(s, 'themePalette: "cyan",', 'themePalette: "ocean",')


def brand_config(s):
    for old, new in [('DeepDenoiser (Dev)', 'AudioFlow (Dev)'), ('"DeepDenoiser"', '"AudioFlow"'), ('slug: "deepdenoiser"', 'slug: "audioflow"'), ('version: "1.5.1"', 'version: "0.1.0"'), ('com.sayampy.deepdenoiser.dev', 'com.alwaysahmedansari.audioflow.dev'), ('"com.sayampy.deepdenoiser"', '"com.alwaysahmedansari.audioflow"')]:
        s = replace_once(s, old, new)
    return s


def patch_theme(s):
    start, end = s.index('  ocean: {'), s.index('  emerald: {')
    part = s[start:end]
    replacements = {'#0B557D':'#1A73E8','#C8E5FF':'#D3E3FD','#083A57':'#174EA6','#F7FAFF':'#FFFFFF','#ECF2FA':'#F8FAFC','#DAE6F4':'#F1F3F4','#CEDDF0':'#E7ECF3','#C1D4EA':'#DCE4F1','#B6C7DA':'#DDE3EA','#D7E2ED':'#E8EDF3','#111820':'#202124','#4C5A6B':'#5F6368','#93CCEA':'#A8C7FA','#0B4A6F':'#244B82','#CDE5FF':'#D3E3FD','#0E141B':'#111318','#151E27':'#191D25','#1D2A37':'#21262F','#263647':'#2B313C','#304358':'#353D49','#304254':'#3B4350'}
    for old, new in replacements.items():
        part = part.replace(old, new)
    return s[:start]+part+s[end:]


def privacy_policy():
    return f'''# AudioFlow privacy notice (development preview)

AudioFlow is an independent modification of DeepDenoiser. Audio and video processing uses the inherited on-device engine; selected media is not intentionally uploaded by AudioFlow. Imported and processed copies, settings, and cached models can occupy local device storage. Android media and microphone access support import, export and recording. Remove stored exports separately if desired.

The inherited analytics calls have been disabled in this preview. Optional model downloads, external links and system/network services may contact external hosts. Automatic upstream application updates are disabled. This preview has not undergone a complete independent network or privacy audit; verify behavior before publishing a store listing.

Source: {OURS}\n\nUpstream: {UPSTREAM}\n'''


def readme():
    return f'''# AudioFlow

Independent Android audio enhancement app, derived from [DeepDenoiser by Sayampy]({UPSTREAM}).

## Original work
DeepDenoiser's native media pipeline, AI inference, audio/video denoising, live recording, export and model management are inherited. The bundled DeepFilterNet3 and optional DPDFNet/GTCRN models are credited to their respective authors. See original README in `docs/UPSTREAM-README.md`, model metadata, dependency notices and `LICENSE`.

## AudioFlow changes — 0.1.0 development preview
- Separate Android application ID, name and icon.
- Blue/white Material-inspired palette, refreshed home and About screens; system light/dark appearance and optional dynamic colors remain available.
- Both project links, explicit attribution and original author support link.
- Inherited analytics calls disabled; donation prompts and automatic upstream updates disabled by default.
- GitHub Actions import, integrity checks and Android APK build without EAS credentials.

No new denoising algorithm, equalizer, waveform editor or batch export is claimed in this version. Native device and listening tests are still required. Optional model downloads need a network connection.

## Source and license
Upstream revision: `{REVISION}`. Modified files and original sources are provided under GPL-3.0, with original copyright and third-party notices retained. See `LICENSE` and `docs/UPSTREAM-PRIVACY.md`. Verify individual model/dependency redistribution obligations before public release. This derivative is not endorsed by Sayampy.

## Build
See Actions → Android APK. A successful run provides the test APK and corresponding source. The APK is a development preview, not a Play Store release.

AudioFlow: {OURS}
'''

ABOUT = '''import * as theme from "@/src/constants/theme";
import { Feather } from "@expo/vector-icons";
import * as Linking from "expo-linking";
import { useRouter } from "expo-router";
import Constants from "expo-constants";
import React, { useState } from "react";
import { ScrollView, StyleSheet, Text, TouchableOpacity, View } from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { useStyles } from "@/src/hooks/useStyles";
import SettingsSidebar from "@/src/components/SettingsSidebar";

const AUDIOFLOW = "https://github.com/alwaysahmedansari/AudioFlow";
const ORIGINAL = "https://github.com/sayampy/deepdenoiser";

export default function AboutScreen() {
  const router = useRouter();
  const styles = useStyles(makeStyles);
  const [settingsVisible, setSettingsVisible] = useState(false);
  const open = (url: string) => { void Linking.openURL(url); };
  function LinkRow({ label, detail, icon, action }: { label: string; detail: string; icon: React.ComponentProps<typeof Feather>["name"]; action: () => void }) {
    return <TouchableOpacity accessibilityRole="button" accessibilityLabel={label} onPress={action} style={styles.link} activeOpacity={0.7}>
      <View style={styles.icon}><Feather name={icon} size={21} color={theme.COLORS.primary} /></View>
      <View style={styles.linkText}><Text style={styles.label}>{label}</Text><Text style={styles.detail}>{detail}</Text></View>
      <Feather name="chevron-right" size={20} color={theme.COLORS.subtext} />
    </TouchableOpacity>;
  }
  return <View style={styles.root}>
    <SafeAreaView style={styles.root} edges={["top", "left", "right"]}>
      <ScrollView contentContainerStyle={styles.content} scrollEnabled={!settingsVisible}>
        <Text style={styles.pageTitle}>About</Text>
        <View style={styles.hero}>
          <View style={styles.logo}><Feather name="activity" size={38} color={theme.COLORS.onPrimaryContainer} /></View>
          <Text style={styles.brand}>AudioFlow</Text>
          <Text style={styles.detail}>Version {Constants.expoConfig?.version ?? "0.1.0"} · Development preview</Text>
          <Text style={styles.body}>Cleaner sound. A simpler experience.</Text>
        </View>
        <Text style={styles.section}>Original technology</Text>
        <View style={styles.card}>
          <Text style={styles.label}>DeepDenoiser by Sayampy</Text>
          <Text style={styles.body}>The original on-device audio engine, AI integration, live recording and media export are the work of DeepDenoiser and its contributors. AI models include DeepFilterNet3, GTCRN and DPDFNet; credit belongs to their respective authors.</Text>
          <LinkRow label="Original GitHub repository" detail="sayampy/deepdenoiser" icon="github" action={() => open(ORIGINAL)} />
          <LinkRow label="Support the original developer" detail="Optional · GitHub Sponsors" icon="heart" action={() => open("https://github.com/sponsors/sayampy")} />
        </View>
        <Text style={styles.section}>What we changed</Text>
        <View style={styles.card}>
          <Text style={styles.label}>AudioFlow contributions</Text>
          <Text style={styles.body}>New visual identity, home and About interface, a light/dark blue theme, separate application identity, disabled inherited analytics, and our own build workflow. The underlying AI engine is unchanged.</Text>
          <LinkRow label="AudioFlow GitHub" detail="alwaysahmedansari/AudioFlow" icon="github" action={() => open(AUDIOFLOW)} />
        </View>
        <Text style={styles.section}>Preferences and legal</Text>
        <View style={styles.card}>
          <LinkRow label="Settings" detail="Appearance, models and export" icon="settings" action={() => setSettingsVisible(true)} />
          <LinkRow label="Open source licenses" detail="Third-party libraries" icon="file-text" action={() => router.push("/about/licenses")} />
          <LinkRow label="GPL-3.0 license" detail="Original license retained" icon="book-open" action={() => open(AUDIOFLOW + "/blob/main/LICENSE")} />
          <LinkRow label="Privacy notice" detail="Local processing and optional downloads" icon="shield" action={() => open(AUDIOFLOW + "/blob/main/PRIVACY%20POLICY.md")} />
        </View>
        <Text style={styles.footer}>Independent derivative · Not affiliated with the original project.</Text>
      </ScrollView>
    </SafeAreaView>
    <SettingsSidebar visible={settingsVisible} onClose={() => setSettingsVisible(false)} />
  </View>;
}
const makeStyles = () => StyleSheet.create({
  root:{flex:1,backgroundColor:theme.COLORS.background},
  content:{padding:20,paddingBottom:36,gap:12},
  pageTitle:{fontSize:28,fontWeight:"700",letterSpacing:-0.5,color:theme.COLORS.text},
  hero:{alignItems:"center",gap:8,paddingVertical:26},
  logo:{width:76,height:76,borderRadius:24,alignItems:"center",justifyContent:"center",backgroundColor:theme.COLORS.primaryContainer},
  brand:{fontSize:30,fontWeight:"700",letterSpacing:-0.8,color:theme.COLORS.text},
  section:{fontSize:17,fontWeight:"700",color:theme.COLORS.text,marginTop:10},
  card:{backgroundColor:theme.COLORS.surface,borderColor:theme.COLORS.border,borderWidth:1,borderRadius:20,padding:16,gap:12},
  label:{fontSize:15,fontWeight:"700",color:theme.COLORS.text},
  body:{fontSize:15,lineHeight:23,color:theme.COLORS.text},
  detail:{fontSize:13,lineHeight:19,color:theme.COLORS.subtext},
  link:{flexDirection:"row",alignItems:"center",gap:12,minHeight:56,paddingVertical:6},
  linkText:{flex:1,gap:2},
  icon:{width:40,height:40,borderRadius:13,alignItems:"center",justifyContent:"center",backgroundColor:theme.COLORS.primaryContainer},
  footer:{fontSize:12,lineHeight:18,color:theme.COLORS.subtext,textAlign:"center",marginTop:8}
});
'''

ANALYTICS = '''// AudioFlow modification: inherited telemetry intentionally disabled.
export type AnalyticsEvent = "denoise_complete" | "start_recording" | "save_file" | "share_file";
export const initAnalytics = async (): Promise<void> => {};
export const trackAppEvent = async (_name: AnalyticsEvent, _props?: Record<string, string | number | boolean>): Promise<void> => {};
'''


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def engine_hashes(root):
    paths = [root/'src/scripts/Denoiser.ts', root/'src/scripts/AudioProcess.ts']
    paths += sorted((root/'src/scripts/models').rglob('*.ts'))
    paths += sorted((root/'modules/AudioProcessorModule/android/src').rglob('*.kt'))
    paths += sorted(p for p in (root/'assets/model').rglob('*') if p.is_file())
    if len(paths) < 10:
        raise ValueError('Upstream AI/native files missing')
    return {str(p.relative_to(root)):sha(p) for p in paths}


def write_png(path, n, kind):
    # Original generated waveform mark, no third-party branding.
    raw = bytearray()
    for y in range(n):
        raw.append(0)
        for x in range(n):
            u,v=x/n,y/n
            wave=0.5+0.15*math.sin((u-0.19)*math.pi*11)*math.exp(-((u-.5)/.25)**2)
            line=0.18<u<0.82 and abs(v-wave)<.025
            if kind=='mono': pixel=(255,255,255,255 if line else 0)
            elif kind=='bg': pixel=(26,115,232,255)
            else: pixel=(255,255,255,255) if line else (26,115,232,255)
            raw.extend(pixel)
    def chunk(tag,data):
        return struct.pack('>I',len(data))+tag+data+struct.pack('>I',zlib.crc32(tag+data)&0xffffffff)
    path.write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',n,n,8,6,0,0,0))+chunk(b'IDAT',zlib.compress(bytes(raw)))+chunk(b'IEND',b''))


def apply(root):
    root=Path(root)
    marker=root/'docs/AUDIOFLOW-ENGINE-SHA256.json'
    if marker.exists():
        verify(root); return
    before=engine_hashes(root)
    def edit(path,fn):
        p=root/path; p.write_text(fn(p.read_text()),encoding='utf-8')
    edit('app.config.js',brand_config)
    def appjson(s):
        d=json.loads(s); e=d['expo']; e['scheme']='audioflow'; e.pop('owner',None)
        e.get('extra',{}).pop('eas',None)
        e['ios']['bundleIdentifier']='com.alwaysahmedansari.audioflow'
        for plugin in e['plugins']:
            if isinstance(plugin,list) and plugin[0]=='expo-audio':
                plugin[1]['microphonePermission']='Allow AudioFlow to record and clean your voice.'
            if isinstance(plugin,list) and plugin[0]=='expo-splash-screen':
                plugin[1]['backgroundColor']='#1A73E8'; plugin[1]['dark']['backgroundColor']='#1A73E8'
        e['android']['adaptiveIcon']['backgroundColor']='#1A73E8'
        e['android']['adaptiveIcon']['foregroundImage']='./assets/images/android-icon-foreground.png'
        # No automatic APK installer in a development preview.
        e['plugins']=[p for p in e['plugins'] if p!='./plugins/withApkInstallPermission']
        return json.dumps(d,indent=2)+'\n'
    edit('app.json',appjson)
    edit('src/scripts/settings.ts',set_defaults)
    edit('src/context/ThemeContext.tsx',lambda s:s.replace('settings?.themePalette ?? "cyan"','settings?.themePalette ?? "ocean"').replace('settings?.useSystemTheme ?? true','settings?.useSystemTheme ?? false'))
    edit('src/constants/theme.ts',patch_theme)
    (root/'src/app/(tabs)/about/index.tsx').write_text(ABOUT,encoding='utf-8')
    (root/'src/scripts/analytics.ts').write_text(ANALYTICS,encoding='utf-8')
    def home(s):
        s=replace_once(s,'<Text style={styles.appTitle}>DeepDenoiser</Text>','<Text style={styles.appTitle}>AudioFlow</Text>')
        s=replace_once(s,'<View style={styles.actionGroup}>','''<View style={styles.actionGroup}>
              <View style={styles.hero}>
                <Text style={styles.eyebrow}>ON-DEVICE AUDIO</Text>
                <Text style={styles.heroTitle}>Make every word clearer.</Text>
                <Text style={styles.heroBody}>Remove distracting noise from recordings and videos.</Text>
                <View style={styles.heroMark}><Feather name="activity" size={28} color={theme.COLORS.primary} /></View>
              </View>''')
        s=replace_once(s,'<Text style={styles.cardTitle}>Choose audio or video</Text>','<Text style={styles.cardTitle}>Import audio or video</Text>')
        s=replace_once(s,'<Text style={styles.cardTitle}>Record audio</Text>','<Text style={styles.cardTitle}>Record clean audio</Text>')
        s=replace_once(s,'  safeArea: {','''  hero: { backgroundColor: theme.COLORS.surface, borderRadius: 22, padding: 20, gap: 9, borderWidth: 1, borderColor: theme.COLORS.border },
  eyebrow: { color: theme.COLORS.primary, fontWeight: "700", fontSize: 11, letterSpacing: 1 },
  heroTitle: { fontSize: 29, lineHeight: 35, fontWeight: "700", letterSpacing: -0.6, color: theme.COLORS.text },
  heroBody: { fontSize: 15, lineHeight: 22, color: theme.COLORS.subtext },
  heroMark: { width: 48, height: 48, borderRadius: 15, backgroundColor: theme.COLORS.primaryContainer, alignItems: "center", justifyContent: "center", marginTop: 3 },
  safeArea: {''')
        s=s.replace('padding: 18,\n    gap: 14,','padding: 16,\n    gap: 12,').replace('backgroundColor: theme.COLORS.surfaceContainer,\n    borderRadius: 20,','backgroundColor: theme.COLORS.surface,\n    borderRadius: 20,').replace('backgroundColor: theme.COLORS.surfaceContainerHigh,','backgroundColor: theme.COLORS.primaryContainer,').replace('paddingBottom: 100,','paddingBottom: 28,')
        return s
    edit('src/app/(tabs)/index.tsx',home)
    def sidebar(s):
        s=replace_once(s,'import { dispose as disposeAptabase } from "@aptabase/react-native";','')
        s=replace_once(s,'    if (key === "analytics" && !value) {\n      disposeAptabase();\n    }','')
        start=s.index('            {/* Privacy & Updates */}'); end=s.index('            {/* Version */}',start)
        return s[:start]+'''            <View style={styles.sectionCard}>
              <Text style={styles.sectionTitle}>Privacy</Text>
              <Text style={styles.settingDescription}>Inherited analytics are disabled in AudioFlow.</Text>
            </View>

'''+s[end:].replace('DeepDenoiser {Constants','AudioFlow {Constants')
    edit('src/components/SettingsSidebar.tsx',sidebar)
    edit('src/app/_layout.tsx',lambda s:replace_once(replace_once(s,'import UpdateModal from "@/src/components/UpdateModal";',''),'      <UpdateModal />','').replace('DeepDenoiser needs','AudioFlow needs'))
    # Even if an update component is re-enabled later, it must not install upstream APKs.
    edit('src/components/UpdateModal.tsx',lambda s:s.replace('api.github.com/repos/sayampy/deepdenoiser/','api.github.com/repos/alwaysahmedansari/AudioFlow/').replace('github.com/sayampy/deepdenoiser/releases','github.com/alwaysahmedansari/AudioFlow/releases'))
    # Disable reminder unconditionally, so processing cannot open an inherited solicitation.
    def donation(s):
        start=s.index('export async function shouldShowDonationReminder(): Promise<boolean> {')
        end=s.index('\n}',start)+2
        return s[:start]+'export async function shouldShowDonationReminder(): Promise<boolean> {\n  return false; // AudioFlow: no unsolicited donation prompts.\n}'+s[end:]
    edit('src/scripts/settings.ts',donation)
    for fname,kind,size in [('icon.png','icon',1024),('android-icon-background.png','bg',432),('android-icon-monochrome.png','mono',432),('android-icon-foreground.png','mono',432),('splash-icon.png','icon',512),('splash.png','icon',512),('favicon.png','icon',64)]:
        write_png(root/'assets/images'/fname,size,kind)
    (root/'docs').mkdir(exist_ok=True)
    if not (root/'docs/UPSTREAM-README.md').exists():
        (root/'docs/UPSTREAM-README.md').write_bytes((root/'README.md').read_bytes())
    if not (root/'docs/UPSTREAM-PRIVACY.md').exists():
        (root/'docs/UPSTREAM-PRIVACY.md').write_bytes((root/'PRIVACY POLICY.md').read_bytes())
    (root/'README.md').write_text(readme(),encoding='utf-8')
    (root/'PRIVACY POLICY.md').write_text(privacy_policy(),encoding='utf-8')
    if before!=engine_hashes(root): raise RuntimeError('AI engine modified unexpectedly')
    marker.write_text(json.dumps(before,indent=2)+'\n',encoding='utf-8')
    verify(root)


def verify(root):
    root=Path(root)
    saved=json.loads((root/'docs/AUDIOFLOW-ENGINE-SHA256.json').read_text())
    if saved!=engine_hashes(root): raise RuntimeError('AI engine hash mismatch')
    assert (root/'LICENSE').stat().st_size>20000
    assert (root/'assets/model/denoiser_model.ort').stat().st_size>1000000
    for url in (OURS,UPSTREAM): assert url in (root/'src/app/(tabs)/about/index.tsx').read_text()
    assert 'com.alwaysahmedansari.audioflow' in (root/'app.config.js').read_text()
    assert 'APTABASE_APP_KEY' not in (root/'src/scripts/analytics.ts').read_text()
    print(f'Verified {len(saved)} unchanged AI/native files, branding and upstream attribution.')


if __name__=='__main__':
    root=Path(sys.argv[1] if len(sys.argv)>1 else '.')
    (verify if '--verify' in sys.argv else apply)(root)
