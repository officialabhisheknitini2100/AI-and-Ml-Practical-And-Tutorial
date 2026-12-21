marks(abhishek,92).
marks(riya,68).
marks(rahul,31).
marks(aman,45).
topper(S) :- marks(S,M), M>=80.
average(S) :- marks(S,M), M>=40, M<80.
fail(S) :- marks(S,M), M<40.
% Queries: topper(X). average(X). fail(X).
