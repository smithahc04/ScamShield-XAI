// Typing Animation

const textArray = [
    "Detecting Phishing Emails...",
    "Analyzing Malicious URLs...",
    "Finding Social Engineering Attacks...",
    "Protecting Users with Explainable AI..."
];

let textIndex = 0;
let charIndex = 0;

const typingElement = document.getElementById("typing-text");

function typeEffect() {

    if (!typingElement) return;

    if (charIndex < textArray[textIndex].length) {

        typingElement.innerHTML += textArray[textIndex].charAt(charIndex);

        charIndex++;

        setTimeout(typeEffect, 70);

    }

    else{

        setTimeout(eraseEffect,1500);

    }

}

function eraseEffect(){

    if(charIndex>0){

        typingElement.innerHTML=textArray[textIndex].substring(0,charIndex-1);

        charIndex--;

        setTimeout(eraseEffect,40);

    }

    else{

        textIndex++;

        if(textIndex>=textArray.length){

            textIndex=0;

        }

        setTimeout(typeEffect,300);

    }

}

typeEffect();


// Animated Counter

const counters=document.querySelectorAll(".counter");

counters.forEach(counter=>{

const updateCounter=()=>{

const target=+counter.getAttribute("data-target");

const count=+counter.innerText;

const increment=target/120;

if(count<target){

counter.innerText=Math.ceil(count+increment);

setTimeout(updateCounter,20);

}

else{

counter.innerText=target;

}

}

updateCounter();

});