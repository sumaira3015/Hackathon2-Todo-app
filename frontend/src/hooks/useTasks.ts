'use client';

import { useState, useCallback, useEffect } from 'react';
import { Task, TaskCreate, TaskUpdate, FilterStatus } from '@/lib/types';
import { taskAPI } from '@/lib/api';

interface UseTasksReturn {
  tasks: Task[];
  loading: boolean;
  error: string | null;
  createTask: (data: TaskCreate) => Promise<Task>;
  updateTask: (id: number, data: TaskUpdate) => Promise<Task>;
  deleteTask: (id: number) => Promise<void>;
  toggleComplete: (id: number, completed: boolean) => Promise<Task>;
  refreshTasks: (filter?: FilterStatus) => Promise<void>;
}

export function useTasks(): UseTasksReturn {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const refreshTasks = useCallback(async (filter?: FilterStatus) => {
    setLoading(true);
    setError(null);
    try {
      let completed: boolean | undefined;
      if (filter === 'active') completed = false;
      else if (filter === 'completed') completed = true;

      const response = await taskAPI.list(completed);
      setTasks(response.tasks);
    } catch (err) {
      const message = err instanceof Error ? err.message : 'Failed to fetch tasks';
      setError(message);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    refreshTasks();
  }, [refreshTasks]);

  const createTask = useCallback(async (data: TaskCreate): Promise<Task> => {
    setError(null);
    try {
      const newTask = await taskAPI.create(data);
      setTasks(prev => [newTask, ...prev]);
      return newTask;
    } catch (err) {
      const message = err instanceof Error ? err.message : 'Failed to create task';
      setError(message);
      throw err;
    }
  }, []);

  const updateTask = useCallback(async (id: number, data: TaskUpdate): Promise<Task> => {
    setError(null);
    try {
      const updatedTask = await taskAPI.update(id, data);
      setTasks(prev => prev.map(task => task.id === id ? updatedTask : task));
      return updatedTask;
    } catch (err) {
      const message = err instanceof Error ? err.message : 'Failed to update task';
      setError(message);
      throw err;
    }
  }, []);

  const deleteTask = useCallback(async (id: number): Promise<void> => {
    setError(null);
    try {
      await taskAPI.delete(id);
      setTasks(prev => prev.filter(task => task.id !== id));
    } catch (err) {
      const message = err instanceof Error ? err.message : 'Failed to delete task';
      setError(message);
      throw err;
    }
  }, []);

  const toggleComplete = useCallback(async (id: number, completed: boolean): Promise<Task> => {
    const task = completed
      ? await taskAPI.complete(id)
      : await taskAPI.incomplete(id);
    setTasks(prev => prev.map(t => t.id === id ? task : t));
    return task;
  }, []);

  return {
    tasks,
    loading,
    error,
    createTask,
    updateTask,
    deleteTask,
    toggleComplete,
    refreshTasks,
  };
}
