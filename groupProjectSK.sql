--TASK 1-1
CREATE OR REPLACE PROCEDURE Staff_hire_sp (
    p_first_name DH_STAFF.FNAME%TYPE,
    p_last_name DH_STAFF.LNAME%TYPE,
    p_position DH_STAFF.POSITION%TYPE,
    p_branchno DH_STAFF.BRANCHNO%TYPE,
    p_dob DH_STAFF.DOB%TYPE,
    p_salary DH_STAFF.SALARY%TYPE,
    p_telephone DH_STAFF.TELEPHONE%TYPE,
    p_mobile DH_STAFF.MOBILE%TYPE,
    p_email DH_STAFF.EMAIL%TYPE)
IS
    v_prefix VARCHAR2(2);
    v_max NUMBER;
    v_staffno DH_STAFF.STAFFNO%TYPE;
BEGIN
    if p_branchno = 'B002' OR p_branchno = 'B005'
        THEN v_prefix := 'SL';
    elsif p_branchno = 'B003'
        THEN v_prefix := 'SG';
    elsif p_branchno = 'B004'
        THEN v_prefix := 'SB';
    elsif p_branchno = 'B007'
        THEN v_prefix := 'SA';
    else
        RAISE_APPLICATION_ERROR(-20001, 'Invalid Branch Number');
    end if;
    
    SELECT MAX(TO_NUMBER(SUBSTR(STAFFNO, 3))) INTO v_max
    FROM DH_STAFF WHERE SUBSTR(STAFFNO, 1, 2) = v_prefix;
    
    --if no staff exists with prefix
    if v_max IS NULL
        THEN v_max := 0;
    end if;
    
    --create new staff number
    v_staffno := v_prefix || (v_max + 1);
    
    INSERT INTO DH_STAFF(STAFFNO, FNAME, LNAME, POSITION, SEX, DOB, SALARY, BRANCHNO, TELEPHONE, MOBILE, EMAIL)
    VALUES(v_staffno, p_first_name, p_last_name, p_position, NULL, p_dob, p_salary, p_branchno, p_telephone, p_mobile, p_email);
      
    COMMIT;
END Staff_hire_sp;
/


--TASK 1-2
CREATE OR REPLACE PROCEDURE Staff_update_sp (
    p_staffno DH_STAFF.STAFFNO%TYPE,
    p_salary DH_STAFF.SALARY%TYPE,
    p_telephone DH_STAFF.TELEPHONE%TYPE,
    p_mobile DH_STAFF.MOBILE%TYPE,
    p_email DH_STAFF.EMAIL%TYPE)
IS
BEGIN
    UPDATE DH_STAFF
    SET SALARY = p_salary,
        TELEPHONE = p_telephone,
        MOBILE = p_mobile,
        EMAIL = p_email
    WHERE STAFFNO = p_staffno;
    
    --if no staff exists with staff number
    if SQL%ROWCOUNT = 0
        THEN RAISE_APPLICATION_ERROR(-20002, 'Invalid Staff Number');
    end if;
    
    COMMIT;
END Staff_update_sp;
/




-- TASK 2-1
CREATE OR REPLACE FUNCTION get_branch_address (
    p_branchno IN DH_BRANCH.BRANCHNO%TYPE)
RETURN VARCHAR2
IS
    v_address VARCHAR2(200);
BEGIN
    SELECT street || ', ' || city
    INTO v_address
    FROM DH_BRANCH
    WHERE branchno = p_branchno;
RETURN v_address;

EXCEPTION
    WHEN NO_DATA_FOUND THEN
    RETURN 'Branch not found';
END;
/

commit;


-- Task 2-2

CREATE OR REPLACE PROCEDURE update_branch (
    p_branchno in DH_BRANCH.BRANCHNO%TYPE, 
    p_street in DH_BRANCH.STREET%TYPE, 
    p_city in DH_BRANCH.CITY%TYPE, 
    p_postcode in DH_BRANCH.POSTCODE%TYPE)
IS
v_count NUMBER;
BEGIN
    SELECT COUNT(*)
    INTO v_count
    FROM DH_BRANCH
    WHERE BRANCHNO = p_branchno;

IF v_count > 0 THEN
    UPDATE dh_branch
    SET street = p_street, city = p_city, postcode = p_postcode
    WHERE branchno = p_branchno;
    COMMIT;
ELSE
    RAISE_APPLICATION_ERROR(-20003, 'Invalid Branch Number'); --added for invalid
END IF;
END;
/

commit;


-- TASK 2-3
CREATE or REPLACE PROCEDURE new_branch (
    p_street in DH_BRANCH.STREET%TYPE, 
    p_city in DH_BRANCH.CITY%TYPE, 
    p_postcode in DH_BRANCH.POSTCODE%TYPE)
IS
v_max VARCHAR2;
v_number NUMBER;
v_alph VARCHAR2;
v_count NUMBER;

BEGIN
    SELECT MAX(BRANCHNO)
    INTO v_max
    FROM DH_BRANCH;
    
    IF v_max IS NULL THEN
        v_max := 'B001';
        INSERT INTO DH_BRANCH --added insert to save new values for empty table
        VALUES(v_max, p_street, p_city, p_postcode);
        COMMIT;
        
    ELSE
        -- set chars
        v_alph := SUBSTR(v_max, 1, 1);
         -- set number and add 1
        v_number := MOD(TO_NUMBER(SUBSTR(v_max, 2, 3)) + 1, 100);
        
        FOR I IN 1..100 LOOP
            
            IF V_NUMBER = 0 THEN
                V_NUMBER := V_NUMBER +1;
            END IF;
            
            -- set new max
            v_max := v_alph || LPAD(TO_CHAR(v_number), 3, '0');
            
            -- COUNT THE NEW VAR IN TABLE
            SELECT COUNT(*)
            INTO v_count
            FROM DH_CLIENT
            WHERE v_max = CLIENTNO;
            
            -- IF TABLE CONTAINS
            IF v_count > 0 THEN
                -- add 1 AND RESET COUNTER
                v_number := MOD(v_number + 1, 100);
                V_COUNT := 0;
            
            ELSE
                INSERT INTO DH_BRANCH VALUES(v_max, p_street, p_city, p_postcode);
                COMMIT;
                EXIT;
            END IF;
            
        END LOOP;
        
    END IF;            

END ;
/

commit;






-- TASK 3-1
CREATE OR REPLACE PROCEDURE new_client (
    p_fname IN DH_CLIENT.FNAME%TYPE,
    p_lname IN DH_CLIENT.LNAME%TYPE,
    p_telno IN DH_CLIENT.TELNO%TYPE,
    p_street IN DH_CLIENT.STREET%TYPE,
    p_city IN DH_CLIENT.CITY%TYPE,
    p_email IN DH_CLIENT.EMAIL%TYPE,
    p_preftype IN DH_CLIENT.PREFTYPE%TYPE,
    p_maxrent IN DH_CLIENT.MAXRENT%TYPE)
    
IS
v_max VARCHAR2;
v_number NUMBER;
v_alph VARCHAR2;
v_count NUMBER;

BEGIN
    SELECT MAX(CLIENTNO)
    INTO v_max
    FROM DH_CLIENT;
    
    IF v_max = NULL THEN
        v_max := 'CR01';
        
    ELSE
        -- set chars
        v_alph := SUBSTR(v_max, 1, 2);
         -- set number and add 1
        v_number := MOD(TO_NUMBER(SUBSTR(v_max, 3, 2)) + 1, 100);
        
        FOR I IN 1..100 LOOP
            
            IF V_NUMBER = 0 THEN
                V_NUMBER := V_NUMBER +1;
            END IF;
            
            -- set new max
            v_max := v_alph || LPAD(TO_CHAR(v_number), 2, '0');
            
            -- COUNT THE NEW VAR IN TABLE
            SELECT COUNT(*)
            INTO v_count
            FROM DH_CLIENT
            WHERE v_max = CLIENTNO;
            
            -- IF TABLE CONTAINS
            IF v_count > 0 THEN
                -- add 1 AND RESET COUNTER
                v_number := MOD(v_number + 1, 100);
                V_COUNT := 0;
            
            ELSE
            -- insert and exit
                INSERT INTO DH_CLIENT VALUES(v_max, p_fname, p_lname, p_telno, p_street,
            p_city, p_email, p_preftype, p_maxrent);
                COMMIT;
                EXIT;
            END IF;

        END LOOP;
        
    END IF;   

END;
/

commit;



-- Task 3-2

CREATE OR REPLACE PROCEDURE update_client (
    p_clientno IN DH_CLIENT.CLIENTNO%TYPE,
    p_fname IN DH_CLIENT.FNAME%TYPE,
    p_lname IN DH_CLIENT.LNAME%TYPE,
    p_telno IN DH_CLIENT.TELNO%TYPE,
    p_street IN DH_CLIENT.STREET%TYPE,
    p_city IN DH_CLIENT.CITY%TYPE,
    p_email IN DH_CLIENT.EMAIL%TYPE,
    p_preftype IN DH_CLIENT.PREFTYPE%TYPE,
    p_maxrent IN DH_CLIENT.MAXRENT%TYPE)
IS
v_count NUMBER;
BEGIN
    SELECT COUNT(*)
    INTO v_count
    FROM DH_CLIENT
    WHERE CLIENTNO = p_clientno;

IF v_count > 0 THEN
    UPDATE DH_CLIENT
    SET FNAME = p_fname, LNAME = p_lname, TELNO = p_telno, STREET = p_street,
    CITY = p_city, EMAIL = p_email, PREFTYPE = p_preftype, MAXRENT = p_maxrent
    WHERE CLIENTNO = p_clientno;
    COMMIT;
END IF;
END;
/

commit;

-- extras

CREATE OR REPLACE PROCEDURE delete_client (
    p_clientno IN DH_CLIENT.CLIENTNO%TYPE)
IS
v_count NUMBER;
BEGIN
    SELECT COUNT(*)
    INTO v_count
    FROM DH_CLIENT
    WHERE CLIENTNO = p_clientno;

IF v_count > 0 THEN    
    DELETE FROM dh_client
    WHERE clientno = p_clientno;
    COMMIT;
END IF;
END;
/

commit;

CREATE OR REPLACE PROCEDURE delete_branch (
    p_branchno IN DH_BRANCH.BRANCHNO%TYPE)
IS
v_count NUMBER;
BEGIN
    SELECT COUNT(*)
    INTO v_count
    FROM DH_BRANCH
    WHERE BRANCHNO = p_branchno;

IF v_count > 0 THEN    
    DELETE FROM dh_branch
    WHERE branchno = p_branchno;
    COMMIT;
END IF;
END;
/

commit;



CREATE OR REPLACE FUNCTION get_client_address (
    p_clientno IN DH_CLIENT.CLIENTNO%TYPE
)
RETURN VARCHAR2
IS
    v_address VARCHAR2(200);
BEGIN
    SELECT street || ', ' || city
    INTO v_address
    FROM DH_CLIENT
    WHERE clientno = p_clientno;

RETURN v_address;

EXCEPTION
    WHEN NO_DATA_FOUND THEN
    RETURN 'Client not found';
END;
/

commit;








