import os

from arkdicts.utils.parse_page import parse_page
from arkdicts.utils.utils import generate_exports, generate_filepath

dict_name = os.path.splitext(os.path.basename(__file__))[0]
titles_path, rime_path, fcitx_path = generate_filepath(dict_name)

parse_page(
    page_title="卫戍协议：盟约/PRTS盟约记录/盟约报告",
    output_path=titles_path,
    selector="table.wikitable>tbody>tr:first-child>td>div>div:nth-child(2)>b",
)

tweaks = []

exports = generate_exports(
    dict_name=dict_name,
    titles_path=titles_path,
    rime_path=rime_path,
    fcitx_path=fcitx_path,
    tweaks=tweaks,
)
