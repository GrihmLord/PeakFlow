import { useQuery } from "@tanstack/react-query";

const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:9000";

export function useLeads() {
    return useQuery({
        queryKey: ["leads"],
        queryFn: async () => {
            const res = await fetch(`${API_BASE}/leads/permits`);
            if (!res.ok) throw new Error("Failed to fetch leads");
            return res.json();
        }
    });
}

export function useContacts() {
    return useQuery({
        queryKey: ["contacts"],
        queryFn: async () => {
            const res = await fetch(`${API_BASE}/crm/contacts`);
            if (!res.ok) throw new Error("Failed to fetch contacts");
            return res.json();
        }
    });
}
