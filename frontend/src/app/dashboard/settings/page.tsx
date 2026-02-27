"use client";

import { Card, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Badge } from "@/components/ui/badge";
import {
    Settings,
    Key,
    Users,
    Building2,
    Bell,
    ShieldCheck,
    Save,
    Map as MapIcon,
    Globe,
    Zap
} from "lucide-react";
import { cn } from "@/lib/utils";

const team = [
    { name: "John Weaver", email: "john@peakflowmke.com", role: "Admin", status: "Active" },
    { name: "Sarah Miller", email: "sarah@peakflowmke.com", role: "Sales", status: "Active" },
    { name: "Mike Chen", email: "mike@peakflowmke.com", role: "Production", status: "Away" },
];

export default function SettingsPage() {
    return (
        <div className="space-y-8 max-w-5xl">
            <div className="flex justify-between items-center">
                <div>
                    <h1 className="text-3xl font-bold">Settings</h1>
                    <p className="text-slate-400">Manage your Global Roofing OS configuration</p>
                </div>
                <Button className="bg-blue-600 hover:bg-blue-700 shadow-lg shadow-blue-500/20">
                    <Save className="h-4 w-4 mr-2" /> Save Changes
                </Button>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
                {/* Sidebar Nav */}
                <div className="space-y-1">
                    {[
                        { name: "Organization", icon: Building2, active: true },
                        { name: "Integrations", icon: Zap, active: false },
                        { name: "Team Members", icon: Users, active: false },
                        { name: "Security", icon: ShieldCheck, active: false },
                        { name: "Notifications", icon: Bell, active: false },
                    ].map((item) => (
                        <button
                            key={item.name}
                            className={cn(
                                "w-full flex items-center gap-3 px-4 py-2 rounded-lg text-sm font-medium transition-all",
                                item.active
                                    ? "bg-blue-600/10 text-blue-400 border border-blue-500/20"
                                    : "text-slate-400 hover:text-slate-200 hover:bg-slate-800/50"
                            )}
                        >
                            <item.icon className="h-4 w-4" />
                            {item.name}
                        </button>
                    ))}
                </div>

                {/* Main Content Area */}
                <div className="md:col-span-2 space-y-8">
                    {/* Organization Section */}
                    <Card className="bg-slate-900 border-slate-800">
                        <div className="p-6 border-b border-slate-800">
                            <h2 className="text-lg font-semibold flex items-center gap-2">
                                <Building2 className="h-5 w-5 text-blue-500" />
                                Organization Profile
                            </h2>
                        </div>
                        <CardContent className="p-6 space-y-4">
                            <div className="grid grid-cols-2 gap-4">
                                <div className="space-y-2">
                                    <label className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Company Name</label>
                                    <Input defaultValue="PeakFlow MKE" className="bg-slate-950 border-slate-800 focus:border-blue-500/50" />
                                </div>
                                <div className="space-y-2">
                                    <label className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Primary Service</label>
                                    <Input defaultValue="Roofing & Restoration" className="bg-slate-950 border-slate-800 focus:border-blue-500/50" />
                                </div>
                            </div>
                            <div className="space-y-2">
                                <label className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Business Address</label>
                                <Input defaultValue="Chicago, IL, USA" className="bg-slate-950 border-slate-800 focus:border-blue-500/50" />
                            </div>
                        </CardContent>
                    </Card>

                    {/* API Integrations Section */}
                    <Card className="bg-slate-900 border-slate-800">
                        <div className="p-6 border-b border-slate-800">
                            <h2 className="text-lg font-semibold flex items-center gap-2">
                                <Key className="h-5 w-5 text-blue-500" />
                                API & Integrations
                            </h2>
                        </div>
                        <CardContent className="p-6 space-y-6">
                            <div className="space-y-4">
                                <div className="flex items-center justify-between p-4 rounded-xl bg-slate-950 border border-slate-800/50">
                                    <div className="flex items-center gap-3">
                                        <div className="p-2 bg-blue-500/10 rounded-lg">
                                            <MapIcon className="h-5 w-5 text-blue-500" />
                                        </div>
                                        <div>
                                            <p className="font-medium">Mapbox GL</p>
                                            <p className="text-xs text-slate-500 italic">pk.eyJ1IjoiYm9iYnkuLi4=</p>
                                        </div>
                                    </div>
                                    <Button variant="ghost" size="sm" className="text-blue-400 hover:text-blue-300 hover:bg-blue-400/10">Configure</Button>
                                </div>

                                <div className="flex items-center justify-between p-4 rounded-xl bg-slate-950 border border-slate-800/50">
                                    <div className="flex items-center gap-3">
                                        <div className="p-2 bg-purple-500/10 rounded-lg">
                                            <Zap className="h-5 w-5 text-purple-500" />
                                        </div>
                                        <div>
                                            <p className="font-medium">OpenAI (GTM-4o)</p>
                                            <p className="text-xs text-slate-500 italic">sk-proj-49B... (Connected)</p>
                                        </div>
                                    </div>
                                    <Button variant="ghost" size="sm" className="text-purple-400 hover:text-purple-300 hover:bg-purple-400/10">Status</Button>
                                </div>

                                <div className="flex items-center justify-between p-4 rounded-xl bg-slate-950 border border-slate-800/50">
                                    <div className="flex items-center gap-3">
                                        <div className="p-2 bg-emerald-500/10 rounded-lg">
                                            <Globe className="h-5 w-5 text-emerald-500" />
                                        </div>
                                        <div>
                                            <p className="font-medium">National Socrata Network</p>
                                            <p className="text-xs text-slate-500">Auto-syncing every 6 hours</p>
                                        </div>
                                    </div>
                                    <Badge className="bg-emerald-900/20 text-emerald-400 border-emerald-500/20">Active</Badge>
                                </div>
                            </div>
                        </CardContent>
                    </Card>

                    {/* Team Management */}
                    <Card className="bg-slate-900 border-slate-800">
                        <div className="p-6 border-b border-slate-800 flex justify-between items-center">
                            <h2 className="text-lg font-semibold flex items-center gap-2">
                                <Users className="h-5 w-5 text-blue-500" />
                                Team Access
                            </h2>
                            <Button size="sm" variant="outline" className="border-slate-800 hover:bg-slate-800">Invite User</Button>
                        </div>
                        <CardContent className="p-0">
                            <div className="divide-y divide-slate-800">
                                {team.map((member) => (
                                    <div key={member.email} className="p-4 flex items-center justify-between hover:bg-slate-800/30 transition-colors">
                                        <div className="flex items-center gap-3">
                                            <div className="h-8 w-8 rounded-full bg-slate-800 border border-slate-700 flex items-center justify-center text-xs font-bold text-slate-300">
                                                {member.name.split(' ').map(n => n[0]).join('')}
                                            </div>
                                            <div>
                                                <p className="text-sm font-medium">{member.name}</p>
                                                <p className="text-[10px] text-slate-500 tracking-tight">{member.email}</p>
                                            </div>
                                        </div>
                                        <div className="flex items-center gap-4">
                                            <Badge variant="outline" className="text-[10px] border-slate-700 font-normal uppercase tracking-widest text-slate-400">{member.role}</Badge>
                                            <div className={cn(
                                                "h-2 w-2 rounded-full",
                                                member.status === "Active" ? "bg-green-500 shadow-[0_0_8px_rgba(34,197,94,0.5)]" : "bg-orange-500"
                                            )} />
                                        </div>
                                    </div>
                                ))}
                            </div>
                        </CardContent>
                    </Card>
                </div>
            </div>
        </div>
    );
}
