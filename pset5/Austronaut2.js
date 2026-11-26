const maxLifeSpan = 1000;
let hoursUsed = Number(prompt("How many hours have you worked?"));
let remainder = maxLifeSpan - hoursUsed;

function checkLifeSpan(){
    if (isNaN(hoursUsed)){
        print("Please enter valid number.");
        return;
    }

    if(hoursUsed < 800){
        print("Suit in working condition");
        print("You have " + remainder + " hours left of use.");
    }
    else if(hoursUsed >= 800 && hoursUsed < maxLifeSpan){
        print("Suit needs replacement soon!");
        print("You have " + remainder + " hours left of use.");
    }
    else if(hoursUsed >= 1000){
        print("Aw hell nah that boy dead as hell.");
    }
}

checkLifeSpan();