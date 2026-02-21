"use client";

import { useState } from "react";
import { Task, TaskCreate } from "@/lib/types";
import { createTask, updateTask } from "@/lib/api";

const initialState: TaskCreate = {
  title: "",
  description: "",
  status: "todo",
  priority: 1,
  due_date: undefined,
};

export default function TaskForm({ onSuccess }: { onSuccess?: () => void }) {
  const [task, setTask] = useState<TaskCreate>(initialState);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleChange = (
    e: React.ChangeEvent<
      HTMLInputElement | HTMLTextAreaElement | HTMLSelectElement
    >,
  ) => {
    const { name, value } = e.target;
    setTask((prev) => ({
      ...prev,
      [name]: name === "priority" ? Number(value) : value,
    }));
  };

  const handleSubmit = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    setLoading(true);
    setError(null);

    try {
      const payload = {
        ...task,
        due_date: null,
      };

      await createTask(payload);
      setTask(initialState);
      onSuccess?.();
    } catch (err) {
      setError("タスク作成に失敗しました");
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <div>
        <label>タイトル</label>
        <input
          name="title"
          value={task.title}
          onChange={handleChange}
          required
          className="border p-2 w-full"
        />
      </div>

      <div>
        <label>説明</label>
        <textarea
          name="description"
          value={task.description}
          onChange={handleChange}
          className="border p-2 w-full"
        />
      </div>

      <div>
        <label>ステータス</label>
        <select name="status" value={task.status} onChange={handleChange}>
          <option value="todo">TODO</option>
          <option value="in_progress">IN PROGRESS</option>
          <option value="done">DONE</option>
          <option value="blocked">BLOCKED</option>
        </select>
      </div>

      <div>
        <label>優先度</label>
        <input
          type="number"
          name="priority"
          value={task.priority}
          onChange={handleChange}
          min={1}
          className="border p-2 w-full"
        />
      </div>

      <div>
        <label>期限</label>
        <input
          type="date"
          name="due_date"
          value={task.due_date ?? ""}
          onChange={handleChange}
        />
      </div>

      {error && <p className="text-red-500">{error}</p>}

      <button
        type="submit"
        disabled={loading}
        className="bg-blue-500 text-white px-4 py-2"
      >
        {loading ? "作成中..." : "タスク作成"}
      </button>
    </form>
  );
}
