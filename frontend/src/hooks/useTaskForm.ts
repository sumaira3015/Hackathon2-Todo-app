'use client';

import { useState, useCallback } from 'react';
import { validateTitle, validateDescription } from '@/lib/utils';

interface UseTaskFormReturn {
  title: string;
  setTitle: (value: string) => void;
  description: string;
  setDescription: (value: string) => void;
  titleError: string | null;
  descriptionError: string | null;
  isValid: boolean;
  reset: () => void;
  setInitialValues: (title: string, description: string | null) => void;
}

export function useTaskForm(initialTitle = '', initialDescription = ''): UseTaskFormReturn {
  const [title, setTitle] = useState(initialTitle);
  const [description, setDescription] = useState(initialDescription || '');

  const titleValidation = validateTitle(title);
  const descriptionValidation = validateDescription(description);

  const isValid = titleValidation.valid && descriptionValidation.valid;

  const reset = useCallback(() => {
    setTitle('');
    setDescription('');
  }, []);

  const setInitialValues = useCallback((t: string, d: string | null) => {
    setTitle(t);
    setDescription(d || '');
  }, []);

  return {
    title,
    setTitle,
    description,
    setDescription,
    titleError: titleValidation.error || null,
    descriptionError: descriptionValidation.error || null,
    isValid,
    reset,
    setInitialValues,
  };
}
