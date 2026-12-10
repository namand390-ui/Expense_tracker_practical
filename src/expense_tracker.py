def analyze_expenses(expenses):

    if len(expenses) == 0:
        print('[REJECTED] No expenses entered')
        return None

    for amount in expenses:
        if not isinstance(amount, (int, float)):
            print(f'[REJECTED] Invalid input (not a number): {amount}')
            return None
        
        if amount < 0:
            print(f'[REJECTED] Invalid negative expense: {amount}') 
            return None 
             
    total = sum(expenses) 
    if total < 2000.0: 
        category = 'Low Spending (High Savings)' 
    elif total <= 5000.0: 
        category = 'Moderate Spending (Balanced)' 
    else: 
        category = 'High Spending (Review Budget)' 
         
    print(f'Total Expense: Rs. {total:.2f} | Category: {category}') 
    return total, category 
    
 
if __name__ == '__main__': 
    analyze_expenses([-150.0]) 