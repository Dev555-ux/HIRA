"use client";

import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { api } from "@/lib/api";
import { useAuthContext } from "@/lib/auth-context";

const INSTAGRAM_STATUS_KEY = "instagram-status" as const;

export function useInstagramStatus() {
  const { getToken, isLoaded } = useAuthContext();
  return useQuery({
    queryKey: [INSTAGRAM_STATUS_KEY],
    queryFn: () => api.getInstagramStatus(getToken),
    enabled: isLoaded,
  });
}

export function useStartInstagramConnect() {
  const { getToken } = useAuthContext();
  return useMutation({
    mutationFn: () => api.startInstagramConnect(getToken),
  });
}

export function useDisconnectInstagram() {
  const { getToken } = useAuthContext();
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: () => api.disconnectInstagram(getToken),
    onSuccess: () => queryClient.invalidateQueries({ queryKey: [INSTAGRAM_STATUS_KEY] }),
  });
}
