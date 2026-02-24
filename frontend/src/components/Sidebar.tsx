"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import {
    BarChart3,
    Map as MapIcon,
    Users,
    Target,
    Hammer,
    Settings,
    Layers
} from "lucide-react";
import { cn } from "@/lib/utils";

const items = [
    { name: "Market Intel", href: "/dashboard", icon: MapIcon },
    { name: "Leads", href: "/dashboard/leads", icon: Target },
    { name: "CRM", href: "/dashboard/crm", icon: Users },
    { name: "Production", href: "/dashboard/production", icon: Hammer },
    { name: "Analytics", href: "/dashboard/analytics", icon: BarChart3 },
    { name: "Settings", href: "/dashboard/settings", icon: Settings },
];

export function Sidebar() {
    const pathname = usePathname();

    return (
        <div className="w-64 border-r border-slate-800 bg-slate-900 flex flex-col pt-8">
            <div className="px-6 mb-8 flex items-center gap-2">
                <Layers className="h-6 w-6 text-blue-500" />
                <span className="text-xl font-bold tracking-tight">PeakFlow MKE</span>
            </div>
            <nav className="flex-1 px-4 space-y-1">
                {items.map((item) => (
                    <Link
                        key={item.href}
                        href={item.href}
                        className={cn(
                            "flex items-center gap-3 px-3 py-2 rounded-md transition-colors",
                            pathname === item.href
                                ? "bg-slate-800 text-blue-400"
                                : "text-slate-400 hover:text-slate-100 hover:bg-slate-800"
                        )}
                    >
                        <item.icon className="h-5 w-5" />
                        <span className="font-medium text-sm">{item.name}</span>
                    </Link>
                ))}
            </nav>
        </div>
    );
}
