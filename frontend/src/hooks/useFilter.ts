'use client';

import { useState, useCallback } from 'react';
import { FilterStatus } from '@/lib/types';

export function useFilter(initialStatus: FilterStatus = 'all'): [FilterStatus, (status: FilterStatus) => void] {
  const [filter, setFilter] = useState<FilterStatus>(initialStatus);

  const setFilterStatus = useCallback((status: FilterStatus) => {
    setFilter(status);
  }, []);

  return [filter, setFilterStatus];
}
