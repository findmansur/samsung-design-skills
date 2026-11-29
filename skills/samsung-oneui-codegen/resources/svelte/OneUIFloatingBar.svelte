<script lang="ts">
  export let tabs: Array<{ id: string; label: string }> = [];
  export let activeId: string = '';
</script>

<nav role="tablist" aria-label="Navigation" class="oui-floating-bar">
  {#each tabs.slice(0, 5) as tab}
    <button
      role="tab"
      type="button"
      aria-selected={tab.id === activeId}
      class:active={tab.id === activeId}
      on:click={() => (activeId = tab.id)}
    >
      {tab.label}
    </button>
  {/each}
</nav>

<style>
  .oui-floating-bar {
    position: fixed; left: 24px; right: 24px; bottom: calc(12px + var(--oui-safe-bottom));
    max-width: 440px; margin: 0 auto; height: 64px; padding: 6px; border-radius: 9999px;
    background: var(--oui-glass-bg); backdrop-filter: var(--oui-blur-glass);
    border: 1px solid var(--oui-glass-border); box-shadow: var(--oui-shadow-floating);
    display: grid; grid-auto-flow: column; grid-auto-columns: 1fr; gap: 4px;
  }
  button { border: 0; border-radius: 9999px; background: transparent; color: var(--oui-text-secondary); font-size: 0.75rem; min-height: 48px; }
  button.active { background: var(--oui-glass-pill-active); color: var(--oui-primary-action); font-weight: 600; }
</style>
