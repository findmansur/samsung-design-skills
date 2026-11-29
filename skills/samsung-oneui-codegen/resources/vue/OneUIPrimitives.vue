<script setup lang="ts">
export interface TabItem {
  id: string;
  label: string;
}

defineProps<{
  title: string;
  checked?: boolean;
  tabs?: TabItem[];
  activeTab?: string;
}>();

const emit = defineEmits<{
  'update:checked': [value: boolean];
  'update:activeTab': [id: string];
}>();
</script>

<template>
  <div class="oui-vue-group">
    <button
      type="button"
      role="switch"
      :aria-checked="!!checked"
      class="oui-switchbar"
      :class="{ 'is-on': checked }"
      @click="emit('update:checked', !checked)"
    >
      <span>{{ title }}</span>
      <span class="oui-switch-track"><span class="oui-switch-thumb" /></span>
    </button>

    <section class="oui-card">
      <slot />
    </section>

    <nav v-if="tabs?.length" role="tablist" class="oui-floating-tabbar">
      <button
        v-for="tab in tabs.slice(0, 5)"
        :key="tab.id"
        role="tab"
        type="button"
        :aria-selected="tab.id === activeTab"
        class="oui-tab-btn"
        :class="{ 'is-active': tab.id === activeTab }"
        @click="emit('update:activeTab', tab.id)"
      >
        {{ tab.label }}
      </button>
    </nav>
  </div>
</template>

<style scoped>
.oui-vue-group { display: flex; flex-direction: column; gap: 12px; }
.oui-switchbar {
  min-height: 60px; padding: 14px 22px; border-radius: 9999px; border: 0;
  background: var(--oui-surface-nested); color: var(--oui-text-primary);
  display: flex; align-items: center; justify-content: space-between; font-size: 1.0625rem; font-weight: 600;
}
.oui-switchbar.is-on { background: var(--oui-primary-tint); color: var(--oui-primary-action); }
.oui-switch-track { width: 46px; height: 26px; border-radius: 9999px; background: var(--oui-text-disabled); padding: 3px; display: flex; align-items: center; }
.oui-switchbar.is-on .oui-switch-track { background: var(--oui-primary-action); justify-content: flex-end; }
.oui-switch-thumb { width: 20px; height: 20px; border-radius: 50%; background: #fff; }
.oui-floating-tabbar {
  position: fixed; left: 24px; right: 24px; bottom: calc(12px + var(--oui-safe-bottom));
  max-width: 440px; margin: 0 auto; height: 64px; padding: 6px; border-radius: 9999px;
  background: var(--oui-glass-bg); backdrop-filter: var(--oui-blur-glass);
  border: 1px solid var(--oui-glass-border); box-shadow: var(--oui-shadow-floating);
  display: grid; grid-auto-flow: column; grid-auto-columns: 1fr; gap: 4px;
}
.oui-tab-btn { border: 0; border-radius: 9999px; background: transparent; color: var(--oui-text-secondary); font-size: 0.75rem; font-weight: 500; min-height: 48px; }
.oui-tab-btn.is-active { background: var(--oui-glass-pill-active); color: var(--oui-primary-action); font-weight: 600; }
</style>
