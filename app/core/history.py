_A=None
LIMIT=40
from.idioma import t as _tr
BUDGET=536870912
class Step:
	__slots__='label','before','after','sel_before','sel_after','cost'
	def __init__(A,label,before,after,sel_before=_A,sel_after=_A):C=after;B=before;A.label=label;A.before=B;A.after=C;A.sel_before=list(sel_before or[]);A.sel_after=list(sel_after or[]);A.cost=sum(len(A)for A in B.values())+sum(len(A)for A in C.values())
class History:
	def __init__(A,limit=LIMIT,budget=BUDGET):A.limit=limit;A.budget=budget;A.undo_stack=[];A.redo_stack=[]
	def clear(A):A.undo_stack=[];A.redo_stack=[]
	def push(A,label,before,after,sel_before=_A,sel_after=_A):
		E=sel_after;D=sel_before;B=before;C={A:C for(A,C)in after.items()if B.get(A)!=C};F=list(D or[])==list(E or[])
		if not C and F:return False
		G={A:B[A]for A in C if A in B};A.undo_stack.append(Step(label,G,C,D,E));A.redo_stack=[];A._trim();return True
	def push_selection(A,antes,despues):return A.push(_tr('selección'),{},{},antes,despues)
	def _trim(A):
		while len(A.undo_stack)>A.limit:A.undo_stack.pop(0)
		B=sum(A.cost for A in A.undo_stack)
		while B>A.budget and len(A.undo_stack)>1:B-=A.undo_stack.pop(0).cost
	def can_undo(A):return bool(A.undo_stack)
	def can_redo(A):return bool(A.redo_stack)
	def undo_label(A):return A.undo_stack[-1].label if A.undo_stack else''
	def redo_label(A):return A.redo_stack[-1].label if A.redo_stack else''
	def undo(B):
		if not B.undo_stack:return
		A=B.undo_stack.pop();B.redo_stack.append(A);return A.label,A.before,A.sel_before
	def redo(B):
		if not B.redo_stack:return
		A=B.redo_stack.pop();B.undo_stack.append(A);return A.label,A.after,A.sel_after
