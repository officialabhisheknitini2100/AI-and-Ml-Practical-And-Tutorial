faculty(amit).
faculty(neha).
subject(artificial_intelligence).
subject(mathematics).
classroom(room101).
classroom(room202).
scheduled(monday,9,artificial_intelligence,amit,room101).
scheduled(monday,10,mathematics,neha,room202).
scheduled(tuesday,11,artificial_intelligence,neha,room202).
teaches(F,S) :- scheduled(_,_,S,F,_).
room_for(D,T,R) :- scheduled(D,T,_,_,R).
faculty_at(D,T,F) :- scheduled(D,T,_,F,_).
% Queries: teaches(amit,S). room_for(monday,9,R).
