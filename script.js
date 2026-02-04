const form = document.getElementById('transaction-form');
const transactionTableBody = document.querySelector('#transaction-table tbody');

// Add new transaction
form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const data = {
        type: document.getElementById('type').value,
        amount: parseFloat(document.getElementById('amount').value),
        category: document.getElementById('category').value,
        description: document.getElementById('description').value,
        person: document.getElementById('person').value  // New field for person
    };

    const res = await fetch('/add', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
    });

    if (res.ok) {
        loadTransactions(); // Reload the transactions after adding
    } else {
        alert("Error adding transaction!");
    }
});

// Load transactions
async function loadTransactions(person = '') {
    const res = await fetch('/transactions?person=' + person);  // Pass person as query parameter
    const transactions = await res.json();
    transactionTableBody.innerHTML = '';  // Clear the table first
    transactions.forEach(transaction => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${transaction[1]}</td>
            <td>${transaction[2]}</td>
            <td>${transaction[3]}</td>
            <td>${transaction[4]}</td>
            <td>${transaction[5]}</td>
            <td>${transaction[6]}</td>  <!-- Show the person column -->
            <td><button class="delete" onclick="deleteTransaction(${transaction[0]})">Delete</button></td>
        `;
        transactionTableBody.appendChild(row);
    });
}

// Delete transaction
async function deleteTransaction(id) {
    const res = await fetch(`/delete/${id}`, { method: 'DELETE' });
    if (res.ok) {
        loadTransactions();  // Reload the transactions after deleting
    }
}

// Filter transactions by person
function filterByPerson() {
    const person = document.getElementById('person-filter').value;
    loadTransactions(person);
}

// Load transactions on page load
loadTransactions();
