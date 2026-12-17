"""CLI Python penghitung anggaran belanja mingguan: sisa uang dan jatah belanja per hari."""
import argparse
def anggaran(uang,belanja,hari_sisa):
    sisa=uang-sum(belanja)
    return sisa,sisa/hari_sisa if hari_sisa else sisa
def main():
    p=argparse.ArgumentParser(description="Anggaran mingguan"); p.add_argument("uang",type=float); p.add_argument("hari",type=int); p.add_argument("belanja",type=float,nargs="*"); a=p.parse_args()
    sisa,per=anggaran(a.uang,a.belanja,a.hari); print(f"Sisa uang: Rp{sisa:,.0f}\nJatah per hari: Rp{per:,.0f}")
if __name__=="__main__": main()
