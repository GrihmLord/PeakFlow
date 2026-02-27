"use client";

import { useEffect, useRef } from "react";
import mapboxgl from "mapbox-gl";
import "mapbox-gl/dist/mapbox-gl.css";

mapboxgl.accessToken = process.env.NEXT_PUBLIC_MAPBOX_ACCESS_TOKEN || "";
const hasToken = !!mapboxgl.accessToken && mapboxgl.accessToken !== "your_mapbox_token_here";

interface MarkerData {
  lng: number;
  lat: number;
  label?: string;
}

interface MapProps {
  center?: [number, number];
  zoom?: number;
  markers?: MarkerData[];
}

export default function Map({ center = [-96.5795, 39.8283], zoom = 3.5, markers = [] }: MapProps) {
  const mapContainer = useRef<HTMLDivElement>(null);
  const map = useRef<mapboxgl.Map | null>(null);
  const markerRefs = useRef<mapboxgl.Marker[]>([]);

  useEffect(() => {
    if (map.current || !mapContainer.current) return;

    if (!mapboxgl.accessToken) {
      console.warn("Mapbox access token is missing.");
      return;
    }

    map.current = new mapboxgl.Map({
      container: mapContainer.current,
      style: "mapbox://styles/mapbox/dark-v11",
      center: center,
      zoom: zoom,
    });

    map.current.addControl(new mapboxgl.NavigationControl());

    return () => {
      map.current?.remove();
    };
  }, [center, zoom]);

  useEffect(() => {
    if (!map.current) return;

    // Remove existing markers
    markerRefs.current.forEach(m => m.remove());
    markerRefs.current = [];

    // Add new markers
    markers.forEach(m => {
      const marker = new mapboxgl.Marker({ color: "#3b82f6" })
        .setLngLat([m.lng, m.lat])
        .setPopup(new mapboxgl.Popup().setHTML(`<h3>${m.label || "Lead"}</h3>`))
        .addTo(map.current!);
      markerRefs.current.push(marker);
    });
  }, [markers]);

  return (
    <div ref={mapContainer} className="w-full h-full rounded-lg min-h-[400px] relative">
      {!hasToken && (
        <div className="absolute inset-0 flex items-center justify-center bg-slate-800 rounded-lg border border-dashed border-slate-700 p-4 text-center">
          <div className="space-y-2">
            <p className="text-slate-400">Mapbox Token Missing</p>
            <p className="text-xs text-slate-500">Configure NEXT_PUBLIC_MAPBOX_ACCESS_TOKEN in .env.local to enable geospatial visualization.</p>
          </div>
        </div>
      )}
    </div>
  );
}
