import * as theme from "@/src/constants/theme";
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
