# Daten in Tabellen aufteilen
tables = [
    "1,53,47\n2,17,50\n3,58,72\n4,85,57\n5,57,1",
    "1,58,50\n2,96,99\n3,30,32\n4,34,36\n5,81,51\n6,53,82\n7,68,9\n8,73,2\n9,19,41\n10,46,34",
    "1,70,15\n2,10,49\n3,100,78\n4,24,15\n5,36,14\n6,52,78\n7,30,19\n8,68,42\n9,3,42\n10,10,73\n11,61,26\n12,98,1\n13,51,36\n14,90,98\n15,57,80\n16,13,67\n17,62,22\n18,42,44\n19,87,34\n20,89,92\n21,61,73\n22,16,62\n23,5,40\n24,70,46\n25,95,29\n26,47,50\n27,50,67\n28,94,71\n29,29,94\n30,32,39\n31,26,56\n32,47,19\n33,93,35\n34,66,1\n35,78,75\n36,58,65\n37,52,42\n38,98,97\n39,42,1\n40,52,74\n41,44,8\n42,61,92\n43,85,32\n44,24,53\n45,8,99\n46,7,20\n47,78,95\n48,58,48\n49,99,89\n50,40,62",
    "1,55,50\n2,81,90\n3,93,81\n4,36,98\n5,38,44\n6,79,80\n7,68,15\n8,67,39\n9,58,81\n10,29,17\n11,13,49\n12,5,20\n13,30,39\n14,23,34\n15,96,38\n16,53,5\n17,41,96\n18,44,54\n19,26,1\n20,97,69\n21,29,80\n22,10,91\n23,64,88\n24,57,98\n25,35,14\n26,50,20\n27,10,11\n28,27,77\n29,2,73\n30,35,42\n31,74,39\n32,58,83\n33,16,17\n34,8,22\n35,63,79\n36,67,75\n37,86,26\n38,74,86\n39,33,29\n40,31,53\n41,24,43\n42,81,56\n43,47,26\n44,81,26\n45,26,80\n46,61,30\n47,63,87\n48,41,83\n49,1,75\n50,40,36\n51,63,20\n52,73,3\n53,75,93\n54,87,55\n55,21,59\n56,32,45\n57,23,15\n58,9,79\n59,83,78\n60,90,13\n61,96,56\n62,36,26\n63,90,61\n64,86,49\n65,5,88\n66,25,33\n67,32,38\n68,29,64\n69,53,87\n70,79,26\n71,59,31\n72,14,73\n73,49,67\n74,16,10\n75,85,28\n76,58,81\n77,60,27\n78,69,23\n79,96,34\n80,95,38\n81,69,28\n82,70,86\n83,80,92\n84,56,34\n85,71,46\n86,31,8\n87,89,21\n88,52,10\n89,84,53\n90,35,67\n91,82,2\n92,24,17\n93,30,49\n94,55,44\n95,77,40\n96,75,40\n97,89,18\n98,9,53\n99,38,45\n100,20,25"
]

results = []
for i, table in enumerate(tables, 1):
    rows = table.split('\n')
    total_amount = 0
    total_revenue = 0
    filtered_revenue = 0

    for row in rows:
        if not row.strip():
            continue
        parts = row.split(',')
        price = float(parts[1])
        amount = int(parts[2])

        total_amount += amount
        total_revenue += price * amount
        if amount > 10:
            filtered_revenue += price * amount

    results.append({
        'table': i,
        'sum_amount': total_amount,
        'total_revenue': total_revenue,
        'filtered_revenue': filtered_revenue
    })

# Ergebnisse ausgeben
for result in results:
    print(f"Tabelle {result['table']}:")
    print(f"  Summe der Spalte 'amount': {result['sum_amount']}")
    print(f"  Gesamtumsatz: {result['total_revenue']}")
    print(f"  Gesamtumsatz (amount > 10): {result['filtered_revenue']}")
    print()