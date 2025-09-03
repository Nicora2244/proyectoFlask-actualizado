// ~/frontend/web/static/scriptProducts.js
const API_PRODUCTS = "http://192.168.80.3:5003"; // desde el navegador al microservicio en la VM

async function getProducts() {
  try {
    const resp = await fetch(`${API_PRODUCTS}/productos`);
    const data = await resp.json();
    const tbody = document.querySelector("#product-list tbody");
    if (!tbody) return;
    tbody.innerHTML = "";
    data.forEach(p => {
      const tr = document.createElement("tr");
      tr.innerHTML = `
        <td>${p.id}</td>
        <td>${p.nombre}</td>
        <td>${p.descripcion ?? ""}</td>
        <td>${p.precio}</td>
        <td>${p.stock}</td>
        <td>
          <a href="/products/edit?id=${p.id}" class="btn btn-sm btn-secondary">Edit</a>
          <button class="btn btn-sm btn-danger" onclick="deleteProduct(${p.id})">Delete</button>
        </td>`;
      tbody.appendChild(tr);
    });
  } catch (e) {
    console.error("Error getProducts:", e);
  }
}

async function createProduct() {
  const nombre = document.getElementById("nombre").value;
  const descripcion = document.getElementById("descripcion").value;
  const precio = parseFloat(document.getElementById("precio").value);
  const stock = parseInt(document.getElementById("stock").value, 10);

  try {
    const resp = await fetch(`${API_PRODUCTS}/productos`, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ nombre, descripcion, precio, stock })
    });
    if (!resp.ok) throw new Error(await resp.text());
    window.location.href = "/products";
  } catch (e) {
    console.error("Error createProduct:", e);
  }
}

function goToEditProduct(id) {
  window.location.href = `/products/edit?id=${id}`;
}

async function loadProductIntoForm(id) {
  try {
    const resp = await fetch(`${API_PRODUCTS}/productos/${id}`);
    if (resp.status === 404) {
      alert("Producto no encontrado");
      return;
    }
    const p = await resp.json();
    document.getElementById("producto-id").value = p.id;
    document.getElementById("nombre").value = p.nombre;
    document.getElementById("descripcion").value = p.descripcion ?? "";
    document.getElementById("precio").value = p.precio;
    document.getElementById("stock").value = p.stock;
  } catch (e) {
    console.error("Error loadProductIntoForm:", e);
  }
}

async function updateProduct() {
  const id = document.getElementById("producto-id").value;
  const nombre = document.getElementById("nombre").value;
  const descripcion = document.getElementById("descripcion").value;
  const precio = parseFloat(document.getElementById("precio").value);
  const stock = parseInt(document.getElementById("stock").value, 10);

  try {
    const resp = await fetch(`${API_PRODUCTS}/productos/${id}`, {
      method: "PUT",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ nombre, descripcion, precio, stock })
    });
    if (!resp.ok) throw new Error(await resp.text());
    window.location.href = "/products";
  } catch (e) {
    console.error("Error updateProduct:", e);
  }
}

async function deleteProduct(id) {
  if (!confirm("¿Eliminar producto?")) return;
  try {
    const resp = await fetch(`${API_PRODUCTS}/productos/${id}`, { method: "DELETE" });
    if (!resp.ok) throw new Error(await resp.text());
    getProducts();
  } catch (e) {
    console.error("Error deleteProduct:", e);
  }
}

