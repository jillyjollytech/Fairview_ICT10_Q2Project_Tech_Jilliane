from pyscript import document, display

def check_candidate_status(e):
    club_members = (
        'Ayano Aishi', 
        'Amai Odayaka', 
        'Shoku Tsuburaya',
        'Kenko Sukoyaka', 
        'Seiyo Akanishi', 
        'Ajia Ashitomi',
        'Saki Miyu', 
        'Akifumi Anno', 
        'Banri Masayuki',
        'Chikao Tsurumak', 
        'TJ Sales', 
        'Aika Iseri',
        'Jilliane Tech'
    )

    first_name = document.getElementById("fname").value.strip()
    last_name = document.getElementById("lname").value.strip()
    candidate_name = f"{first_name} {last_name}"

    is_member = candidate_name.lower() in [name.lower() for name in club_members]

    messages = {
        True: f"Congratulations, {candidate_name}! You are part of the RC club!",
        False: f"Sorry, {candidate_name}. Your name is not on the list."
    }

    document.getElementById("div2").innerHTML = ""
    display(messages[is_member], target="div2")
