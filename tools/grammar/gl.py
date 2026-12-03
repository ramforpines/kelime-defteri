"""Gramer içeriği yazım yardımcıları. Test sorusu: Q(zorluk, etiket, soru, DOĞRU, [yanlışlar], açıklama). Doğru şık ilk yazılır; build.py şıkları karıştırır."""
def Q(lv,t,stem,right,wrongs,why):
    """wrongs: liste ya da {yanlış şık: neden yanlış} sözlüğü (şık notları sorunun içinde; notes/ dosyası gerekmez)."""
    if isinstance(wrongs,dict):return dict(lv=lv,t=t,stem=stem,right=right,wrongs=list(wrongs),why=why,nw=dict(wrongs))
    return dict(lv=lv,t=t,stem=stem,right=right,wrongs=list(wrongs),why=why)
