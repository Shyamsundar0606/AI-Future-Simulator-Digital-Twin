export default function MissingFieldsAlert({ fields = [] }) {
  if (!fields.length) return null;

  return (
    <div className="rounded-lg border border-saffron/40 bg-saffron/10 px-4 py-3 text-sm text-stone-800">
      Missing fields: {fields.join(", ")}. Review and fill these before saving.
    </div>
  );
}
