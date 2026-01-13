'use client';

import { AuthProvider } from '@/contexts/AuthContext';
import ProtectedRoute from '@/components/ProtectedRoute';
import TodoList from '@/components/TodoList';

export default function DashboardPage() {
  return (
    <AuthProvider>
      <div className="min-h-screen bg-gray-50">
        <ProtectedRoute>
          <TodoList />
        </ProtectedRoute>
      </div>
    </AuthProvider>
  );
}