"use client";

import {
    Table,
    TableBody,
    TableCell,
    TableHead,
    TableHeader,
    TableRow
} from "../../../components/ui/table";
import { Badge } from "../../../components/ui/badge";
import { Button } from "../../../components/ui/button";
import { Input } from "../../../components/ui/input";
import { Search, Filter, Plus } from "lucide-react";
import { useLeads } from "@/lib/api";
import dynamic from "next/dynamic";

const Map = dynamic(() => import("@/components/Map"), { ssr: false });

interface Lead {
    id: string;
    address: string;
    lat: number;
    lng: number;
    permit_type: string;
    applied_date: string;
    estimated_cost: number;
    status: string;
}

interface MarkerData {
    lat: number;
    lng: number;
    label?: string;
}

export default function LeadsPage() {
    const { data, isLoading, error } = useLeads();

    const leads = (data as Lead[]) || [];

    const markers: MarkerData[] = leads.map((lead) => ({
        lat: lead.lat,
        lng: lead.lng,
        label: lead.address
    })).filter((m) => m.lat && m.lng);

    if (isLoading) return <div className="p-8 text-center text-slate-300">Loading National Roofing Leads...</div>;
    if (error) return <div className="p-8 text-center text-red-500">Error loading leads. Is the backend running?</div>;

    return (
        <div className="space-y-6">
            <div className="flex justify-between items-center">
                <h1 className="text-3xl font-bold">Leads Management</h1>
                <Button className="bg-blue-600 hover:bg-blue-700">
                    <Plus className="h-4 w-4 mr-2" /> Add Lead
                </Button>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                <div className="lg:col-span-2 rounded-lg overflow-hidden border border-slate-800 bg-slate-900 h-[400px]">
                    <Map markers={markers} />
                </div>
                <div className="bg-slate-900 p-6 rounded-lg border border-slate-800 space-y-4">
                    <h2 className="text-xl font-semibold">Lead Statistics</h2>
                    <div className="space-y-2">
                        <div className="flex justify-between">
                            <span className="text-slate-400">Total Leads Found</span>
                            <span className="font-bold">{leads.length}</span>
                        </div>
                        <div className="flex justify-between">
                            <span className="text-slate-400">High Score (&gt;80)</span>
                            <span className="font-bold text-green-400">
                                {leads.filter((l) => l.estimated_cost > 20000).length}
                            </span>
                        </div>
                    </div>
                </div>
            </div>

            <div className="flex gap-4 items-center bg-slate-900 p-4 rounded-lg border border-slate-800">
                <div className="relative flex-1">
                    <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-500" />
                    <Input placeholder="Search address, owner, or parcel..." className="pl-10 bg-slate-800 border-slate-700" />
                </div>
                <Button variant="outline" className="border-slate-700">
                    <Filter className="h-4 w-4 mr-2" /> Filter
                </Button>
            </div>

            <div className="rounded-md border border-slate-800 bg-slate-900">
                <Table>
                    <TableHeader>
                        <TableRow className="border-slate-800 hover:bg-transparent">
                            <TableHead className="text-slate-400">Address</TableHead>
                            <TableHead className="text-slate-400">Type</TableHead>
                            <TableHead className="text-slate-400">Applied Date</TableHead>
                            <TableHead className="text-slate-400">Est. Cost</TableHead>
                            <TableHead className="text-slate-400">Status</TableHead>
                            <TableHead className="text-right text-slate-400">Action</TableHead>
                        </TableRow>
                    </TableHeader>
                    <TableBody>
                        {leads.map((lead) => (
                            <TableRow key={lead.id} className="border-slate-800 hover:bg-slate-800/50">
                                <TableCell className="font-medium">{lead.address}</TableCell>
                                <TableCell>
                                    <Badge className="border-slate-700">{lead.permit_type}</Badge>
                                </TableCell>
                                <TableCell>{new Date(lead.applied_date).toLocaleDateString()}</TableCell>
                                <TableCell>
                                    <span className="font-bold text-blue-400">
                                        ${Number(lead.estimated_cost).toLocaleString()}
                                    </span>
                                </TableCell>
                                <TableCell>
                                    <Badge className="bg-blue-900/50 text-blue-300 hover:bg-blue-900/50">{lead.status}</Badge>
                                </TableCell>
                                <TableCell className="text-right">
                                    <Button variant="ghost" size="sm" className="text-slate-400 hover:text-white">Convert</Button>
                                </TableCell>
                            </TableRow>
                        ))}
                    </TableBody>
                </Table>
            </div>
        </div>
    );
}
