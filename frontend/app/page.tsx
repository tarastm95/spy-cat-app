'use client';

import { useEffect, useState } from 'react';
import { SpyCat, fetchCats, createCat, updateCatSalary, deleteCat, CreateCatData } from '@/lib/api';

export default function Home() {
  const [cats, setCats] = useState<SpyCat[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [showAddForm, setShowAddForm] = useState(false);
  const [editingCat, setEditingCat] = useState<number | null>(null);

  useEffect(() => {
    loadCats();
  }, []);

  const loadCats = async () => {
    try {
      setLoading(true);
      setError(null);
      const data = await fetchCats();
      setCats(data);
    } catch (err) {
      setError('Error loading cats');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleAddCat = async (data: CreateCatData) => {
    try {
      setError(null);
      await createCat(data);
      await loadCats();
      setShowAddForm(false);
    } catch (err: any) {
      if (err.breed) {
        setError(err.breed[0]);
      } else if (err.error) {
        setError(err.error);
      } else {
        setError('Error creating cat');
      }
      throw err;
    }
  };

  const handleUpdateSalary = async (id: number, salary: number) => {
    try {
      setError(null);
      await updateCatSalary(id, salary);
      await loadCats();
      setEditingCat(null);
    } catch (err) {
      setError('Error updating salary');
    }
  };

  const handleDeleteCat = async (id: number) => {
    if (!confirm('Are you sure you want to delete this cat?')) {
      return;
    }
    
    try {
      setError(null);
      await deleteCat(id);
      await loadCats();
    } catch (err) {
      setError('Error deleting cat');
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl">Loading...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen p-8 bg-gray-50">
      <div className="max-w-7xl mx-auto">
        <div className="flex justify-between items-center mb-8">
          <h1 className="text-4xl font-bold">Spy Cat Agency 🐱</h1>
          <button
            onClick={() => setShowAddForm(!showAddForm)}
            className="bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700"
          >
            {showAddForm ? 'Cancel' : '+ Add Cat'}
          </button>
        </div>

        {error && (
          <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
            {error}
          </div>
        )}

        {showAddForm && (
          <AddCatForm onSubmit={handleAddCat} onCancel={() => setShowAddForm(false)} />
        )}

        <div className="bg-white rounded-lg shadow overflow-hidden">
          <table className="min-w-full divide-y divide-gray-200">
            <thead className="bg-gray-50">
              <tr>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Name</th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Breed</th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Experience (years)</th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Salary</th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Actions</th>
              </tr>
            </thead>
            <tbody className="bg-white divide-y divide-gray-200">
              {cats.length === 0 ? (
                <tr>
                  <td colSpan={5} className="px-6 py-4 text-center text-gray-500">
                    No cats yet. Add your first one!
                  </td>
                </tr>
              ) : (
                cats.map((cat) => (
                  <tr key={cat.id}>
                    <td className="px-6 py-4 whitespace-nowrap">{cat.name}</td>
                    <td className="px-6 py-4 whitespace-nowrap">{cat.breed}</td>
                    <td className="px-6 py-4 whitespace-nowrap">{cat.years_of_experience}</td>
                    <td className="px-6 py-4 whitespace-nowrap">
                      {editingCat === cat.id ? (
                        <EditSalaryForm
                          currentSalary={parseFloat(cat.salary)}
                          onSave={(salary) => handleUpdateSalary(cat.id, salary)}
                          onCancel={() => setEditingCat(null)}
                        />
                      ) : (
                        <span>${cat.salary}</span>
                      )}
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap">
                      {editingCat === cat.id ? null : (
                        <div className="flex gap-2">
                          <button
                            onClick={() => setEditingCat(cat.id)}
                            className="text-blue-600 hover:text-blue-800"
                          >
                            Edit
                          </button>
                          <button
                            onClick={() => handleDeleteCat(cat.id)}
                            className="text-red-600 hover:text-red-800"
                          >
                            Delete
                          </button>
                        </div>
                      )}
                    </td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

function AddCatForm({ onSubmit, onCancel }: { onSubmit: (data: CreateCatData) => Promise<void>; onCancel: () => void }) {
  const [formData, setFormData] = useState({
    name: '',
    breed: '',
    years_of_experience: '' as any,
    salary: '' as any,
  });
  const [submitting, setSubmitting] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setSubmitting(true);
    try {
      const dataToSubmit = {
        name: formData.name,
        breed: formData.breed,
        years_of_experience: Number(formData.years_of_experience),
        salary: Number(formData.salary),
      };
      await onSubmit(dataToSubmit);
      setFormData({ name: '', breed: '', years_of_experience: '', salary: '' } as any);
    } catch (err) {
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="bg-white p-6 rounded-lg shadow mb-6">
      <h2 className="text-2xl font-bold mb-4">Add New Spy Cat</h2>
      <form onSubmit={handleSubmit} className="grid grid-cols-2 gap-4">
        <div>
          <label className="block text-sm font-medium mb-1">Name</label>
          <input
            type="text"
            required
            value={formData.name}
            onChange={(e) => setFormData({ ...formData, name: e.target.value })}
            className="w-full border rounded px-3 py-2"
          />
        </div>
        <div>
          <label className="block text-sm font-medium mb-1">Breed</label>
          <input
            type="text"
            required
            value={formData.breed}
            onChange={(e) => setFormData({ ...formData, breed: e.target.value })}
            className="w-full border rounded px-3 py-2"
            placeholder="e.g., Persian"
          />
        </div>
        <div>
          <label className="block text-sm font-medium mb-1">Experience (years)</label>
          <input
            type="number"
            required
            min="0"
            value={formData.years_of_experience}
            onChange={(e) => setFormData({ ...formData, years_of_experience: e.target.value as any })}
            className="w-full border rounded px-3 py-2"
          />
        </div>
        <div>
          <label className="block text-sm font-medium mb-1">Salary ($)</label>
          <input
            type="number"
            required
            min="0"
            step="0.01"
            value={formData.salary}
            onChange={(e) => setFormData({ ...formData, salary: e.target.value as any })}
            className="w-full border rounded px-3 py-2"
          />
        </div>
        <div className="col-span-2 flex gap-2">
          <button
            type="submit"
            disabled={submitting}
            className="bg-green-600 text-white px-6 py-2 rounded hover:bg-green-700 disabled:bg-gray-400"
          >
            {submitting ? 'Adding...' : 'Add Cat'}
          </button>
          <button
            type="button"
            onClick={onCancel}
            className="bg-gray-300 text-gray-700 px-6 py-2 rounded hover:bg-gray-400"
          >
            Cancel
          </button>
        </div>
      </form>
    </div>
  );
}

function EditSalaryForm({ 
  currentSalary, 
  onSave, 
  onCancel 
}: { 
  currentSalary: number; 
  onSave: (salary: number) => void; 
  onCancel: () => void;
}) {
  const [salary, setSalary] = useState(currentSalary);

  return (
    <div className="flex gap-2 items-center">
      <input
        type="number"
        min="0"
        step="0.01"
        value={salary}
        onChange={(e) => setSalary(parseFloat(e.target.value))}
        className="border rounded px-2 py-1 w-24"
      />
      <button
        onClick={() => onSave(salary)}
        className="text-green-600 hover:text-green-800 text-sm"
      >
        ✓
      </button>
      <button
        onClick={onCancel}
        className="text-red-600 hover:text-red-800 text-sm"
      >
        ✕
      </button>
    </div>
  );
}
