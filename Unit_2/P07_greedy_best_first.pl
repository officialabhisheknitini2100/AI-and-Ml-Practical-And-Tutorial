% Greedy Best-First Search: priority is heuristic h only.
edge(a,b). edge(a,c). edge(b,d). edge(b,e). edge(c,f). edge(e,g). edge(f,g).
h(a,7). h(b,6). h(c,3). h(d,5). h(e,2). h(f,1). h(g,0).
best_first(Goal,[[Goal|P]|_],Path) :- reverse([Goal|P],Path), !.
best_first(Goal,Paths,Path) :-
    findall(H-[N|P],(member([X|P],Paths),edge(X,N),\+member(N,[X|P]),h(N,H)),Pairs),
    keysort(Pairs,Sorted), pairs_values(Sorted,Expanded),
    select([X|_],Paths,Rest), % remove one expanded path
    append(Rest,Expanded,Next), best_first(Goal,Next,Path).
pairs_values([],[]).
pairs_values([_-V|T],[V|R]) :- pairs_values(T,R).
% Query: best_first(g,[[a]],P). (For classroom demonstration.)
