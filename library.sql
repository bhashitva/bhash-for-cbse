CREATE TABLE Book (
  id INTEGER PRIMARY KEY,
  subject VARCHAR(30) NOT NULL,
  copies INTEGER NOT NULL CHECK (copies >= 0)
);
INSERT INTO Book VALUES
  (1, 'गणित', 2), (2, 'विज्ञान', 0), (3, 'गणित', 1);

SELECT id, copies FROM Book
WHERE copies > 0 ORDER BY id;

SELECT subject, SUM(copies) AS total
FROM Book GROUP BY subject ORDER BY subject;

CREATE TABLE Loan (
  loan_id INTEGER PRIMARY KEY,
  book_id INTEGER NOT NULL REFERENCES Book(id)
);
INSERT INTO Loan VALUES (101, 1), (102, 3);
SELECT Loan.loan_id, Book.subject
FROM Loan JOIN Book ON Loan.book_id = Book.id
ORDER BY Loan.loan_id;
