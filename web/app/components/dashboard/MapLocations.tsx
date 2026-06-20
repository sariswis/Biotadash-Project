import { useEffect, useRef } from 'react';
import Plotly from 'plotly.js-dist-min';
import { useTranslation } from 'react-i18next';

interface MapLocationProps {
    readonly places: Array<{
        readonly name: string;
        readonly latitude: number;
        readonly longitude: number;
        readonly numSubjects: number;
    }>;
}

export default function MapLocations({ title, data }: { title: string, data: MapLocationProps }) {
    const { t } = useTranslation();
    const plotRef = useRef<HTMLDivElement>(null);
    const plotCreated = useRef(false);

    useEffect(() => {
        if (!plotRef.current || plotCreated.current) return;

        const longitudes = data.places.map(place => place.longitude);
        const latitudes = data.places.map(place => place.latitude);
        const placeNames = data.places.map(place => place.name);
        const patientCounts = data.places.map(place => place.numSubjects);

        const hoverText = data.places.map(place =>
            `${place.name}<br>${t('labels.subjects')}: ${place.numSubjects}`
        );

        const plotData = [{
            type: 'scattermap' as any,
            mode: 'text+markers',
            name: "Places",
            lon: longitudes,
            lat: latitudes,
            text: placeNames,
            textposition: 'top right',
            textfont: {
                size: 12,
                color: '#000000',
                weight: 700,
                shadow: 'auto',
            },
            showlegend: false,
            marker: {
                // Size 4 when count <= 40, 25 when count >= 250
                size: patientCounts.map(count => Math.max(4, Math.min(count / 10, 25))),
                color: '#dc2626',
                opacity: 0.9,
            },
            hovertext: hoverText,
            hoverinfo: 'text',
        }];

        const layout = {
            autosize: true,
            map: {
                style: 'outdoors',
                center: {
                    lon: longitudes.reduce((a, b) => a + b, 0) / longitudes.length,
                    lat: latitudes.reduce((a, b) => a + b, 0) / latitudes.length
                },
                zoom: 4.4,
            },
            title: {
                text: title
            },
            margin: { t: 50, b: 0, l: 0, r: 0 },
        };

        const config = {
            responsive: true,
            displaylogo: false,
        };

        Plotly.newPlot(plotRef.current, plotData, layout, config);
        plotCreated.current = true;

        // Cleanup function
        return () => {
            if (plotRef.current) {
                Plotly.purge(plotRef.current);
                plotCreated.current = false;
            }
        };
    }, [data, title, t]);

    // Handle resize
    useEffect(() => {
        const handleResize = () => {
            if (plotRef.current && plotCreated.current) {
                Plotly.Plots.resize(plotRef.current);
            }
        };

        window.addEventListener('resize', handleResize);
        return () => window.removeEventListener('resize', handleResize);
    }, []);

    return (
        <div 
            ref={plotRef} 
            style={{ 
                width: '100%', 
                minHeight: '500px' 
            }}
        />
    );
}