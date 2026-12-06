<script setup lang="ts">
const contacts = [
  {
    label: 'Email',
    handle: 'yasmmin.c.martins@gmail.com',
    href: 'mailto:yasmmin.c.martins@gmail.com',
    icon: 'mail',
  },
  {
    label: 'Google Scholar',
    handle: 'View Publications & Citations',
    href: 'https://scholar.google.com.br/citations?user=tSwLakcAAAAJ&hl=en',
    icon: 'scholar',
  },
  {
    label: 'LinkedIn',
    handle: 'Professional profile',
    href: 'https://www.linkedin.com/in/yasmmin-martins-34506a44',
    icon: 'linkedin',
  },
  {
    label: 'GitHub',
    handle: 'Check out the full set of repositories',
    href: 'https://github.com/YasCoMa',
    icon: 'github',
  },
]
</script>

<template>
  <section class="py-8">
    <div class="grid grid-cols-1 md:grid-cols-12 gap-10 items-center bg-white p-8 sm:p-10 rounded-2xl border border-slate-200 shadow-sm">
      
      <!-- Left Side: Circular Profile Photo -->
      <div class="md:col-span-5 flex flex-col items-center text-center">
        <div class="relative">
          <div class="w-48 h-48 sm:w-56 sm:h-56 rounded-full overflow-hidden ring-4 ring-indigo-50 border-2 border-indigo-200 shadow-md">
            <img
              src="@/assets/imgs/me.png"
              alt="Profile photo"
              class="w-full h-full object-cover"
            />
          </div>
          <span
            class="absolute bottom-3 right-3 w-4 h-4 bg-emerald-500 border-2 border-white rounded-full"
            title="Available for opportunities"
          ></span>
        </div>
        <h2 class="mt-4 text-xl font-bold text-slate-900">Yasmmin Martins</h2>
        <p class="text-sm text-slate-500">Researcher & Full-Stack Developer</p>
      </div>

      <!-- Right Side: Modern Contact Links -->
      <div class="md:col-span-7 space-y-6">
        <div>
          <h1 class="text-3xl font-bold tracking-tight text-slate-900">Get in Touch</h1>
          <p class="text-slate-600 mt-1">
            Feel free to reach out for collaborations, research discussions, or software projects.
          </p>
        </div>

        <div class="grid grid-cols-1 gap-3">
          <a
            v-for="item in contacts"
            :key="item.label"
            :href="item.href"
            :target="item.icon === 'mail' ? undefined : '_blank'"
            rel="noopener noreferrer"
            class="group flex items-center justify-between p-4 rounded-xl border border-slate-200 bg-slate-50/50 hover:bg-indigo-50/60 hover:border-indigo-300 transition-all duration-200"
          >
            <div class="flex items-center gap-4">
              <!-- Icon Container -->
              <div class="w-11 h-11 rounded-lg bg-white border border-slate-200 flex items-center justify-center text-slate-700 group-hover:text-indigo-600 group-hover:border-indigo-200 shadow-xs transition-colors">
                <!-- Email Icon -->
                <svg v-if="item.icon === 'mail'" class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M21.75 6.75v10.5a2.25 2.25 0 0 1-2.25 2.25h-15a2.25 2.25 0 0 1-2.25-2.25V6.75m19.5 0A2.25 2.25 0 0 0 19.5 4.5h-15a2.25 2.25 0 0 0-2.25 2.25m19.5 0v.243a2.25 2.25 0 0 1-1.07 1.916l-7.5 4.615a2.25 2.25 0 0 1-2.36 0L3.32 8.91a2.25 2.25 0 0 1-1.07-1.916V6.75" />
                </svg>

                <!-- Google Scholar (Academic Cap) Icon -->
                <svg v-else-if="item.icon === 'scholar'" class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M4.26 10.147a60.438 60.438 0 0 0-.491 6.347A48.62 48.62 0 0 1 12 20.904a48.62 48.62 0 0 1 8.232-4.41 60.46 60.46 0 0 0-.491-6.347m-15.482 0a50.636 50.636 0 0 0-2.658-.813A59.906 59.906 0 0 1 12 3.493a59.903 59.903 0 0 1 10.399 5.84c-.896.248-1.783.52-2.658.814m-15.482 0A50.717 50.717 0 0 1 12 13.489a50.702 50.702 0 0 1 7.74-3.342M6.75 15a.75.75 0 1 0 0-1.5.75.75 0 0 0 0 1.5Zm0 0v-3.675A55.378 55.378 0 0 1 12 8.443m-7.007 11.55A5.981 5.981 0 0 0 6.75 15.75v-1.5" />
                </svg>

                <!-- LinkedIn Icon -->
                <svg v-else-if="item.icon === 'linkedin'" class="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M19 3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14m-.5 15.5v-5.3a3.26 3.26 0 0 0-3.26-3.26c-.85 0-1.84.52-2.28 1.3v-1.11h-2.79v8.37h2.79v-4.93c0-.77.62-1.4 1.39-1.4a1.4 1.4 0 0 1 1.4 1.4v4.93h2.75M6.88 8.56a1.68 1.68 0 0 0 1.68-1.68c0-.93-.75-1.69-1.68-1.69a1.69 1.69 0 0 0-1.69 1.69c0 .93.76 1.68 1.69 1.68m1.39 9.94v-8.37H5.5v8.37h2.77z" />
                </svg>

                <!-- GitHub Icon -->
                <svg v-else-if="item.icon === 'github'" class="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                  <path fill-rule="evenodd" clip-rule="evenodd" d="M12 2C6.477 2 2 6.484 2 12.017c0 4.425 2.865 8.18 6.839 9.504.5.092.682-.217.682-.483 0-.237-.008-.868-.013-1.703-2.782.605-3.369-1.343-3.369-1.343-.454-1.158-1.11-1.466-1.11-1.466-.908-.62.069-.608.069-.608 1.003.07 1.53 1.032 1.53 1.032.892 1.53 2.341 1.088 2.91.832.092-.647.35-1.088.636-1.338-2.22-.253-4.555-1.113-4.555-4.951 0-1.093.39-1.988 1.029-2.688-.103-.253-.446-1.272.098-2.65 0 0 .84-.27 2.75 1.026A9.564 9.564 0 0 1 12 6.844a9.59 9.59 0 0 1 2.504.337c1.909-1.296 2.747-1.027 2.747-1.027.546 1.379.202 2.398.1 2.651.64.7 1.028 1.595 1.028 2.688 0 3.848-2.339 4.695-4.566 4.943.359.309.678.92.678 1.855 0 1.338-.012 2.419-.012 2.747 0 .268.18.58.688.482A10.02 10.02 0 0 0 22 12.017C22 6.484 17.522 2 12 2Z" />
                </svg>
              </div>

              <!-- Label & Handle -->
              <div>
                <p class="text-sm font-semibold text-slate-900 group-hover:text-indigo-600 transition-colors">
                  {{ item.label }}
                </p>
                <p class="text-xs text-slate-500">{{ item.handle }}</p>
              </div>
            </div>

            <!-- External Arrow -->
            <svg
              class="w-4 h-4 text-slate-400 group-hover:text-indigo-600 group-hover:translate-x-0.5 group-hover:-translate-y-0.5 transition-transform"
              fill="none"
              stroke="currentColor"
              stroke-width="2"
              viewBox="0 0 24 24"
            >
              <path stroke-linecap="round" stroke-linejoin="round" d="M4.5 19.5l15-15m0 0H8.25m11.25 0v11.25" />
            </svg>
          </a>
        </div>
      </div>

    </div>
  </section>
</template>
