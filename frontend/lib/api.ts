const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api';

export interface SpyCat {
  id: number;
  name: string;
  years_of_experience: number;
  breed: string;
  salary: string;
  created_at: string;
  updated_at: string;
}

export interface CreateCatData {
  name: string;
  years_of_experience: number;
  breed: string;
  salary: number;
}

export async function fetchCats(): Promise<SpyCat[]> {
  const res = await fetch(`${API_URL}/cats/`, {
    cache: 'no-store',
  });
  
  if (!res.ok) {
    throw new Error('Failed to fetch cats');
  }
  
  return res.json();
}

export async function createCat(data: CreateCatData): Promise<SpyCat> {
  const res = await fetch(`${API_URL}/cats/`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(data),
  });
  
  if (!res.ok) {
    const error = await res.json();
    throw error;
  }
  
  return res.json();
}

export async function updateCatSalary(id: number, salary: number): Promise<SpyCat> {
  const res = await fetch(`${API_URL}/cats/${id}/`, {
    method: 'PATCH',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ salary }),
  });
  
  if (!res.ok) {
    const error = await res.json();
    throw error;
  }
  
  return res.json();
}

export async function deleteCat(id: number): Promise<void> {
  const res = await fetch(`${API_URL}/cats/${id}/`, {
    method: 'DELETE',
  });
  
  if (!res.ok) {
    throw new Error('Failed to delete cat');
  }
}

