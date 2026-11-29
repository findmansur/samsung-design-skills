<script lang="ts">
  export let subheader: string = '';
</script>

{#if subheader}
  <div class="oui-subheader">{subheader}</div>
{/if}
<section class="oui-card">
  <slot />
</section>

<style>
  .oui-subheader {
    padding: 12px 20px 4px;
    font-size: var(--oui-text-sub);
    font-weight: 600;
    color: var(--oui-text-secondary);
  }
</style>
