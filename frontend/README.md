# Todo App Frontend

A React-based frontend for the Todo application, built with Next.js 14+ and TypeScript.

## Quickstart

### Prerequisites

- Node.js 18+
- npm 10+

### Setup

1. Install dependencies:
   ```bash
   npm install
   ```

2. Configure environment:
   ```bash
   cp .env.example .env.local
   # Edit .env.local with your API URL
   ```

3. Start development server:
   ```bash
   npm run dev
   ```

4. Open http://localhost:3000

## API Configuration

Set `NEXT_PUBLIC_API_URL` to point to your backend API:

```
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

## Project Structure

```
frontend/
├── src/
│   ├── app/              # Next.js App Router pages
│   │   ├── page.tsx      # Main task list page
│   │   ├── layout.tsx    # Root layout
│   │   └── globals.css   # Global styles
│   ├── components/       # React components
│   │   ├── TaskList/     # Task list components
│   │   ├── TaskForm/     # Task form component
│   │   ├── Filters/      # Filter tabs
│   │   └── ui/           # Reusable UI components
│   ├── lib/              # Utilities
│   │   ├── api.ts        # API client
│   │   ├── types.ts      # TypeScript types
│   │   └── utils.ts      # Utility functions
│   └── hooks/            # Custom React hooks
├── package.json
├── tsconfig.json
├── vitest.config.ts
└── README.md
```

## Commands

```bash
npm run dev      # Start development server
npm run build    # Build for production
npm run start    # Run production server
npm run lint     # Run ESLint
npm run test     # Run tests (watch mode)
npm run test:run # Run tests once
```

## Testing

```bash
# Run tests once
npm run test:run

# Run with coverage
npm run test:run -- --coverage
```

## Tech Stack

- Next.js 14+ with App Router
- TypeScript 5.0+ with strict mode
- CSS Modules for styling
- Vitest + React Testing Library
