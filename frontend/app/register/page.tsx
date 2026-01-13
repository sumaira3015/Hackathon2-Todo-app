'use client';

import { AuthProvider } from '@/contexts/AuthContext';
import Register from '@/components/Register';

export default function RegisterPage() {
  return (
    <AuthProvider>
      <div className="flex min-h-screen items-center justify-center bg-gray-50">
        <Register />
      </div>
    </AuthProvider>
  );
}