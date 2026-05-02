export default function CategorySelector({ value, categories = [], onChange }) {
  return (
    <select className="field" value={value} onChange={(event) => onChange(event.target.value)}>
      {categories.map((category) => (
        <option key={category} value={category}>{category}</option>
      ))}
    </select>
  );
}
