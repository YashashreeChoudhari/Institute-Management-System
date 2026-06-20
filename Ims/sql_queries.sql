use ims;
Create table students(
        student_id int primary key auto_increment,
        student_name varchar(100) not null,
        mobile varchar(15) unique not null,
        email varchar(100) unique ,
        address text,
        admission_date date);
        
create table cources(
	cource_id int primary key auto_increment,
    cource_name varchar(100) unique not null,
    duration varchar(50),
    fees decimal(10,2)
    );

create table batches(
	batch_id int primary key auto_increment,
    batch_name varchar(100) unique not null,
    timing varchar(50),
    start_date date,
    cource_id int,
    foreign key(cource_id)
    references cources(cource_id)
    );

create table faculty(
	faculty_id int primary key auto_increment,
    faculty_name varchar(50) not null,
    mobile varchar(10) not null,
    email varchar(30) not null,
    skill varchar(20),
    joining_date date
);

alter table batches
add faculty_id int;

alter table batches
add constraint fk_batch_faculty
foreign key (faculty_id)
references faculty(faculty_id);

CREATE TABLE students(
    student_id INT PRIMARY KEY AUTO_INCREMENT,
    student_name VARCHAR(100) NOT NULL,
    mobile VARCHAR(15) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE,
    address TEXT,
    admission_date DATE NOT NULL,
    
    cource_id INT NOT NULL,
    batch_id INT NOT NULL,

    CONSTRAINT fk_student_cource
    FOREIGN KEY (cource_id)
    REFERENCES cources(cource_id),

    CONSTRAINT fk_student_batch
    FOREIGN KEY (batch_id)
    REFERENCES batches(batch_id)
);

CREATE TABLE attendance(
    attendance_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    batch_id INT NOT NULL,
    attendance_date DATE NOT NULL,
    status ENUM('Present','Absent') NOT NULL,

    CONSTRAINT fk_attendance_student
    FOREIGN KEY(student_id)
    REFERENCES students(student_id),

    CONSTRAINT fk_attendance_batch
    FOREIGN KEY(batch_id)
    REFERENCES batches(batch_id)
);

/*followups*/
CREATE TABLE followups(
    followup_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    followup_date DATE NOT NULL,
    reason TEXT NOT NULL,
    next_followup DATE,
    remarks TEXT,

    FOREIGN KEY(student_id)
    REFERENCES students(student_id)
);

#fees
create table fees(
	fee_id int primary key auto_increment,
	student_id int not null,
	total_fee decimal(10,2) not null,
    paid_amount decimal(10,2),
	pending_amount decimal(10,2),
    
    constraint fk_fees_student
    foreign key (student_id)
    references students(student_id)
    );


#fee_transactions
CREATE TABLE fees_transactions(
    transaction_id INT PRIMARY KEY AUTO_INCREMENT,
    fee_id INT NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    payment_date DATE NOT NULL,
    mode ENUM(
        'Cash',
        'UPI',
        'Card',
        'Bank Transfer'
    ) NOT NULL,
    FOREIGN KEY(fee_id)
    REFERENCES fees(fee_id)
);

#certificates
create table certificates(
	certificate_id int primary key auto_increment,
	student_id int not null,
	issue_date date not null,
	certificate_no varchar(10) not null,
    
    constraint fk_certificate_student
    foreign key (student_id)
    references students(student_id)
    );

CREATE TABLE users(
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(100) NOT NULL,
    role ENUM(
        'Admin',
        'Faculty',
        'Receptionist'
    ) NOT NULL
);


