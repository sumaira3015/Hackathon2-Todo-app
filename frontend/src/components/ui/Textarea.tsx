import React from 'react';
import { cn } from '@/lib/utils';
import styles from './Textarea.module.css';

interface TextareaProps extends React.TextareaHTMLAttributes<HTMLTextAreaElement> {
  label?: string;
  error?: string;
  helperText?: string;
  required?: boolean;
  showCounter?: boolean;
  maxLength?: number;
}

export const Textarea = React.forwardRef<HTMLTextAreaElement, TextareaProps>(
  ({ className, label, error, helperText, required, showCounter, maxLength, value, id, ...props }, ref) => {
    const textareaId = id || label?.toLowerCase().replace(/\s+/g, '-');
    const valueLength = typeof value === 'string' ? value.length : 0;

    return (
      <div className={styles.inputGroup}>
        {label && (
          <label htmlFor={textareaId} className={styles.label}>
            {label}
            {required && <span className={styles.required}>*</span>}
          </label>
        )}
        <textarea
          ref={ref}
          id={textareaId}
          className={cn(styles.textarea, error && styles.error, className)}
          maxLength={maxLength}
          value={value}
          {...props}
        />
        <div className={styles.meta}>
          {error && <p className={styles.errorText}>{error}</p>}
          {!error && helperText && <p className={styles.helperText}>{helperText}</p>}
          {showCounter && maxLength && (
            <p className={cn(styles.counter, valueLength > maxLength && styles.limit)}>
              {valueLength}/{maxLength}
            </p>
          )}
        </div>
      </div>
    );
  }
);

Textarea.displayName = 'Textarea';
