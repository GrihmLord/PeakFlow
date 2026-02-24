"use client";

import { Card, CardContent, CardHeader, CardTitle } from "../../../components/ui/card";
import { Badge } from "../../../components/ui/badge";
import { Button } from "../../../components/ui/button";
import { Users, UserPlus, MessageSquare, History } from "lucide-react";
import { useContacts } from "@/lib/api";

interface Contact {
    id: string;
    first_name: string;
    last_name: string;
    organization: string;
    type: string;
    source?: string;
    created_at: string;
}

export default function CRMPage() {
    const { data, isLoading, error } = useContacts();

    if (isLoading) return <div className="p-8 text-center text-slate-400">Loading Relationships...</div>;
    if (error) return <div className="p-8 text-center text-red-500">Error loading contacts.</div>;

    const contacts = (data as Contact[]) || [];

    return (
        <div className="space-y-6">
            <div className="flex justify-between items-center">
                <h1 className="text-3xl font-bold">Relationship CRM</h1>
                <Button className="bg-blue-600 hover:bg-blue-700">
                    <UserPlus className="h-4 w-4 mr-2" /> Add Connection
                </Button>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                <Card className="bg-blue-900/10 border-blue-900/50">
                    <CardHeader className="pb-2">
                        <CardTitle className="text-sm font-medium text-blue-400">Total Network</CardTitle>
                    </CardHeader>
                    <CardContent>
                        <div className="text-3xl font-bold">{contacts.length}</div>
                        <p className="text-xs text-slate-400">Trusted partners</p>
                    </CardContent>
                </Card>
                <Card className="bg-slate-900 border-slate-800">
                    <CardHeader className="pb-2">
                        <CardTitle className="text-sm font-medium text-slate-400">Adjusters</CardTitle>
                    </CardHeader>
                    <CardContent>
                        <div className="text-3xl font-bold">
                            {contacts.filter((c) => c.type === "Adjuster").length}
                        </div>
                        <p className="text-xs text-slate-400">Insurance network</p>
                    </CardContent>
                </Card>
                <Card className="bg-slate-900 border-slate-800">
                    <CardHeader className="pb-2">
                        <CardTitle className="text-sm font-medium text-slate-400">Agents</CardTitle>
                    </CardHeader>
                    <CardContent>
                        <div className="text-3xl font-bold">
                            {contacts.filter((c) => c.type === "Agent").length}
                        </div>
                        <p className="text-xs text-slate-400">Referral network</p>
                    </CardContent>
                </Card>
            </div>

            <div className="bg-slate-900 border border-slate-800 rounded-lg overflow-hidden">
                <div className="p-4 border-b border-slate-800 font-semibold">Active Relationships</div>
                <div className="divide-y divide-slate-800">
                    {contacts.map((contact) => (
                        <div key={contact.id} className="p-4 flex items-center justify-between hover:bg-slate-800/50 transition-colors">
                            <div className="flex items-center gap-4">
                                <div className="h-10 w-10 rounded-full bg-slate-800 flex items-center justify-center">
                                    <Users className="h-5 w-5 text-slate-400" />
                                </div>
                                <div>
                                    <p className="font-semibold">{contact.first_name} {contact.last_name}</p>
                                    <p className="text-sm text-slate-400">{contact.type} at {contact.organization}</p>
                                </div>
                            </div>
                            <div className="flex items-center gap-8">
                                <div className="text-right hidden sm:block">
                                    <Badge className="border-blue-900 text-blue-400">{contact.source || 'Direct'}</Badge>
                                    <p className="text-[10px] text-slate-500 mt-1 uppercase">Source</p>
                                </div>
                                <div className="text-right hidden sm:block">
                                    <p className="text-sm">{new Date(contact.created_at).toLocaleDateString()}</p>
                                    <p className="text-[10px] text-slate-500 uppercase">Since</p>
                                </div>
                                <div className="flex gap-2">
                                    <Button variant="ghost" size="icon"><MessageSquare className="h-4 w-4" /></Button>
                                    <Button variant="ghost" size="icon"><History className="h-4 w-4" /></Button>
                                </div>
                            </div>
                        </div>
                    ))}
                    {contacts.length === 0 && (
                        <div className="p-8 text-center text-slate-400 italic">No connections found in the database.</div>
                    )}
                </div>
            </div>
        </div>
    );
}
