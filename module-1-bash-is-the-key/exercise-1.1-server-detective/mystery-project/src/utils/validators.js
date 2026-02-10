const Joi = require("joi");

const productSchema = Joi.object({
  name: Joi.string().required().min(1).max(200),
  sku: Joi.string()
    .required()
    .pattern(/^[A-Z]{2,4}-\d{4,8}$/),
  price: Joi.number().required().min(0),
  quantity: Joi.number().integer().min(0).default(0),
  category: Joi.string().required(),
  supplier: Joi.string().optional(),
});

function validateProduct(data) {
  return productSchema.validate(data);
}

module.exports = { validateProduct };
