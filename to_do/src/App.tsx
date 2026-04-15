import { useState, useMemo } from 'react';
import './App.css';

// --- 타입 정의 (Types) ---
interface Task {
  id: string;
  text: string;
  completed: boolean;
  createdAt: number;
}

type FilterType = 'all' | 'active' | 'completed';

// --- 커스텀 훅 (Hooks) ---
function useLocalStorage<T>(key: string, initialValue: T): [T, (value: T) => void] {
  const readValue = (): T => {
    try {
      const item = window.localStorage.getItem(key);
      return item ? JSON.parse(item) : initialValue;
    } catch (error) {
      return initialValue;
    }
  };

  const [storedValue, setStoredValue] = useState<T>(readValue);

  const setValue = (value: T) => {
    try {
      setStoredValue(value);
      window.localStorage.setItem(key, JSON.stringify(value));
    } catch (error) {
      console.warn(error);
    }
  };

  return [storedValue, setValue];
}

// --- 하위 컴포넌트 (Components) ---
const TaskForm = ({ onAddTask }: { onAddTask: (text: string) => void }) => {
  const [text, setText] = useState('');
  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (text.trim()) {
      onAddTask(text.trim());
      setText('');
    }
  };
  return (
    <form className="task-form" onSubmit={handleSubmit}>
      <input
        type="text"
        placeholder="Add a new task..."
        value={text}
        onChange={(e) => setText(e.target.value)}
        autoFocus
      />
      <button type="submit">Add</button>
    </form>
  );
};

const TaskItem = ({ task, onToggleTask, onDeleteTask }: { 
  task: Task; 
  onToggleTask: (id: string) => void; 
  onDeleteTask: (id: string) => void; 
}) => (
  <li className={`task-item ${task.completed ? 'completed' : ''}`}>
    <input
      type="checkbox"
      checked={task.completed}
      onChange={() => onToggleTask(task.id)}
    />
    <span className="task-text">{task.text}</span>
    <button className="delete-btn" onClick={() => onDeleteTask(task.id)}>
      Delete
    </button>
  </li>
);

// --- 메인 앱 (Main App) ---
function App() {
  const [tasks, setTasks] = useLocalStorage<Task[]>('todo-tasks', []);
  const [filter, setFilter] = useState<FilterType>('all');

  const addTask = (text: string) => {
    const newTask: Task = {
      id: Date.now().toString(),
      text,
      completed: false,
      createdAt: Date.now(),
    };
    setTasks([...tasks, newTask]);
  };

  const toggleTask = (id: string) => {
    setTasks(tasks.map(t => t.id === id ? { ...t, completed: !t.completed } : t));
  };

  const deleteTask = (id: string) => {
    setTasks(tasks.filter(t => t.id !== id));
  };

  const filteredTasks = useMemo(() => {
    if (filter === 'active') return tasks.filter(t => !t.completed);
    if (filter === 'completed') return tasks.filter(t => t.completed);
    return tasks;
  }, [tasks, filter]);

  return (
    <div className="app-container">
      <header>
        <h1>My Tasks</h1>
      </header>
      
      <main>
        <TaskForm onAddTask={addTask} />
        
        <div className="filters">
          {(['all', 'active', 'completed'] as FilterType[]).map(f => (
            <button 
              key={f}
              className={filter === f ? 'active' : ''} 
              onClick={() => setFilter(f)}
            >
              {f.charAt(0).toUpperCase() + f.slice(1)}
            </button>
          ))}
        </div>

        <ul className="task-list">
          {filteredTasks.length === 0 ? (
            <p className="no-tasks">No tasks found.</p>
          ) : (
            filteredTasks.map(task => (
              <TaskItem 
                key={task.id} 
                task={task} 
                onToggleTask={toggleTask} 
                onDeleteTask={deleteTask} 
              />
            ))
          )}
        </ul>
      </main>

      <footer>
        <p>{tasks.filter(t => !t.completed).length} items left</p>
      </footer>
    </div>
  );
}

export default App;
