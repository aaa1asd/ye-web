
import streamlit as st

# 页面配置必须放在第一行
st.set_page_config(layout="wide")
st.title("火影忍者 · 村落图鉴")
st.divider()

# 会话状态初始化
# 控制村落角色按钮区显示
if "show_leaf_roles" not in st.session_state:
    st.session_state.show_leaf_roles = False
if "show_mist_roles" not in st.session_state:
    st.session_state.show_mist_roles = False

# 控制单个角色介绍面板
if "show_char_info" not in st.session_state:
    st.session_state.show_char_info = False
if "char_text" not in st.session_state:
    st.session_state.char_text = ""

# 顶层：左右村落按钮
col_leaf, col_mist = st.columns(2)
with col_leaf:
    if st.button("🍃 木叶村", use_container_width=True):
        st.session_state.show_leaf_roles = True
        st.session_state.show_mist_roles = False
        st.session_state.show_char_info = False
with col_mist:
    if st.button("🌫️ 雾隐村", use_container_width=True):
        st.session_state.show_mist_roles = True
        st.session_state.show_leaf_roles = False
        st.session_state.show_char_info = False

st.write("---")

# 木叶角色按钮区域（带边框卡片）
if st.session_state.show_leaf_roles:
    with st.container(border=True):
        st.subheader("木叶村角色列表，点击查看角色介绍")
        c1, c2, c3, c4, c5 = st.columns(5)
        with c1:
            if st.button("鸣人", use_container_width=True):
                st.session_state.show_char_info = True
                st.session_state.char_text = "漩涡鸣人：木叶七代目火影，九尾人柱力，性格乐观热血，擅长螺旋丸，目标成为火影守护同伴。"
        with c2:
            if st.button("佐助", use_container_width=True):
                st.session_state.show_char_info = True
                st.session_state.char_text = "宇智波佐助：宇智波一族幸存者，精通写轮眼，前期一心复仇，后期与鸣人共同拯救世界。"
        with c3:
            if st.button("卡卡西", use_container_width=True):
                st.session_state.show_char_info = True
                st.session_state.char_text = "旗木卡卡西：六代目火影，拷贝忍者，拥有写轮眼，精通上千种忍术，性格慵懒温柔。"
        with c4:
            if st.button("自来也", use_container_width=True):
                st.session_state.show_char_info = True
                st.session_state.char_text = "自来也：木叶三忍之一，蛤蟆仙人，鸣人师父，擅长仙术，一生游历写小说，为保护情报牺牲。"
        with c5:
            if st.button("纲手", use_container_width=True):
                st.session_state.show_char_info = True
                st.session_state.char_text = "纲手：木叶五代目火影，三忍之一，顶级医疗忍者，拥有怪力，守护村子的强大女火影。"

# 雾隐角色按钮区域（带边框卡片）
if st.session_state.show_mist_roles:
    with st.container(border=True):
        st.subheader("雾隐村角色列表，点击查看角色介绍")
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            if st.button("再不斩", use_container_width=True):
                st.session_state.show_char_info = True
                st.session_state.char_text = "桃地再不斩：雾隐鬼人，斩首大刀持有者，冷酷杀手，内心重视同伴白。"
        with c2:
            if st.button("白", use_container_width=True):
                st.session_state.show_char_info = True
                st.session_state.char_text = "白：再不斩的追随者，冰遁血继限界使用者，身世悲惨，甘愿为再不斩付出生命。"
        with c3:
            if st.button("鬼鲛", use_container_width=True):
                st.session_state.show_char_info = True
                st.session_state.char_text = "干柿鬼鲛：晓组织成员，大刀鲛肌持有者，擅长吸收查克拉，忠心于鼬。"
        with c4:
            if st.button("照美冥", use_container_width=True):
                st.session_state.show_char_info = True
                st.session_state.char_text = "五代水影照美冥：拥有熔遁与沸遁两种血继，性格成熟，带领雾隐走出血雾之里时代。"

st.write("---")

# 角色介绍展示卡片（点击角色后弹出文字）
if st.session_state.show_char_info:
    with st.container(border=True):
        st.header("角色详细介绍")
        st.write(st.session_state.char_text)
        if st.button("关闭介绍"):
            st.session_state.show_char_info = False
            st.rerun()