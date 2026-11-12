_A=None
LIMIT=40
from.idioma import t as _tr
BUDGET=536870912
class Step:
	__slots__='label','before','after','sel_before','sel_after','cost'
	def __init__(self,label,before,after,sel_before=_A,sel_after=_A):self.label=label;self.before=before;self.after=after;self.sel_before=list(sel_before or[]);self.sel_after=list(sel_after or[]);self.cost=sum(len(v)for v in before.values())+sum(len(v)for v in after.values())
class History:
	def __init__(self,limit=LIMIT,budget=BUDGET):self.limit=limit;self.budget=budget;self.undo_stack=[];self.redo_stack=[]
	def clear(self):self.undo_stack=[];self.redo_stack=[]
	def push(self,label,before,after,sel_before=_A,sel_after=_A):
		C=sel_after;B=sel_before;A={i:b for(i,b)in after.items()if before.get(i)!=b};D=list(B or[])==list(C or[])
		if not A and D:return False
		E={i:before[i]for i in A if i in before};self.undo_stack.append(Step(label,E,A,B,C));self.redo_stack=[];self._trim();return True
	def push_selection(self,antes,despues):return self.push(_tr('selección'),{},{},antes,despues)
	def _trim(self):
		while len(self.undo_stack)>self.limit:self.undo_stack.pop(0)
		total=sum(s.cost for s in self.undo_stack)
		while total>self.budget and len(self.undo_stack)>1:total-=self.undo_stack.pop(0).cost
	def can_undo(self):return bool(self.undo_stack)
	def can_redo(self):return bool(self.redo_stack)
	def undo_label(self):return self.undo_stack[-1].label if self.undo_stack else''
	def redo_label(self):return self.redo_stack[-1].label if self.redo_stack else''
	def undo(self):
		if not self.undo_stack:return
		step=self.undo_stack.pop();self.redo_stack.append(step);return step.label,step.before,step.sel_before
	def redo(self):
		if not self.redo_stack:return
		step=self.redo_stack.pop();self.undo_stack.append(step);return step.label,step.after,step.sel_after
