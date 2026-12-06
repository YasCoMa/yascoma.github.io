<script setup lang="ts">
import { ref, computed } from 'vue'

const props = defineProps<{
  items: CardItem[]
}>()

interface CardItem {
  full_name: number | string
  name: string
  description: string
  deploy_url: string
  default_branch: string
  stargazers_count: number
  has_pages: boolean
  readme: string
  paper_link: string
  topics: string[]
}

// Example data (you can replace this with props)
const items = ref<CardItem[]>([
  { full_name: 1, name: 'Nuxt 3 Architecture', description: 'Deep dive into Nitro and universal rendering.', topics: ['Nuxt', 'Architecture'] },
  { full_name: 2, name: 'Tailwind Grid Mastery', description: 'Responsive layouts made simple with CSS Grid.', topics: ['CSS', 'Tailwind'] },
  { full_name: 3, name: 'Vue Transitions', description: 'Animating list additions, removals, and reordering.', topics: ['Vue', 'CSS'] },
  { full_name: 4, name: 'State Management', description: 'Using Pinia effectively in large Nuxt apps.', topics: ['Nuxt', 'Vue'] },
  { full_name: 5, name: 'Utility-First Design', description: 'Building scalable design systems with Tailwind.', topics: ['Tailwind', 'Design'] },
]);
if(props.items){
  items.value = Array.from(props.items);
}

const selectedTopic = ref<string>('All');

// Automatically extract unique topics from your items
const availableTopics = computed(() => {
  const topics = new Set<string>(['All'])
  items.value.forEach(item => {
    item.topics.forEach(topic => topics.add(topic))
  })
  return Array.from(topics)
});

// Filter items based on the active topic
const filteredItems = computed(() => {
  if (selectedTopic.value === 'All') return items.value
  return items.value.filter(item => item.topics.includes(selectedTopic.value))
});

const openLink = (url) => {
  window.open(url, '_blank');
};

</script>

<template>
  <div class="max-w-5xl mx-auto p-6">
    <!-- Filter Buttons -->
    <div class="flex flex-wrap gap-2 mb-8">
      <button
        v-for="topic in availableTopics"
        :key="topic"
        @click="selectedTopic = topic"
        :class="[
          'px-4 py-1.5 rounded-full text-sm font-medium transition-colors duration-200',
          selectedTopic === topic
            ? 'bg-blue-600 text-white shadow-sm'
            : 'bg-gray-100 text-gray-700 hover:bg-gray-200 '
        ]"
      >
        {{ topic }}
      </button>
    </div>

    <!-- Animated Card Grid -->
    <TransitionGroup
      tag="div"
      name="card-list"
      class="relative grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6"
    >
      <div
        v-for="item in filteredItems"
        :key="item.full_name"
        class="flex flex-col justify-between p-6 bg-white border border-gray-200 rounded-xl shadow-sm hover:shadow-md transition-shadow"
      >
        <div>
          <h3 class="text-lg font-semibold text-gray-900 mb-2">
            {{ item.name }}
          </h3>
          <p class="text-gray-600 text-sm mb-4">
            {{ item.description }}
          </p>
        </div>
        
        <div class="flex flex-wrap gap-1.5 pt-4 border-t border-gray-100 ">
          <button class="bg-[#6989ff] text-[#dde7e8] py-2 px-4 rounded-full inline-flex items-center" style="cursor: pointer" @click="openLink(`https://github.com/${item.full_name}`)" >
              <svg class="fill-current w-4 h-4 mr-2" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 640"><!--!Font Awesome Free v7.3.1 by @fontawesome - https://fontawesome.com License - https://fontawesome.com/license/free Copyright 2026 Fonticons, Inc.--><path d="M64 160C64 124.7 92.7 96 128 96L512 96C547.3 96 576 124.7 576 160L576 400L512 400L512 160L128 160L128 400L64 400L64 160zM0 467.2C0 456.6 8.6 448 19.2 448L620.8 448C631.4 448 640 456.6 640 467.2C640 509.6 605.6 544 563.2 544L76.8 544C34.4 544 0 509.6 0 467.2zM281 273L250 304L281 335C290.4 344.4 290.4 359.6 281 368.9C271.6 378.2 256.4 378.3 247.1 368.9L199.1 320.9C189.7 311.5 189.7 296.3 199.1 287L247.1 239C256.5 229.6 271.7 229.6 281 239C290.3 248.4 290.4 263.6 281 272.9zM393 239L441 287C450.4 296.4 450.4 311.6 441 320.9L393 368.9C383.6 378.3 368.4 378.3 359.1 368.9C349.8 359.5 349.7 344.3 359.1 335L390.1 304L359.1 273C349.7 263.6 349.7 248.4 359.1 239.1C368.5 229.8 383.7 229.7 393 239.1z"/></svg>
              <span>Explore in Github</span>
          </button>
          
          <button v-if="item.paper_link" class="bg-[#2a6b40] text-[#dde7e8] py-2 px-4 rounded-full inline-flex items-center" style="cursor: pointer" @click="openLink(item.paper_link)" >
              <svg class="fill-current w-4 h-4 mr-2"  xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 640"><!--!Font Awesome Free v7.3.1 by @fontawesome - https://fontawesome.com License - https://fontawesome.com/license/free Copyright 2026 Fonticons, Inc.--><path d="M512 160L512 416L128 416L128 160L512 160zM128 96C92.7 96 64 124.7 64 160L64 416C64 451.3 92.7 480 128 480L272 480L256 528L184 528C170.7 528 160 538.7 160 552C160 565.3 170.7 576 184 576L456 576C469.3 576 480 565.3 480 552C480 538.7 469.3 528 456 528L384 528L368 480L512 480C547.3 480 576 451.3 576 416L576 160C576 124.7 547.3 96 512 96L128 96z"/></svg>
              <span>Read analysis using it in the paper</span>
          </button>
          
          <button v-if="item.deploy_url" class="bg-[#b300a7] text-[#dde7e8] py-2 px-4 rounded-full inline-flex items-center" style="cursor: pointer" @click="openLink(item.deploy_url)" >
              <svg class="fill-current w-4 h-4 mr-2"  xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 640"><!--!Font Awesome Free v7.3.1 by @fontawesome - https://fontawesome.com License - https://fontawesome.com/license/free Copyright 2026 Fonticons, Inc.--><path d="M512 160L512 416L128 416L128 160L512 160zM128 96C92.7 96 64 124.7 64 160L64 416C64 451.3 92.7 480 128 480L272 480L256 528L184 528C170.7 528 160 538.7 160 552C160 565.3 170.7 576 184 576L456 576C469.3 576 480 565.3 480 552C480 538.7 469.3 528 456 528L384 528L368 480L512 480C547.3 480 576 451.3 576 416L576 160C576 124.7 547.3 96 512 96L128 96z"/></svg>
              <span>Go to Page</span>
          </button>
        </div>

        <!-- Card Topics -->
        <div class="flex flex-wrap gap-1.5 pt-4 border-t border-gray-100 ">
          <span
            v-for="topic in item.topics"
            :key="topic"
            class="px-2.5 py-0.5 text-xs font-medium rounded-md bg-blue-50 text-blue-700 "
          >
            #{{ topic }}
          </span>
        </div>
      </div>
    </TransitionGroup>
  </div>
</template>

<style scoped>
/* 1. Smoothly animate remaining items into their new grid positions */
.card-list-move,
.card-list-enter-active,
.card-list-leave-active {
  transition: all 0.4s cubic-bezier(0.25, 1, 0.5, 1);
}

/* 2. Starting state for entering cards & ending state for leaving cards */
.card-list-enter-from,
.card-list-leave-to {
  opacity: 0;
  transform: scale(0.9) translateY(15px);
}

/* 3. Take leaving items out of document flow so remaining cards glide smoothly */
.card-list-leave-active {
  position: absolute;
}
</style>
