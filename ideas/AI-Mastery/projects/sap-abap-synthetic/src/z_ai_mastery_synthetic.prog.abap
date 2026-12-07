REPORT z_ai_mastery_synthetic.

" 教学伪业务：所有规则与输入均为人工合成。
" 本程序不读取数据库、不调用 SAP API、不执行采购/审批操作。
TYPES ty_action TYPE c LENGTH 1.

FORM classify_order
  USING
    iv_amount_points TYPE i
    iv_urgent_flag   TYPE c
  CHANGING
    cv_action        TYPE ty_action.

  IF iv_amount_points < 0.
    cv_action = 'I'.
  ELSEIF iv_urgent_flag <> space AND iv_urgent_flag <> 'U'.
    cv_action = 'I'.
  ELSEIF iv_urgent_flag = 'U' OR iv_amount_points >= 5000.
    cv_action = 'R'.
  ELSE.
    cv_action = 'A'.
  ENDIF.

ENDFORM.
