// AudioFlow modification: inherited telemetry intentionally disabled.
export type AnalyticsEvent = "denoise_complete" | "start_recording" | "save_file" | "share_file";
export const initAnalytics = async (): Promise<void> => {};
export const trackAppEvent = async (_name: AnalyticsEvent, _props?: Record<string, string | number | boolean>): Promise<void> => {};
