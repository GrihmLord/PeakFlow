"use client";

import { Card, CardContent } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";
import { CheckCircle2, Clock, AlertTriangle, Hammer } from "lucide-react";

const jobs = [
    { id: "J001", address: "1234 W Layton Ave", crew: "Team Alpha", progress: 75, status: "In Progress" },
    { id: "J002", address: "5678 S 27th St", crew: "Team Beta", progress: 20, status: "Materials Ordered" },
    { id: "J003", address: "9101 E North Ave", crew: "Team Alpha", progress: 100, status: "Completed" },
    { id: "J004", address: "1122 W Capitol Dr", crew: "Unassigned", progress: 0, status: "Scheduled" },
];

export default function ProductionPage() {
    return (
        <div className="space-y-6">
            <div className="flex justify-between items-center">
                <h1 className="text-3xl font-bold">Production Ops</h1>
                <Button className="bg-blue-600 hover:bg-blue-700">
                    <Hammer className="h-4 w-4 mr-2" /> Schedule Job
                </Button>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
                <Card className="bg-slate-900 border-slate-800">
                    <CardContent className="pt-6">
                        <div className="flex items-center gap-3">
                            <Clock className="h-5 w-5 text-orange-500" />
                            <div>
                                <p className="text-2xl font-bold">8</p>
                                <p className="text-xs text-slate-400">Scheduled</p>
                            </div>
                        </div>
                    </CardContent>
                </Card>
                <Card className="bg-slate-900 border-slate-800">
                    <CardContent className="pt-6">
                        <div className="flex items-center gap-3">
                            <Hammer className="h-5 w-5 text-blue-500" />
                            <div>
                                <p className="text-2xl font-bold">14</p>
                                <p className="text-xs text-slate-400">Active Jobs</p>
                            </div>
                        </div>
                    </CardContent>
                </Card>
                <Card className="bg-slate-900 border-slate-800">
                    <CardContent className="pt-6">
                        <div className="flex items-center gap-3">
                            <CheckCircle2 className="h-5 w-5 text-green-500" />
                            <div>
                                <p className="text-2xl font-bold">52</p>
                                <p className="text-xs text-slate-400">Done (30d)</p>
                            </div>
                        </div>
                    </CardContent>
                </Card>
                <Card className="bg-red-900/10 border-red-900/50">
                    <CardContent className="pt-6">
                        <div className="flex items-center gap-3">
                            <AlertTriangle className="h-5 w-5 text-red-500" />
                            <div>
                                <p className="text-2xl font-bold">3</p>
                                <p className="text-xs text-slate-400">Delayed</p>
                            </div>
                        </div>
                    </CardContent>
                </Card>
            </div>

            <div className="bg-slate-900 border border-slate-800 rounded-lg">
                <div className="p-4 border-b border-slate-800 font-semibold">Live Job Board</div>
                <div className="p-0">
                    <div className="grid grid-cols-4 px-4 py-2 text-xs font-semibold text-slate-500 uppercase tracking-widest bg-slate-800/30">
                        <div>Property</div>
                        <div>Crew</div>
                        <div>Progress</div>
                        <div className="text-right">Status</div>
                    </div>
                    <div className="divide-y divide-slate-800">
                        {jobs.map((job) => (
                            <div key={job.id} className="grid grid-cols-4 px-4 py-4 items-center hover:bg-slate-800/50 transition-colors">
                                <div className="font-medium text-sm">{job.address}</div>
                                <div className="text-sm text-slate-400">{job.crew}</div>
                                <div className="pr-8">
                                    <div className="h-1.5 w-full bg-slate-800 rounded-full overflow-hidden">
                                        <div
                                            className="h-full bg-blue-500"
                                            style={{ width: `${job.progress}%` }}
                                        />
                                    </div>
                                    <p className="text-[10px] mt-1 text-slate-500">{job.progress}% Complete</p>
                                </div>
                                <div className="text-right">
                                    <Badge variant="outline" className={cn(
                                        "border-slate-700",
                                        job.status === "Completed" && "bg-green-900/20 text-green-400 border-green-900/50",
                                        job.status === "In Progress" && "bg-blue-900/20 text-blue-400 border-blue-900/50"
                                    )}>
                                        {job.status}
                                    </Badge>
                                </div>
                            </div>
                        ))}
                    </div>
                </div>
            </div>
        </div>
    );
}
