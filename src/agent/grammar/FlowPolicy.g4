grammar FlowPolicy;

program   : statement+ EOF ;

statement : rule
          | labeling
          | validation
          ;

// Rule 1: smoothed threshold, with its guards first.
rule      : 'RULE' ID 'ON' STRING 'WATCH' STRING
            guard*
            'USING' 'LABELS' 'OF' STRING 'AND' STRING
            'WHEN' 'NOT' 'OFF' 'AVERAGE' 'OVER' NUMBER 'READINGS'
            'BELOW' NUMBER
            'FOR' NUMBER 'IN' 'A' 'ROW'
            'THEN' 'CREATE' 'WORKORDER'
            ';' ;

// Rules 4 and 5: freshness and sampling-interval guards.
guard     : 'REQUIRE' 'FRESH' 'WITHIN' NUMBER 'HOURS' 'OF' 'REFERENCE' ';'
          | 'REQUIRE' 'INTERVAL' NUMBER 'SECONDS' 'TOLERANCE' NUMBER ';'
          ;

// Rule 3: labeling. Classifies readings; creates nothing.
labeling  : 'LABEL' STRING 'USING' STRING 'AS' 'OFF' 'DROPOUT' 'RUNNING' ';' ;

// Rule 2: failure code validation.
validation: 'VALIDATE' 'FAILURE_CODE' 'AGAINST' 'CATALOG' ';' ;

ID        : [A-Za-z_][A-Za-z0-9_]* ;
NUMBER    : [0-9]+ ('.' [0-9]+)? ;
STRING    : '"' ~["\r\n]* '"' ;
WS        : [ \t\r\n]+ -> skip ;