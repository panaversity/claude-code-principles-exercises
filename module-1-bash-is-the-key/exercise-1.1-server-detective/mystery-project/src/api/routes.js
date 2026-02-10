const express = require("express");
const router = express.Router();
const { validateProduct } = require("../utils/validators");
const { getDB } = require("../utils/database");

router.get("/products", async (req, res) => {
  try {
    const db = getDB();
    const products = await db.collection("products").find({}).toArray();
    res.json(products);
  } catch (err) {
    res.status(500).json({ error: "Failed to fetch products" });
  }
});

router.post("/products", async (req, res) => {
  const { error } = validateProduct(req.body);
  if (error) return res.status(400).json({ error: error.details[0].message });

  try {
    const db = getDB();
    const result = await db.collection("products").insertOne(req.body);
    res.status(201).json({ id: result.insertedId });
  } catch (err) {
    res.status(500).json({ error: "Failed to create product" });
  }
});

router.get("/inventory/:sku", async (req, res) => {
  try {
    const db = getDB();
    const item = await db
      .collection("inventory")
      .findOne({ sku: req.params.sku });
    if (!item) return res.status(404).json({ error: "SKU not found" });
    res.json(item);
  } catch (err) {
    res.status(500).json({ error: "Failed to fetch inventory" });
  }
});

module.exports = router;
