export default function SimpleFooter() {
  return (
    <footer className="text-gray-800 py-5 w-full mt-0 w-full">
      <div className="container mx-auto text-center">
        <p>&copy; {new Date().getFullYear()} BiotaDash.</p>
      </div>
    </footer>
  );
}