import { useQuery } from "@tanstack/react-query";

// Use relative URL to leverage Next.js rewrites/proxy
const API_BASE = "/api";

async function robustFetch(url: string, options: RequestInit = {}, retries = 3) {
    let lastError: Error | unknown;

    for (let i = 0; i < retries; i++) {
        try {
            const res = await fetch(url, options);
            if (res.status === 404) return null; // Handle 404 gracefully
            if (!res.ok) throw new Error(`HTTP error! status: ${res.status}`);
            return await res.json();
        } catch (error) {
            lastError = error;
            console.warn(`Fetch attempt ${i + 1} failed: ${error}. Retrying...`);
            // Exponential backoff
            await new Promise(resolve => setTimeout(resolve, Math.pow(2, i) * 1000));
        }
    }

    throw lastError;
}

export function useLeads() {
    return useQuery({
        queryKey: ["leads"],
        queryFn: () => robustFetch(`${API_BASE}/leads/permits`)
    });
}

export function useContacts() {
    return useQuery({
        queryKey: ["contacts"],
        queryFn: () => robustFetch(`${API_BASE}/crm/contacts`)
    });
}
