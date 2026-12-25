import re
p="references.bib"
s=open(p,encoding="utf-8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
V="% VERIFIED 2026-12-14: Crossref"
rep("% VERIFY: missing page numbers in Asian Development Review Vol 43(2)\n",V+" 10.1142/S011611052650006X\n")
rep("  number = {2},\n  doi = {10.1142/S011611052650006X}","  number = {2},\n  pages = {197--229},\n  doi = {10.1142/S011611052650006X}")
rep("% VERIFY: missing authors and journal name confirmation\n",V+" 10.1080/09654313.2016.1246517\n")
rep("@article{relatedvariety2016,\n","@article{relatedvariety2016,\n  author = {Content, Jeroen and Frenken, Koen},\n  journal = {European Planning Studies},\n  volume = {24},\n  number = {12},\n  pages = {2097--2112},\n")
rep("% VERIFY: missing author names\n@article{chinaplusone2025,\n",V+" jihi.v21i2.9437\n@article{chinaplusone2025,\n  author = {Tran, Thi Mong Tuyen},\n")
rep("% VERIFY: missing author names / pages in ERL\n@article{cbam_erl_2026,\n",V+" 10.1088/1748-9326/ae2eea\n@article{cbam_erl_2026,\n  author = {Damborg, Julie and Nasiritousi, Naghmeh and Linn{\\'e}r, Bj{\\\"o}rn-Ola and Neset, Tina-Simone},\n  volume = {21},\n  number = {2},\n  pages = {023001},\n")
rep("% VERIFY: verify volume/pages via Crossref/OpenAlex\n@article{chu2024steel,\n  author = {Chu, L. and Do, T. N. and Dang, K.},",V+" 10.1016/j.enpol.2024.114293\n@article{chu2024steel,\n  author = {Chu, Long and Do, Thang Nam and Le, Thi Ha Lien and Ho, Quoc Anh and Dang, Khoi},\n  volume = {193},\n  pages = {114293},")
rep("% VERIFY: verify volume/pages via Crossref/OpenAlex\n@article{manguera2025,\n  author = {Manguera, M. C. R.},",V+" 10.1355/ae42-3d\n@article{manguera2025,\n  author = {Manguera, Mark Carmelo R.},\n  volume = {42},\n  number = {3},\n  pages = {303--321},")
rep("% VERIFY: verify volume/pages via Crossref/OpenAlex\n@article{tung2026us,\n  author = {Tung, B. T.},",V+" 10.11130/jei.2026007 (chưa có volume/pages)\n@article{tung2026us,\n  author = {Tung, Bui Thanh},")
rep("% VERIFY: verify volume/pages via Crossref/OpenAlex\n@article{peng2026quantifying,\n  author = {Peng, S. J. and Wu, L. M. and Gao, B.},",V+" 10.1016/j.chieco.2026.102743\n@article{peng2026quantifying,\n  author = {Peng, Shuijun and Wu, Lamei and Zhou, Shangyao and Xu, Jialin and Gao, Bo},\n  volume = {99},")
open(p,"w",encoding="utf-8").write(s)
print("ok")
