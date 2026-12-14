<script setup lang="ts">
// One icon with a short label under it. Put the icon in the slot:
// <Tile label="Split panes"><mdi-view-split-vertical /></Tile>
defineProps<{
  label: string
  sub?: string
}>()
</script>

<template>
  <div class="tile">
    <div class="tile-icon"><slot /></div>
    <div class="tile-label">{{ label }}</div>
    <div v-if="sub" class="tile-sub">{{ sub }}</div>
  </div>
</template>

<style scoped>
.tile {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.5rem;
  text-align: center;
}
.tile-icon {
  font-size: 3.6rem;
  line-height: 1;
  color: var(--ttm-mauve);
}
.tile-label {
  font-size: 1.25rem;
  font-weight: 700;
  color: var(--ttm-text);
}
.tile-sub {
  font-family: 'Fira Code', monospace;
  font-size: 0.85rem;
  color: var(--ttm-sub);
}
</style>
