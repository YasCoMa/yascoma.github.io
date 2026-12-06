<script setup lang="ts">
//let { data } = await $fetch('/api/get-projects');

let { data } = await $fetch('https://yascoma.github.io/data_release/filtered_repo_data.json');
data.forEach( e => e.name = e.name.replaceAll('_','-') );
data = data.filter( e => e.topics.length > 0 );

useHead({  title: 'Projects' });

let volunteer_list = data.filter( e => e.topics.includes('volunteering') )
volunteer_list = volunteer_list.concat( [
  { "deploy_url": "https://epiverse.github.io/survc2/", "name": "survc2", "description": "SurvC2 - comparing language models for cancer surveillance FAIR tooling", "full_name": "epiverse/survc2", "default_branch": "main",
    "topics": [ "surveillance", "fair", "nlp", "retrieval-augmented-generation", "llm",  "llm-tools", "data-visualization", "webapp", "volunteering" ], "has_pages": true , "stargazers_count": 0, "readme": [], "paper_link": "https://www.techrxiv.org/doi/10.36227/techrxiv.177130627.71005043" },
  { "deploy_url": "https://episphere.github.io/vcf/", "name": "vcf", "description": "Cloud tools to traverse remote VCF files without necessarily downloading them", "full_name": "episphere/vcf", "default_branch": "main",
    "topics": [ "vcf", "fair", "bioinformatics", "vcf-parsing", "search-optimization", "data-visualization", "webapp", "volunteering" ], "has_pages": true , "stargazers_count": 0, "readme": [], "paper_link": "https://pmc.ncbi.nlm.nih.gov/articles/PMC11141832/" }
] );

let categories = [
  { "short_title": "Works with scientific articles", "title": "Projects used as methods and deliveries of a scientific publication with a deeper analysis", "description": "", "elements": data.filter( e => e.topics.includes('with-paper') ) },
  { "short_title": "Open-science and volunteering", "title": "Projects used in open-science events and contributions to external repositories", "description": "", "elements": volunteer_list },
  { "short_title": "Pipelines & workflows", "title": "Reproducible workflows and documented pipelines", "description": "", "elements": data.filter( e => e.topics.filter( t => (t.indexOf('workflow') > 0) || (t.indexOf('pipeline') > 0) ).length > 0 ) },
  { "short_title": "Knowledge Graph", "title": "Knowledge graph matching, integration & analysis and ontology design", "description": "", "elements": data.filter( e => e.topics.filter( t => (t.indexOf('knowledge') >= 0) || (t.indexOf('ontology') >= 0) ).length > 0 ) },
  { "short_title": "Web applications", "title": "Dashboards, data summarizing & visualization, management systems", "description": "", "elements": data.filter( e => e.topics.filter( t => (t.indexOf('visualization') >= 0) || (t.indexOf('dashboard') >= 0) || (t.indexOf('webapp') > 0) ).length > 0 ) },
  { "short_title": "LLM, agentic-AI applications ", "title": "LLM models evaluation, prompt engineering for sql/sparql, MCP tools development, agentic-ai web applications", "description": "", "elements": data.filter( e => e.topics.filter( t => (t.indexOf('mcp') >= 0) || (t.indexOf('llm') >= 0) || (t.indexOf('agent') >= 0) ).length > 0 ) },
];

const openLink = (url) => {
  window.open(url, '_blank');
};
</script>

<template>
  <section class="space-y-8">
    <h1 class="text-3xl font-bold">Selected Projects</h1>
    
    <button class="bg-transparent hover:bg-blue-500 text-blue-700 font-semibold hover:text-white py-2 px-4 border border-blue-500 hover:border-transparent rounded" style = "cursor: pointer;" @click = "openLink('https://github.com/YasCoMa')" >
      See all Github repositories
    </button>
    
   <!-- Category 1: Icy Cyan Palette -->
    <details v-for = "ct in categories" :key="ct.short_title" class="group relative bg-slate-900/90 border border-cyan-500/20 rounded-2xl shadow-lg shadow-cyan-950/30 overflow-hidden transition-all duration-300 open:border-cyan-400/50" open>
      <summary class="relative flex items-center justify-between px-6 py-5 cursor-pointer list-none select-none bg-gradient-to-r from-slate-900 via-cyan-950/40 to-slate-900 hover:via-cyan-900/50 transition-all overflow-hidden">
        
        <!-- Decorative Background Graphic (Subtle Radial Glow & Geometric Rings) -->
        <svg class="absolute right-12 -top-8 w-44 h-44 text-cyan-400/10 pointer-events-none transition-transform duration-500 group-hover:scale-110 group-open:rotate-45" viewBox="0 0 100 100" fill="none">
          <circle cx="50" cy="50" r="45" stroke="currentColor" stroke-width="1.5" stroke-dasharray="6 4" />
          <circle cx="50" cy="50" r="30" stroke="currentColor" stroke-width="1" />
          <polygon points="50,15 80,68 20,68" stroke="currentColor" stroke-width="1" />
        </svg>

        <!-- Left Header Content: Custom Graphic Badge + Title -->
        <div class="relative flex items-center gap-4 z-10">
          <div class="flex items-center justify-center w-12 h-12 rounded-xl bg-gradient-to-br from-cyan-400/20 to-blue-600/20 border border-cyan-400/30 text-cyan-300 shadow-inner">
            <!-- Custom Geometric Crystal SVG -->
            <svg class="w-6 h-6" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75">
              <path stroke-linecap="round" stroke-linejoin="round" d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5" />
            </svg>
          </div>
          <div>
            <span class="block text-xs font-semibold uppercase tracking-widest text-cyan-400"> {{ ct.short_title }} </span>
            <h2 class="text-lg font-bold text-white tracking-tight"> {{ ct.title }} </h2>
          </div>
        </div>

        <!-- Right Toggle Pill -->
        <div class="relative z-10 flex items-center justify-center w-9 h-9 rounded-full bg-slate-800/80 border border-cyan-500/30 text-cyan-300 group-hover:bg-cyan-500/20 transition-colors">
          <svg class="w-5 h-5 transition-transform duration-300 group-open:rotate-180" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2">
            <path stroke-linecap="round" stroke-linejoin="round" d="M19 9l-7 7-7-7" />
          </svg>
        </div>
      </summary>

      <div class="px-6 py-5 border-t border-cyan-500/15 bg-slate-900/60 text-sm text-slate-300 leading-relaxed">
        {{ ct.description }}
        
        <TagFilterCards :items="ct.elements" />
      </div>data.filter( e => e.topics.length > 0 )
    </details>
    
    <!--
    <div class="space-y-4">
      <div v-for="project in projects" :key="project.name" class="p-5 bg-white rounded-lg border border-slate-200 flex items-center justify-between">
        <div>
          <h2 class="font-semibold text-lg">{{ project.name }}</h2>
          <p class="text-sm text-slate-500">{{ project.stack }}</p>
        </div>
        <a :href="project.link" class="text-sm font-medium text-indigo-600 hover:underline">Source →</a>
      </div>
    </div>
    -->
    
  </section>
</template>
