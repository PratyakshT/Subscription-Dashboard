document.addEventListener('DOMContentLoaded', () => {
    fetchDashboardData();

    const form = document.getElementById('subscription-form');
    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        const serviceName = document.getElementById('service-name').value;
        const cost = parseFloat(document.getElementById('cost').value);
        const billingCycle = document.getElementById('billing-cycle').value;
        const renewalDate = document.getElementById('renewal-date').value;

        const payload = {
            service_name: serviceName,
            cost: cost,
            billing_cycle: billingCycle,
            next_renewal_date: renewalDate
        };

        try {
            const response = await fetch('/api/subscriptions', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(payload)
            });

            if (response.ok) {
                form.reset();
                fetchDashboardData();
            }
        } catch (error) {
            console.error("Error adding subscription:", error);
        }
    });
});

async function fetchDashboardData() {
    try {
        const response = await fetch('/api/dashboard');
        const data = await response.json();

        updateMetrics(data.metrics);
        renderTable(data.subscriptions);
    } catch (error) {
        console.error("Error fetching dashboard data:", error);
    }
}

function updateMetrics(metrics) {
    document.getElementById('monthly-burn').textContent = `$${metrics.total_monthly_burn.toFixed(2)}`;
    document.getElementById('upcoming-renewals').textContent = metrics.upcoming_renewals_count;
}

function renderTable(subscriptions) {
    const tbody = document.getElementById('subscriptions-body');
    tbody.innerHTML = '';

    if (subscriptions.length === 0) {
        tbody.innerHTML = '<tr><td colspan="6" class="empty-state">No subscriptions added yet.</td></tr>';
        return;
    }

    subscriptions.forEach(sub => {
        const tr = document.createElement('tr');
        if (sub.is_paused) {
            tr.classList.add('is-paused');
        }

        // Status Badge
        let statusHtml = '';
        if (sub.is_urgent) {
            statusHtml = '<span class="badge-warning">Renewing Soon</span>';
        }

        // Toggle Switch
        const checkedStr = sub.is_paused ? '' : 'checked';

        tr.innerHTML = `
            <td><strong>${sub.service_name}</strong></td>
            <td>${sub.billing_cycle}</td>
            <td>$${sub.monthly_cost.toFixed(2)} / mo</td>
            <td>${sub.next_renewal_date}</td>
            <td>${statusHtml}</td>
            <td>
                <label class="switch">
                    <input type="checkbox" onchange="toggleSubscription('${sub.id}')" ${checkedStr}>
                    <span class="slider"></span>
                </label>
            </td>
        `;
        tbody.appendChild(tr);
    });
}

async function toggleSubscription(id) {
    try {
        await fetch(`/api/subscriptions/${id}/toggle`, {
            method: 'PATCH'
        });
        // Refresh data to update metrics and visual state based on backend response
        fetchDashboardData();
    } catch (error) {
        console.error("Error toggling subscription:", error);
    }
}