from pyscript import document, display

# Members are grouped by grade level
G7 = {'Ayano Aishi', 'Amai Odayaka', 'Shoku Tsuburaya'}
G8 = {'Kenko Sukoyaka', 'Seiyo Akanishi', 'Ajia Ashitomi'}
G9 = {'Saki Miyu', 'Akifumi Anno', 'Banri Masayuki'}
G10 = {'Jilliane Tech', 'Chikao Tsurumak', 'TJ Sales', 'Aika Iseri'}

allgrades = G7 | G8 | G9 | G10

def addmember(e):
    first_name = document.getElementById("fname").value.strip()
    last_name = document.getElementById("lname").value.strip()

    if first_name == "" or last_name == "":
        document.getElementById("output").innerHTML = "Please enter both names."
        return

    addedmember = (first_name + " " + last_name).title()
    allgrades.add(addedmember)

    members = "<br>".join(sorted(allgrades))
    numberofmembers = len(allgrades)

    result = f"ALL MEMBERS:<br><br>{members}<br><br>TOTAL NUMBER OF MEMBERS: {numberofmembers}"
    document.getElementById("output").innerHTML = result
