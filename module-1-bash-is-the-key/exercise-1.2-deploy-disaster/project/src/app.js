const express = require("express");
const { validateTask } = require("./task-validator");

const app = express();
const PORT = process.env.PORT || 3000;

app.use(express.json());

app.post("/api/tasks", (req, res) => {
  const errors = validateTask(req.body);
  if (errors.length > 0) {
    return res.status(400).json({ errors });
  }
  res.status(201).json({ message: "Task created", task: req.body });
});

app.get("/api/health", (req, res) => {
  res.json({ status: "ok" });
});

app.listen(PORT, () => {
  console.log(`Task Manager API running on port ${PORT}`);
});
