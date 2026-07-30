const movies = [

"Avatar",

"Titanic",

"Inception",

"Interstellar",

"Iron Man",

"Batman Begins",

"The Dark Knight",

"Avengers",

"Doctor Strange",

"Spider-Man"

];

// Auto Focus
window.onload = function(){

document.querySelector("input").focus();

loadHistory();
  loadFavorites();

}

// Popular Movies
function fillMovie(name){

document.querySelector("input").value=name;

}

// Surprise Movie
function randomMovie(){

let movie=movies[Math.floor(Math.random()*movies.length)];

document.querySelector("input").value=movie;

}

// Save History
document.querySelector("form").addEventListener("submit",function(){

let movie=document.querySelector("input").value;

let history=JSON.parse(localStorage.getItem("history"))||[];

history.unshift(movie);

history=history.slice(0,5);

localStorage.setItem("history",JSON.stringify(history));

});

// Load History
function loadHistory(){

let history=JSON.parse(localStorage.getItem("history"))||[];

let list=document.getElementById("historyList");

list.innerHTML="";

history.forEach(function(movie){

let li=document.createElement("li");

li.innerHTML=movie;

list.appendChild(li);

});

}

// Loader
document.querySelector("form").addEventListener("submit",function(){

document.getElementById("loader").style.display="block";

});
// Save Favorite Movie

function saveFavorite(movie){

    let favorites =
    JSON.parse(localStorage.getItem("favorites")) || [];

    if(!favorites.includes(movie)){

        favorites.push(movie);

        localStorage.setItem(
            "favorites",
            JSON.stringify(favorites)
        );

        alert(movie + " added to Favorites ❤️");

    }

    else{

        alert(movie + " is already in Favorites.");

    }

}
function loadFavorites(){

    let favorites =
    JSON.parse(localStorage.getItem("favorites")) || [];

    let list =
    document.getElementById("favoriteList");

    if(!list) return;

    list.innerHTML="";

    favorites.forEach(function(movie){

        let li=document.createElement("li");

        li.innerHTML=movie;

        list.appendChild(li);

    });

}
let input = document.getElementById("movieInput");

let suggestionBox = document.getElementById("suggestions");


input.addEventListener("keyup", function(){

    let value = input.value;


    if(value.length == 0){

        suggestionBox.innerHTML="";
        return;

    }


    fetch("/suggest?q=" + value)

    .then(response => response.json())

    .then(data => {


        suggestionBox.innerHTML="";


        data.suggestions.forEach(movie => {


            let li = document.createElement("li");


            li.innerHTML = movie;


            li.onclick=function(){

                input.value = movie;

                suggestionBox.innerHTML="";

            };


            suggestionBox.appendChild(li);


        });


    });


});