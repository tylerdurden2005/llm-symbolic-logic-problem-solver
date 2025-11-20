

from module2.base_object import  Node
from module2.logical_exp_parser import LogicalExpressionParser
from module2.logical_exp_parser import TreeToStringConverter
from module2.prenex_normal_from import Prenexer

from module2.scolem_normal_form import Skolemizer



op = ['∧', '∨', '→', '≡', '¬']
q= ['∃', '∀']

stroka = "(P → ∃xQ[x]) ∨ ∀yR[y]"

parser = LogicalExpressionParser()
formula = parser.parse(stroka)
Skolem = Skolemizer() #.skolemize(formula)
Prenex = Prenexer() # test: .take_out_quanters(formula); .to_CNF(formula);
# .rename_related_vars(formula); .push_negation_to_atoms(formula); .replacement_impl_equiv(formula)

#new_f = Skolem.skolemize(formula)
new_f = Prenex.replacement_impl_equiv(formula)
#print(new_f.visualize_tree())
new_f = Prenex.push_negation_to_atoms(new_f)
#new_f = Prenex.to_CNF(new_f)
#print(new_f.visualize_tree())
new_f = Prenex.rename_related_vars(new_f)
print(new_f.visualize_tree())

new_f = Prenex.take_out_quanters(new_f)
print(new_f.visualize_tree())
new_f = Prenex.to_CNF(new_f)
print(new_f.visualize_tree())

#new_f = Skolem.build_skolem_form(new_f)
#print(new_f.visualize_tree())
conv = TreeToStringConverter()
print(conv.convert(new_f))
#inorder(new_f)


