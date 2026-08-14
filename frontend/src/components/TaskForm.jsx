import {useEffect,useState} from "react";

export default function TaskForm({columns,task,onSave,onClose}) {
    const [title,setTitle]=useState(task?.title||"");
    const [description,setDescription]=useState(task?.description||"");
    const [priority,setPriority]=useState(task?.priority||"Medium");
    const [column,setColumn]=useState(task?.column||columns[0]?.id||"");

    useEffect(()=>{
        setTitle(task?.title||"");
        setDescription(task?.description||"");
        setPriority(task?.priority||"Medium");
        setColumn(task?.column||columns[0]?.id||"");
    },[task,columns]);

    function submit(e){
        e.preventDefault();
        if(!title.trim()) return;
        onSave({title:title.trim(),description,priority,column:Number(column)});
    }

    return <div className="modal"><form className="form" onSubmit={submit}>
        <div className="form-head"><h2>{task?"Edit task":"New task"}</h2><button type="button" onClick={onClose}>×</button></div>
        <label>Title<input value={title} onChange={e=>setTitle(e.target.value)} placeholder="Task title" autoFocus /></label>
        <label>Description<textarea value={description} onChange={e=>setDescription(e.target.value)} placeholder="Optional description" rows="4"/></label>
        <div className="form-row">
            <label>Priority<select value={priority} onChange={e=>setPriority(e.target.value)}><option>Low</option><option>Medium</option><option>High</option></select></label>
            <label>Column<select value={column} onChange={e=>setColumn(e.target.value)}>{columns.map(c=><option key={c.id} value={c.id}>{c.name}</option>)}</select></label>
        </div>
        {!title.trim() && <small className="form-error">Title is required.</small>}
        <div className="form-actions"><button type="button" onClick={onClose}>Cancel</button><button className="primary" type="submit">{task?"Save changes":"Create task"}</button></div>
    </form></div>;
}
