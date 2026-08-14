import {useEffect,useState} from "react";
import Board from "./components/Board";
import TaskForm from "./components/TaskForm";
import {getBoard,createTask,updateTask,deleteTask,moveTask} from "./services/api";

export default function App(){
    const [board,setBoard]=useState(null),[filter,setFilter]=useState("All"),[editing,setEditing]=useState(null),[formOpen,setFormOpen]=useState(false),[error,setError]=useState("");

    async function load(){try{setError("");setBoard(await getBoard());}catch(e){setError(e.message);}}
    useEffect(()=>{load();},[]);

    async function save(data){try{setError("");if(editing)await updateTask(editing.id,data);else await createTask(data);setFormOpen(false);setEditing(null);await load();}catch(e){setError(e.message);}}
    async function remove(id){if(!window.confirm("Delete this task?"))return;try{await deleteTask(id);await load();}catch(e){setError(e.message);}}
    async function move(id,column){try{await moveTask(id,column);await load();}catch(e){setError(e.message);}}

    return <div className="app">
        <header><div><h1>TaskFlow</h1><p>Simple team task board</p></div><button className="primary" onClick={()=>{setEditing(null);setFormOpen(true);}}>+ New task</button></header>
        <main>
            <div className="toolbar"><label>Priority:<select value={filter} onChange={e=>setFilter(e.target.value)}><option>All</option><option>Low</option><option>Medium</option><option>High</option></select></label></div>
            {error&&<div className="error">{error}<button onClick={()=>setError("")}>Dismiss</button></div>}
            {board?<Board board={board} filter={filter} onEdit={t=>{setEditing(t);setFormOpen(true);}} onDelete={remove} onMove={move}/>:!error&&<p>Loading board...</p>}
        </main>
        {formOpen&&board&&<TaskForm columns={board.columns} task={editing} onSave={save} onClose={()=>{setFormOpen(false);setEditing(null);}}/>}
    </div>;
}
