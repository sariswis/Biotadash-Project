import { Skeleton } from "~/components/ui/skeleton"
 
export function SkeletonPlot() {
  return (
    <div className="flex flex-col space-y-3 h-full w-full">
        <Skeleton className="flex-grow w-full rounded-xl" />
        <div className="space-y-2">
            <Skeleton className="h-4 w-full" />
            <Skeleton className="h-4 w-4/5" />
        </div>
    </div>
  )
}