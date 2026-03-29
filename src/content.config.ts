import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const tutorials = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/tutorials' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    difficulty: z.enum(['beginner', 'intermediate', 'advanced']),
    order: z.number(),
    section: z.string(),
    readingTime: z.string().optional(),
    prerequisites: z.array(z.string()).optional(),
    objectives: z.array(z.string()).optional(),
    draft: z.boolean().optional(),
  }),
});

const gettingStarted = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/getting-started' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    order: z.number(),
    readingTime: z.string().optional(),
    objectives: z.array(z.string()).optional(),
    draft: z.boolean().optional(),
  }),
});

const mixNMatch = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/mix-n-match' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    order: z.number(),
    readingTime: z.string().optional(),
    objectives: z.array(z.string()).optional(),
    draft: z.boolean().optional(),
  }),
});

const videos = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/videos' }),
  schema: z.object({
    title: z.string(),
    youtubeId: z.string(),
    channel: z.string(),
    difficulty: z.enum(['beginner', 'intermediate', 'advanced']),
    tags: z.array(z.string()),
    type: z.enum(['tutorial', 'match', 'reveal']),
    duration: z.string(),
    description: z.string().optional(),
  }),
});

export const collections = { tutorials, 'getting-started': gettingStarted, 'mix-n-match': mixNMatch, videos };
