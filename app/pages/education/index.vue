<script setup lang="ts">

const education = [
  {
    degree: 'D.Sc. Computational Modeling',
    institution: 'National Laboratory of Scientific Computing',
    period: '2016 – 2020',
    title: 'A machine learning based approach to predict protein interactions with multiple evidence and a network semantic representation',
  },
  {
    degree: 'M.Sc. Systems and Computing, Computer Science',
    institution: 'Military Institute of Engineering',
    period: '2014 – 2015',
    title: 'Ylink: a process to interlink data for semantic web',
  },
  {
    degree: 'B.Sc. System’s Analysis and Development',
    institution: 'Fluminense Federal Institute',
    period: '2010 – 2012',
    title: 'Ykirá: Web system for application, monitoring and analysis of cognitive tests',
  },
]

//let { data: certifications } = await $fetch('/api/get-certifications');
let { data: certifications } = await $fetch('https://yascoma.github.io/data_release/linkedin_certifications.json');
certifications = certifications.filter( e => e.credentialId );

const accentStyles = {
  cyan: {
    border: 'border-cyan-500/25 hover:border-cyan-400/60',
    badge: 'bg-cyan-500/10 text-cyan-300 border-cyan-400/30',
    glow: 'from-cyan-500/10 via-transparent to-transparent'
  },
  sky: {
    border: 'border-sky-500/25 hover:border-sky-400/60',
    badge: 'bg-sky-500/10 text-sky-300 border-sky-400/30',
    glow: 'from-sky-500/10 via-transparent to-transparent'
  },
  indigo: {
    border: 'border-indigo-500/25 hover:border-indigo-400/60',
    badge: 'bg-indigo-500/10 text-indigo-300 border-indigo-400/30',
    glow: 'from-indigo-500/10 via-transparent to-transparent'
  },
  teal: {
    border: 'border-teal-500/25 hover:border-teal-400/60',
    badge: 'bg-teal-500/10 text-teal-300 border-teal-400/30',
    glow: 'from-teal-500/10 via-transparent to-transparent'
  }
}

useHead({  title: 'Education' });

</script>

<template>
  <section class="space-y-12">
  
    <!-- Education Section -->
    <div>
      <div class="pb-6 mb-8 border-b border-slate-800">
        <h1 class="text-2xl sm:text-3xl font-bold text-gray tracking-tight mt-1">
          Education
        </h1>
      </div>
      
      <div class="space-y-4">
        <div
          v-for="edu in education"
          :key="edu.degree"
          class="bg-white p-6 rounded-2xl border border-slate-200 shadow-xs flex flex-wrap items-start justify-between gap-4"
        >
          <div class="space-y-1">
            <h3 class="text-lg font-bold text-slate-900">{{ edu.degree }}</h3>
            <p class="text-sm font-medium text-indigo-600">{{ edu.institution }}</p>
            <p class="text-sm text-slate-600 pt-1"> Thesis title: <span class="font-bold" > {{ edu.title }} </span> </p>
          </div>
          <span class="text-xs font-semibold px-3 py-1 rounded-full bg-slate-100 text-slate-700">
            {{ edu.period }}
          </span>
        </div>
      </div>
    </div>
    
    <!-- Certification -->
    <div class="max-w-5xl mx-auto">
      
      <!-- Panel Header -->
      <div class="pb-6 mb-8 border-b border-slate-800">
        <span class="text-xs font-semibold uppercase tracking-widest text-cyan-400">
          Verified Credentials
        </span>
        <h1 class="text-2xl sm:text-3xl font-bold text-gray tracking-tight mt-1">
          Certifications
        </h1>
      </div>

      <!-- Certifications Grid -->
      <div class="grid grid-cols-1 md:grid-cols-3 gap-5">
        <article
          v-for="cert in certifications"
          :key="cert.title"
          :class="[
            'group relative flex flex-col justify-between bg-slate-900/90 border rounded-2xl p-6 transition-all duration-300 overflow-hidden',
            accentStyles[cert.accent].border
          ]"
         
        >
          <!-- Subtle Top-Left Radial Gradient Glow -->
          <div
            :class="[
              'absolute inset-0 bg-gradient-to-br pointer-events-none opacity-60 group-hover:opacity-100 transition-opacity',
              accentStyles[cert.accent].glow
            ]"
          />

          <!-- Top Section: Seal Graphic + Title -->
          <div class="relative z-10">
            <div class="flex items-start justify-between gap-4">
              <!-- Geometric Ribbon / Seal Icon -->
              <div
                :class="[
                  'flex items-center justify-center w-12 h-12 rounded-xl border shrink-0',
                  accentStyles[cert.accent].badge
                ]"
              >
                <svg class="w-6 h-6" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75">
                  <circle cx="12" cy="8" r="6" />
                  <path stroke-linecap="round" stroke-linejoin="round" d="M15.477 12.89L17 22l-5-3-5 3 1.523-9.11" />
                </svg>
              </div>
            </div>

            <div class="mt-4">
              <p class="text-xs font-medium text-slate-400">{{ cert.issuer }}</p>
              <h2 class="text-lg font-bold text-white leading-snug mt-0.5 group-hover:text-cyan-200 transition-colors">
                {{ cert.title }}
              </h2>
            </div>
          </div>

          <!-- Footer Metadata & Verification Link -->
          <div class="relative z-10 mt-6 pt-4 border-t border-slate-800/80 flex items-center justify-between text-xs text-slate-400">
            <div class="space-y-0.5">
              <p v-if = "cert.issueDate" >Issued <span class="text-slate-200 font-medium">{{ cert.issueDate }}</span> <span v-if = "cert.expiryDate" >· Expires {{ cert.expiryDate }}</span> </p>
              <p class="font-mono text-[11px] text-slate-500"> <span v-if = "cert.credentialId" > ID: {{ cert.credentialId }} </span> </p>
            </div>

            <a
              :href="cert.verifyUrl"
              target="_blank"
              rel="noopener noreferrer"
              class="inline-flex items-center gap-1 font-semibold text-cyan-400 hover:text-cyan-300 transition-colors shrink-0"
            >
              Verify
              <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path stroke-linecap="round" stroke-linejoin="round" d="M7 17L17 7M17 7H8M17 7v9" />
              </svg>
            </a>
          </div>
        </article>
      </div>

    </div>
    
  </section>
</template>
