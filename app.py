from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

pending_expenses = []
approved_expenses = []
expense_id_counter = 1

@app.route('/')
def dashboard():
    return render_template('dashboard.html')

@app.route('/submit', methods=['POST'])
def submit_expense():
    global expense_id_counter
    
    amount = float(request.form.get('amount'))
    submitter = request.form.get('submitter')
    category = request.form.get('category')
    description = request.form.get('description')
    
    expense = {
        'id': expense_id_counter,
        'amount': amount,
        'submitter': submitter,
        'category': category,
        'description': description
    }
    expense_id_counter += 1
    
    if amount < 100:
        approved_expenses.append(expense)
        return jsonify({'status': 'approved', 'message': f'✅ Auto-approved! ${amount} approved.'})
    else:
        pending_expenses.append(expense)
        return jsonify({'status': 'pending', 'message': f'⏸️ ${amount} sent for manager review.'})

@app.route('/pending')
def get_pending():
    return jsonify(pending_expenses)

@app.route('/approve/<int:expense_id>', methods=['POST'])
def approve_expense(expense_id):
    global pending_expenses
    for exp in pending_expenses:
        if exp['id'] == expense_id:
            pending_expenses = [e for e in pending_expenses if e['id'] != expense_id]
            approved_expenses.append(exp)
            return jsonify({'status': 'approved', 'message': '✅ Expense approved!'})
    return jsonify({'error': 'Not found'}), 404

@app.route('/reject/<int:expense_id>', methods=['POST'])
def reject_expense(expense_id):
    global pending_expenses
    for exp in pending_expenses:
        if exp['id'] == expense_id:
            pending_expenses = [e for e in pending_expenses if e['id'] != expense_id]
            return jsonify({'status': 'rejected', 'message': '❌ Expense rejected!'})
    return jsonify({'error': 'Not found'}), 404

if __name__ == '__main__':
    app.run(debug=True, port=5001)