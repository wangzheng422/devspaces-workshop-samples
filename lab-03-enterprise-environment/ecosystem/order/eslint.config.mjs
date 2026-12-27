export default [{
  files: ["**/*.js"],
  rules: {
    "no-restricted-properties": ["error", {
      object: "order", property: "amunt", message: "Read order.amount for DS-07"
    }]
  }
}];
