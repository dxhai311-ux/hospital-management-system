-- Migration : V077
-- Description : Add updated_at column to public.appointment table
-- Author : Xuan Hai
-- Date : 2026-12-27

ALTER TABLE public.appointment
    ADD COLUMN updated_at TIMESTAMPTZ DEFAULT NOW() NOT NULL;