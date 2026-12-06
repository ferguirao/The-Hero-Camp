<script setup lang="ts">
// Garabato o ilustración de línea de la marca, en cualquier color.
// <Garabato nombre="constelacion" color="lima" pos="sup-der" ancho="30%" />
// Nombres: los de marca/ilustraciones/indice.json; las ilustraciones de línea con su carpeta ("linea/sol"),
// el confeti y el contorno igual ("confeti/acentos-en-fila", "contorno/corona"); si el nombre no se repite, basta el nombre.
// Sin `pos` se coloca en el flujo; con `pos` se ancla a una esquina del layout (que debe ser position: relative).
// Los dibujos salen de ../ilustraciones.svg, un sprite que genera scripts/sincronizar-plantillas.py desde marca/.
// En THC ningún elemento se gira: `rotar` existe por compatibilidad con decks antiguos y no debe usarse.
import { computed } from 'vue'
import sprite from '../ilustraciones.svg?raw'

const simbolos: Record<string, { viewBox: string; cuerpo: string }> = {}
for (const m of sprite.matchAll(/<symbol\b([^>]*)>([\s\S]*?)<\/symbol>/g)) {
  const id = /\bid="([^"]+)"/.exec(m[1])?.[1]
  const viewBox = /\bviewBox="([^"]+)"/.exec(m[1])?.[1] || '0 0 100 100'
  if (!id) continue
  simbolos[id] = { viewBox, cuerpo: m[2] }
  const corto = id.split('/').pop() as string
  if (!simbolos[corto]) simbolos[corto] = simbolos[id]
}

const colores: Record<string, string> = {
  'verde-oscuro': 'var(--thc-verde-oscuro)', lima: 'var(--thc-lima)', blanco: 'var(--thc-blanco)',
  rosa: 'var(--thc-rosa)', amarillo: 'var(--thc-amarillo)', gris: 'var(--thc-gris-medio)', actual: 'currentColor',
}
const props = withDefaults(defineProps<{
  nombre: string
  color?: string
  ancho?: string
  rotar?: number | string
  pos?: 'sup-der' | 'sup-izq' | 'inf-der' | 'inf-izq' | 'centro-der' | 'centro-izq' | 'arriba-centro' | 'abajo-centro'
  sangrado?: string
  opacidad?: number | string
}>(), { color: 'verde-oscuro', ancho: '22%', rotar: 0, sangrado: '0px', opacidad: 1 })

const simbolo = computed(() => simbolos[props.nombre])
const estilo = computed(() => ({
  width: props.ancho,
  color: colores[props.color] || props.color,
  opacity: String(props.opacidad),
  '--sangrado': props.sangrado,
}))
</script>

<template>
  <span v-if="simbolo" class="thc-garabato" :class="props.pos ? `pos-${props.pos}` : ''" :style="estilo" aria-hidden="true">
    <svg :viewBox="simbolo.viewBox" fill="currentColor" v-html="simbolo.cuerpo" />
  </span>
  <span v-else class="thc-hueco-doodle" style="padding:0.3rem">¿{{ props.nombre }}?</span>
</template>

<style scoped>
.thc-garabato { display: inline-block; line-height: 0; pointer-events: none; }
.thc-garabato svg { width: 100%; height: auto; display: block; overflow: visible; }
.pos-sup-der { position: absolute; top: var(--sangrado); right: var(--sangrado); }
.pos-sup-izq { position: absolute; top: var(--sangrado); left: var(--sangrado); }
.pos-inf-der { position: absolute; bottom: var(--sangrado); right: var(--sangrado); }
.pos-inf-izq { position: absolute; bottom: var(--sangrado); left: var(--sangrado); }
.pos-centro-der { position: absolute; top: 50%; right: var(--sangrado); margin-top: -10%; }
.pos-centro-izq { position: absolute; top: 50%; left: var(--sangrado); margin-top: -10%; }
.pos-arriba-centro { position: absolute; top: var(--sangrado); left: 50%; margin-left: -10%; }
.pos-abajo-centro { position: absolute; bottom: var(--sangrado); left: 50%; margin-left: -10%; }
</style>
