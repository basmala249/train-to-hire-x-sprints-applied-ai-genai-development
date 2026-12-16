## Explaining How Function Imporves the code

* First, Enhances readability as logic is seperated into function outside loop, so when anyone sees code, he can understand function first and what it does, then go to loop, to understand its behviour, like we divide problem into subproblem , so that its become so easy to understand.

* second what happen if we used this check again in code, we will repeat it again, again as much we need it, so we break DRY principle, not only that if we need to change part of it, we will got to each place the code is repeated and update it which time costs, keeping it into sperate function, makes updates done in one place, and can be callen many times.

* also simpilicty, as code is now short than before, as when code is seperated into small blocks, anyone reads code takes one block at a time to undertsand, not whole code, also function has express meaning, so if we decide to move function to another place, it is easy to understand what it does without seeing its implemenetation from its naming.