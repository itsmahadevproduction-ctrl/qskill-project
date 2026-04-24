const express = require('express');
const app = express();

app.use(express.json()); // JSON data samajhne ke liye

// Fake Database (Abhi ke liye list mein data rakhenge)
let todos = [
    { id: 1, task: "Node.js seekhna", status: "pending" },
    { id: 2, task: "Internship project poora karna", status: "pending" }
];

// 1. Saare Todos dekhne ke liye (GET request)
app.get('/todos', (req, res) => {
    res.json(todos);
});

// 2. Naya Todo add karne ke liye (POST request)
app.post('/add', (req, res) => {
    const newTodo = {
        id: todos.length + 1,
        task: req.body.task,
        status: "pending"
    };
    todos.push(newTodo);
    res.send("Todo add ho gaya!");
});

app.listen(3000, () => {
    console.log("Server updated! Chal raha hai port 3000 par");
});

// 3. UPDATE: Todo ko "done" mark karne ke liye
app.put('/update/:id', (req, res) => {
    const id = parseInt(req.params.id);
    const todo = todos.find(t => t.id === id);
    if (todo) {
        todo.status = "done";
        res.send(`Task ${id} update ho gaya!`);
    } else {
        res.status(404).send("Task nahi mila");
    }
});

// 4. DELETE: Todo ko hatane ke liye
app.delete('/delete/:id', (req, res) => {
    const id = parseInt(req.params.id);
    todos = todos.filter(t => t.id !== id);
    res.send(`Task ${id} delete ho gaya!`);
});