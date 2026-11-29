import React from 'react';
import { KeyboardAvoidingView, Modal, Platform, Pressable, StyleSheet, Text, View } from 'react-native';

export function FocusBlock({ children, dark = false }: { children: React.ReactNode; dark?: boolean }) {
  return (
    <View style={[styles.card, { backgroundColor: dark ? '#171717' : '#fcfcfc' }]}>
      {children}
    </View>
  );
}

export function ListRow({
  title,
  subtitle,
  trailing,
  onPress,
  dark = false,
}: {
  title: string;
  subtitle?: string;
  trailing?: React.ReactNode;
  onPress?: () => void;
  dark?: boolean;
}) {
  return (
    <Pressable onPress={onPress} style={styles.row}>
      <View style={styles.rowText}>
        <Text maxFontSizeMultiplier={2} style={[styles.rowTitle, { color: dark ? '#fafafa' : '#010101' }]}>
          {title}
        </Text>
        {subtitle ? (
          <Text maxFontSizeMultiplier={2} style={[styles.rowSub, { color: dark ? '#999999' : '#686868' }]}>
            {subtitle}
          </Text>
        ) : null}
      </View>
      {trailing}
    </Pressable>
  );
}

export function BottomConfirmDialog({
  visible,
  title,
  body,
  confirmLabel = 'Delete',
  cancelLabel = 'Cancel',
  onConfirm,
  onCancel,
  dark = false,
}: {
  visible: boolean;
  title: string;
  body: string;
  confirmLabel?: string;
  cancelLabel?: string;
  onConfirm: () => void;
  onCancel: () => void;
  dark?: boolean;
}) {
  return (
    <Modal visible={visible} transparent animationType="slide" onRequestClose={onCancel}>
      <KeyboardAvoidingView behavior={Platform.OS === 'ios' ? 'padding' : undefined} style={styles.scrim}>
        <View style={[styles.dialog, { backgroundColor: dark ? '#252525' : '#ffffff' }]}>
          <Text maxFontSizeMultiplier={2} style={[styles.dialogTitle, { color: dark ? '#fafafa' : '#010101' }]}>
            {title}
          </Text>
          <Text maxFontSizeMultiplier={2} style={[styles.dialogBody, { color: dark ? '#b3b3b3' : '#686868' }]}>
            {body}
          </Text>
          <View style={styles.dialogActions}>
            <Pressable onPress={onCancel} style={[styles.pillBtn, { backgroundColor: dark ? '#363636' : '#f2f2f2' }]}>
              <Text maxFontSizeMultiplier={2} style={{ color: dark ? '#fafafa' : '#010101', fontWeight: '600' }}>
                {cancelLabel}
              </Text>
            </Pressable>
            <Pressable onPress={onConfirm} style={[styles.pillBtn, { backgroundColor: dark ? '#3e91ff' : '#0072de' }]}>
              <Text maxFontSizeMultiplier={2} style={{ color: '#ffffff', fontWeight: '600' }}>
                {confirmLabel}
              </Text>
            </Pressable>
          </View>
        </View>
      </KeyboardAvoidingView>
    </Modal>
  );
}

const styles = StyleSheet.create({
  card: { borderRadius: 26, overflow: 'hidden' },
  row: { minHeight: 56, paddingHorizontal: 20, paddingVertical: 14, flexDirection: 'row', alignItems: 'center', justifyContent: 'space-between', gap: 14 },
  rowText: { flex: 1 },
  rowTitle: { fontSize: 17, fontWeight: '500' },
  rowSub: { fontSize: 13, marginTop: 2 },
  scrim: { flex: 1, justifyContent: 'flex-end', paddingHorizontal: 18, paddingBottom: 24, backgroundColor: 'rgba(0,0,0,0.45)' },
  dialog: { borderRadius: 28, padding: 24 },
  dialogTitle: { fontSize: 19, fontWeight: '600', marginBottom: 8 },
  dialogBody: { fontSize: 15, lineHeight: 21, marginBottom: 20 },
  dialogActions: { flexDirection: 'row', gap: 12 },
  pillBtn: { flex: 1, minHeight: 48, borderRadius: 9999, alignItems: 'center', justifyContent: 'center' },
});
