grammar Rules;

// A policy file is one or more statements. Each statement is either a flow
// rule, a labeling clause, a failure-code validation, or an FMSR asset block.
program   : statement+ EOF ;

statement : rule
          | labeling
          | validation
          | asset
          ;

// ---------- Flow rules (rule 1, with guards for rules 4 and 5) ----------

// Rule 1: the threshold decision. Watches one sensor on one asset. Only readings
// that are not OFF count toward the threshold. Fires a work order when the
// one-hour average (AVERAGE OVER n READINGS) is below the limit for a set
// number of consecutive averages. The numbers here must match rule_config.py.
rule      : 'RULE' ID 'ON' STRING 'WATCH' STRING
            guard*
            'USING' 'LABELS' 'OF' STRING 'AND' STRING
            'WHEN' 'NOT' 'OFF' 'AVERAGE' 'OVER' NUMBER 'READINGS'
            'BELOW' NUMBER
            'FOR' NUMBER 'IN' 'A' 'ROW'
            'THEN' 'CREATE' 'WORKORDER'
            ';' ;

// Guards run before the threshold. If a guard fails, the rule does not run.
//   Rule 4 (freshness): the newest reading must be within the given hours of
//   the run's reference time. Stale data must not produce a work order.
//   Rule 5 (interval): the median gap between readings must match the expected
//   seconds, within the tolerance. One irregular gap does not fail the check.
guard     : 'REQUIRE' 'FRESH' 'WITHIN' NUMBER 'HOURS' 'OF' 'REFERENCE' ';'
          | 'REQUIRE' 'INTERVAL' NUMBER 'SECONDS' 'TOLERANCE' NUMBER ';'
          ;

// ---------- Labeling (rule 3) ----------

// Rule 3: classifies each reading as OFF, DROPOUT, or RUNNING. A reading is OFF
// when power is off or missing. DROPOUT means flow is zero or missing while
// power is on; it reaches the threshold and is reported as sensor evidence.
// RUNNING means flow is above zero. Labeling creates no work order.
labeling  : 'LABEL' STRING 'USING' STRING 'AS' 'OFF' 'DROPOUT' 'RUNNING' ';' ;

// ---------- Validation (rule 2) ----------

// Rule 2: a failure code attached to a work order must exist in the failure-code
// catalog. A code not in the catalog is rejected; no code means no check.
validation: 'VALIDATE' 'FAILURE_CODE' 'AGAINST' 'CATALOG' ';' ;

// ---------- FMSR asset blocks (teammate's rules) ----------

// An asset block names an asset and lists the failure modes it can show.
// SOURCE and EXHAUSTIVE are optional metadata. MODES is required.
asset     : 'ASSET' assetName '{' source? exhaustive? modes '}' ;

assetName : ID
          | STRING
          ;

// Where the asset's failure-mode data came from.
source    : 'SOURCE' STRING ';' ;

// true if the listed failure modes are the complete set for this asset.
exhaustive: 'EXHAUSTIVE' BOOL ';' ;

// At least one failure mode is required.
modes     : 'MODES' '{' failureMode+ '}' ;

failureMode: STRING ';' ;

// ---------- Lexer ----------

// Order matters: BOOL must come before ID, or "true" lexes as an ID.
BOOL      : 'true' | 'false' ;
NUMBER    : [0-9]+ ('.' [0-9]+)? ;
ID        : [a-zA-Z_] [a-zA-Z0-9_]* ;
STRING    : '"' ( ~["\\\r\n] | '\\' . )* '"' ;

// Comments and whitespace are skipped by the lexer.
COMMENT   : '#' ~[\r\n]* -> skip ;
WS        : [ \t\r\n]+ -> skip ;