edge(a,b). edge(a,c). edge(b,d). edge(c,e). edge(d,f). edge(e,f).
neighbors(X,Ns) :- findall(Y,edge(X,Y),Ns).
bfs(Goal,[[Goal|Path]|_],Result) :- reverse([Goal|Path],Result), !.
bfs(Goal,[Path|Rest],Result) :-
    Path=[Node|_],
    findall([Next|Path],(edge(Node,Next),\+ member(Next,Path)),NewPaths),
    append(Rest,NewPaths,Queue),
    bfs(Goal,Queue,Result).
shortest_path(Start,Goal,Path) :- bfs(Goal,[[Start]],Path).
% Query: shortest_path(a,f,P).
