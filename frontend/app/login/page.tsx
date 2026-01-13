'use client';

import { AuthProvider } from '@/contexts/AuthContext';
import Login from '@/components/Login';

export default function LoginPage() {
  return (
    <AuthProvider>
      <div className="flex min-h-screen items-center justify-center bg-gray-50">
        <Login />
      </div>
    </AuthProvider>
  );
}