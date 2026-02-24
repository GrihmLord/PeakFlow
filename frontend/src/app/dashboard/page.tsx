"use client";

import dynamic from "next/dynamic";
const Map = dynamic(() => import("@/components/Map"), { ssr: false });
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";

export default function DashboardPage() {
    return (
        <div className="space-y-8">
            <div className="flex justify-between items-center">
                <div>
                    <h1 className="text-3xl font-bold">Market Intelligence</h1>
                    <p className="text-slate-400">Milwaukee Regional Targeting OS</p>
                </div>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                <Card className="lg:col-span-2 bg-slate-900 border-slate-800 overflow-hidden h-[600px]">
                    <CardHeader className="p-4 border-b border-slate-800">
                        <CardTitle className="text-lg">Targeting Map</CardTitle>
                    </CardHeader>
                    <CardContent className="p-0 h-full">
                        <Map />
                    </CardContent>
                </Card>

                <Card className="bg-slate-900 border-slate-800">
                    <CardHeader>
                        <CardTitle className="text-lg">Top Streets Selection</CardTitle>
                    </CardHeader>
                    <CardContent>
                        <div className="space-y-4">
                            {[
                                { street: "W Layton Ave", leads: 42, score: 92 },
                                { street: "S 27th St", leads: 38, score: 88 },
                                { street: "E North Ave", leads: 31, score: 85 },
                                { street: "W Capitol Dr", leads: 27, score: 81 },
                            ].map((item, i) => (
                                <div key={i} className="flex items-center justify-between p-3 rounded-lg bg-slate-800/50">
                                    <div>
                                        <p className="font-semibold">{item.street}</p>
                                        <p className="text-xs text-slate-400">{item.leads} active leads</p>
                                    </div>
                                    <div className="text-right">
                                        <p className="text-blue-400 font-bold">{item.score}</p>
                                        <p className="text-[10px] text-slate-500 uppercase tracking-widest">Score</p>
                                    </div>
                                </div>
                            ))}
                        </div>
                    </CardContent>
                </Card>
            </div>
        </div>
    );
}
