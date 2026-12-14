<script setup lang="ts">
// Goes back to the slide you came from (for the backup slides).
function back() {
  window.history.back()
}
</script>

<template>
  <a class="back-link" href="#" @click.prevent="back">↩ back to the talk</a>
</template>
