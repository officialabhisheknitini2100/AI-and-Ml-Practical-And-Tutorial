append_custom([],L,L).
append_custom([H|T],L,[H|R]) :- append_custom(T,L,R).
reverse_custom([],[]).
reverse_custom([H|T],R) :- reverse_custom(T,RT), append_custom(RT,[H],R).
member_custom(X,[X|_]).
member_custom(X,[_|T]) :- member_custom(X,T).
length_custom([],0).
length_custom([_|T],N) :- length_custom(T,M), N is M+1.
% Queries: append_custom([1,2],[3,4],R). reverse_custom([a,b,c],R).
