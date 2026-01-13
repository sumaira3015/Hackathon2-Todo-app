import Link from 'next/link';

export default function Home() {
  return (
    <div className="flex min-h-screen items-center justify-center bg-gray-50">
      <main className="flex min-h-screen w-full max-w-3xl flex-col items-center justify-between py-32 px-16 bg-white">
        <div className="flex flex-col items-center gap-6 text-center">
          <h1 className="max-w-xs text-3xl font-semibold leading-10 tracking-tight text-black">
            Welcome to Todo App
          </h1>
          <p className="max-w-md text-lg leading-8 text-gray-600">
            Manage your tasks efficiently with our secure and easy-to-use application.
          </p>
          <div className="flex flex-col gap-4 text-base font-medium">
            <Link
              href="/login"
              className="flex h-12 w-full items-center justify-center rounded-full bg-blue-600 px-5 text-white transition-colors hover:bg-blue-700 md:w-[158px]"
            >
              Sign In
            </Link>
            <Link
              href="/register"
              className="flex h-12 w-full items-center justify-center rounded-full border border-solid border-gray-300 px-5 transition-colors hover:border-transparent hover:bg-gray-100 md:w-[158px]"
            >
              Sign Up
            </Link>
          </div>
        </div>
      </main>
    </div>
  );
}
