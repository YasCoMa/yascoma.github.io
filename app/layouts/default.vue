<template>
  <div class="min-h-screen bg-slate-50 text-slate-900 flex flex-col">
    <header class="border-b border-slate-200 bg-white">
      <nav class="max-w-4xl mx-auto px-6 py-4 flex flex-wrap items-center justify-between gap-4">
        <NuxtLink to="/" class="font-bold text-lg tracking-tight">Scientific/Professional Portfolio</NuxtLink>
        <div class="flex flex-wrap gap-6 text-sm font-medium text-slate-600">
          <NuxtLink to="/" active-class="text-indigo-600">Home</NuxtLink>
          <NuxtLink to="/education" active-class="text-indigo-600">Education & Certification</NuxtLink>
          <NuxtLink to="/projects" active-class="text-indigo-600">Projects</NuxtLink>
          <NuxtLink to="/professional-experience" active-class="text-indigo-600">Professional Experience</NuxtLink>
          <NuxtLink to="/contact" active-class="text-indigo-600">Contact</NuxtLink>
        </div>
      </nav>
    </header>

    <main class="flex-1 max-w-4xl w-full mx-auto px-6 py-12">
      <slot />
    </main>

    <footer class="border-t border-slate-200 py-6 text-center text-sm text-slate-500">
      © {{ new Date().getFullYear() }} Yasmmin's Portfolio
    </footer>
  </div>
</template>
