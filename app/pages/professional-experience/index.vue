<script setup lang="ts">
const experiences = [
  {
    role: 'AI Consultant',
    company: 'International Agency for Research on Cancer (IARC)',
    period: 'March, 2026 – August, 2026',
    location: 'Remote',
    summary: '',
    achievements: [
      'Improvement of uncertainty interval estimation for incidence and mortality to improve GLOBOCAN2 error estimation precision',
      'Organization and function documentation of the in-house scripts to extract epidemiological metrics into a modular reusable R package.',
      'Screening of machine learning models to assist the specialist board to classify the countries\' data collected and sent by the registries according to their processed summary quality tables',
      'Build an agentic AI assistant to help users to query data about the cancer incidence, mortality, and prevalence statistics in two levels, the first level helps epidemiologists to have their natural language questions about registries be translated into R functions execution and answered either with plots or data tables. In the second level, it enables general users to compare these general statistics about the countries, providing correct information by querying the harmonized datasets stored in relational databases and their presentation in summary tables',
      'Documentation of deployment and needed procedure for databases update'
    ]
  },
  {
    role: 'Research Assistant',
    company: 'Institute of Research on Biomedicine (IRB)',
    period: 'February, 2024 – January, 2026',
    location: 'Barcelona, Spain',
    summary: '',
    achievements: [
      'Maintenance of the laboratory\'s web computational resources',
      'Documentation of deployment and needed procedure for databases update',
      'Attending follow-up meetings together with the IT infrastructure team',
      'Changing workflows to migrate code from HPC SGE to SLURM infrastructure',
      'Development of a functional web portal to monitor the jobs and the average usage of memory and cpu of jobs sent by the lab members to the HPC cluster. This also included an automatic data extraction, cleaning and processing to be ready for the visualization side in the web part',
      'Provide technical assistance to tackle to the needs of the lab members',
      'Training new members on the usage of the HPC infrastructure'
    ]
  },
   {
    role: 'Postdoctoral researcher',
    company: 'University of Buenos Aires',
    period: 'February, 2022 – January, 2023',
    location: 'Buenos Aires, Argentina',
    summary: '',
    achievements: [
      'Implementation of immunogenicity predictors and performance comparison in multiple datasets',
      'Host-Pathogen protein interactions prediction and network metrics data analysis',
      'Design and implementation of a shiny R web application to perform proteins enrichment and provide ligands recommendation',
      'Development of scientific workflow to search structurally similar binding sites among protein sets of distinct proteomes',
      'Project and implementation of scientific workflow to augment, enrich and annotate poorly described protein interactions',
      'Project and implementation of a semantic integrative system for knowledge graph integration, deduplication and harmonization of biological knowledge graphs concerning protein interactions'
    ]
  },
  {
    role: 'Postdoctoral researcher',
    company: 'National Laboratory for Scientific Computing',
    period: 'December, 2020 – January, 2022',
    location: 'Petrópolis, Brazil',
    summary: '',
    achievements: [
      'Data analysis of huge amount of omics data related to coronavirus genome sequencing',
      'Development of web applications in AngularJS (front-end), and back end in flask to provide analytical dashboards summarizing COVID-19 processed information.',
      'Data integration of clinical records from brazilian hospital reports and RNA-seq data pipeline results to guide results interpretation',
      'Design and implementation of an immunoinformatics pipeline to curate vaccine candidate epitopes for virus',
      'Project and implementation of a pipeline to model and describe structural effects of protein structural mutations and compare with wild-type version',
      'Data retrieval, processing and digestion from places and google maps API using the GCP. Implementation of a pipeline in the google cloud life sciences.'
    ]
  },
  {
    role: 'Fullstack Developer',
    company: 'MTW',
    period: 'May, 2013 – January, 2014',
    location: 'Campos dos Goytacazes',
    summary: 'Developed full-stack web applications for early-stage SaaS clients.',
    achievements: [
      'Database management',
      'Translate business needs to software project requirements',
      'Agile software project management',
      'Web applications full stack development (back and front end). The frameworks used in the projects varied according to the requirements (Laravel, AngularJS, Vue, NextJS, Nuxt, Ruby on Rails)'
    ]
  },
]

/* Teaching

Along my PhD studies in the National Laboratory of Scientific Research, I participated of such events either guiding students into the schedule or giving lessons in R and Python in the form of short-courses of one week applied to genetics or bioinformatics. 
In 2021, I also had the pleasure to teach online a short course in <a href="https://www.even3.com.br/e/iisimposiopggen-155376"> an event</a> in the Federal University of Rio de Janeiro. 
In 2024 (workshop) and 2025 (boot stand), Me and my colleagues in the Institute of Research on Biomedicine (IRB Barcelona) 
*/

// Track which experience cards are open (index 0 starts open by default; use [] to start all closed)
const openItems = ref<number[]>([0])

function toggleItem(index: number) {
  if (openItems.value.includes(index)) {
    openItems.value = openItems.value.filter((i) => i !== index)
  } else {
    openItems.value.push(index)
  }
}

function isOpen(index: number) {
  return openItems.value.includes(index)
}

useHead({  title: 'Professional Experience' });

</script>

<template>
  <section class="space-y-12">
    <!-- Work Experience Section -->
    <div>
      <div class="mb-8">
        <h1 class="text-3xl font-bold tracking-tight text-slate-900">Work Experience</h1>
        <p class="text-slate-600 mt-1">Click the plus button on any role to view details and deliverables.</p>
      </div>

      <div class="relative border-l-2 border-indigo-200 ml-3 space-y-6">
        <article
          v-for="(job, index) in experiences"
          :key="job.role + job.company"
          class="relative pl-8"
        >
          <!-- Timeline Dot -->
          <span
            class="absolute -left-[9px] top-7 w-4 h-4 rounded-full bg-indigo-600 ring-4 ring-slate-50"
          ></span>

          <!-- Experience Card -->
          <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-xs transition-all">
            <!-- Always-Visible Header + Colorful Plus Toggle Button -->
            <div class="flex items-start justify-between gap-4">
              <div class="space-y-1">
                <div class="flex flex-wrap items-center gap-2.5">
                  <h2 class="text-xl font-bold text-slate-900">{{ job.role }}</h2>
                  <span class="text-xs font-semibold px-2.5 py-0.5 rounded-full bg-slate-100 text-slate-700">
                    {{ job.period }}
                  </span>
                </div>
                <p class="text-sm font-medium text-indigo-600">
                  {{ job.company }} · <span class="text-slate-500 font-normal">{{ job.location }}</span>
                </p>
                <p class="text-sm text-slate-600 pt-1">{{ job.summary }}</p>
              </div>

              <!-- Colorful Gradient Plus Button -->
              <button
                type="button"
                @click="toggleItem(index)"
                :aria-expanded="isOpen(index)"
                :title="isOpen(index) ? 'Hide details' : 'Show details'"
                class="shrink-0 w-10 h-10 rounded-full bg-gradient-to-tr from-indigo-600 via-purple-500 to-pink-500 text-white shadow-md hover:shadow-lg hover:scale-105 active:scale-95 flex items-center justify-center transition-all duration-200 cursor-pointer"
              >
                <svg
                  class="w-5 h-5 transition-transform duration-300"
                  :class="{ 'rotate-45': isOpen(index) }"
                  fill="none"
                  stroke="currentColor"
                  stroke-width="2.5"
                  viewBox="0 0 24 24"
                >
                  <path stroke-linecap="round" stroke-linejoin="round" d="M12 4.5v15m7.5-7.5h-15" />
                </svg>
              </button>
            </div>

            <!-- Collapsible Area (What Was Done + Tags) -->
            <div v-show="isOpen(index)" class="mt-5 pt-5 border-t border-slate-100 space-y-4">
              <ul class="space-y-2 text-sm text-slate-700">
                <li
                  v-for="(item, itemIndex) in job.achievements"
                  :key="itemIndex"
                  class="flex items-start gap-2.5"
                >
                  <span class="text-pink-500 font-bold mt-0.5">•</span>
                  <span>{{ item }}</span>
                </li>
              </ul>

              <div class="flex flex-wrap gap-2 pt-1">
                <span
                  v-for="tag in job.tags"
                  :key="tag"
                  class="text-xs font-medium px-2.5 py-1 rounded-md bg-indigo-50 text-indigo-700"
                >
                  {{ tag }}
                </span>
              </div>
            </div>
          </div>
        </article>
        
      </div>
    </div>
  </section>
</template>
