<script setup lang="ts">

useHead({  title: 'Homepage' });

</script>

<template>
  <section class="space-y-6 py-10">
    <p class="text-indigo-600 font-semibold">Hello, I'm Yasmmin</p>
    <h1 class="text-4xl sm:text-5xl font-extrabold tracking-tight">
      Bioinformatics researcher & Data Scientist & Full-Stack Developer
    </h1>
    
    <p class="text-lg text-slate-600 max-w-2xl">
      I am a chameleon that is able to build API and user interface infrastructure for web applications using a variety of technology stacks.<br />
      In parallel, I also use data science skills to analyze large amount of data (like multi-omic), implementing machine learning workflows and, more recently, applying agentic ai automation mainly in the context of bioinformatics.<br /><br />
      
      I always have some side project going on and a scheduled plan to finish them on my free time when i want to learn about something or when an interesting dataset is published. Some of these projects lead to a deeper analysis, then I also write about the results obtained from them in the form of a structured article (<a href="https://github.com/YasCoMa/ner-fair-workflow/blob/master/experiment_report/nerfairwf_pico_paper.pdf" target="_blank" class="text-[#3884fc]" >Example in NLP (FAIR and reproducible workflow for NER, with application in clinical trials context)</a> and <a href="https://www.medrxiv.org/content/10.1101/2023.09.27.23296213v1" target="_blank" class="text-[#3884fc]" > Example in bioinformatics for drug ranking applying in public cancer omics data (former ICGC)</a>). <br /><br />
      
      I truly love participating in open-science events when external people are invited to come with their families into the research institutions to get to know what we do. In every possible opportunity to participate of such events wherever I am working, I take the chance, either being part of the organization/coordination staff or inventing strategies to give short courses in a creative manner for public with all levels of knowledge about programming. Recently, together with my former colleagues IRB Barcelona, I developed an <a href="https://yascoma.github.io/ai_learning_app/" target="_blank" class="text-[#3884fc]" >AI learning app</a> that we used in 2024 and 2025 open day event editions to illustrate the application and mechanisms of classification models.<br /><br />
      
      My favorite hobbies are my creative writing endless project, in which i add a page per day continuing a story as those epic novels from Victor Hugo or Proust. I also dedicate at least 1 hour of my day to do a routine of physical exercises (in-house functional training and running), but actually I love swimming. Sometimes, when I am inspired, I like to try to reproduce some exotic recipes of fruit & oat-based combinations to make cookies and cakes on weekends.
      
    </p>
    <div class="flex gap-4 pt-2">
      <NuxtLink to="/projects" class="px-5 py-2.5 bg-indigo-600 text-white rounded-lg font-medium hover:bg-indigo-700">
        View All projects
      </NuxtLink>
      <NuxtLink to="/professional-experience" class="px-5 py-2.5 bg-blue-600 text-white rounded-lg font-medium hover:bg-blue-700">
        View Work Experience
      </NuxtLink>
      <NuxtLink to="/contact" class="px-5 py-2.5 border border-slate-300 rounded-lg font-medium hover:bg-slate-100">
        Get in Touch
      </NuxtLink>
    </div>
  </section>
</template>
