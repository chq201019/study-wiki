# 第 27 轮 E2：无刷电机六步换相与 ESC（3 页 + Q）

分支：kettu/session-c92b70-expand-new-19
工作区：D:\项目\study_wiki-worktrees\kettu-session-c92b70-exp-fe36d4da

## 交付页面（gate 口径：frontmatter 后的非空行）

| 页面 | 行数 | 目标 | mermaid | 表格 | 带语言代码块 | 参考资料 | description |
| --- | --- | --- | --- | --- | --- | --- | --- |
| docs/hardware/bldc-esc/index.mdx（无 id，sidebar_position 0） | 65 | 50～80 | 1 | 2 | 1 | 4 | 66 字 |
| docs/hardware/bldc-esc/01-six-step.mdx（id: 01-six-step） | 333 | 300～420 | 3 | 8 | 10 | 5 | 80 字 |
| docs/hardware/bldc-esc/02-esc-hardware.mdx（id: 02-esc-hardware） | 354 | 300～420 | 2 | 7 | 14 | 5 | 80 字 |

## 内容要点

- 01：BLDC 结构、梯形反电势 E=NlrBω（AN885 式 1）、极对数与扇区时间算例、六步换相表（TI DRV8308 Table 2）、悬空相与过零方向、120°/60° 霍尔、000/111 非法状态（Microchip QEI）、霍尔校准、霍尔中断代码、无感分压/虚拟中性点、四种过零实现、30° 延迟（AN1160、SPRABQ7）、NOISE_WIN、超前角、PWM 硬/软斩波、死区、启动对齐 200 ms/开环/切闭环、限流失步堵转、验证与故障表。
- 02：功率链路、MOSFET 选型/损耗算例（48 V、20 A、100 ns、20 kHz）、并联降额、母线最高电压、DRV8353 电荷泵带载（Qg×PWM，48 V/45 kHz 下 556 nC）、死区 50/100/200/400 ns、tDRIVE 500 ns～4 µs、IDRIVE=Qgd/tr 算例、SPI 16 位帧与寄存器初始化代码、低边采样与增益、RSENSE 与功耗算例、采样建立时间、母线电容与纹波、制动/回馈、保护表与动作顺序、逐周期限流、布局/地分割/散热、固件结构、DShot 帧/CRC/解码代码、故障处理、上电顺序、验证与故障表。
- Q：docs/hardware/index.mdx 十八→十九（3 处），专题表在 NFC 行后新增无刷电机行，链接 ./bldc-esc/。

## 来源（8 个去重 URL，sources 全部 200）

- https://ww1.microchip.com/downloads/en/Appnotes/00885a.pdf
- https://ww1.microchip.com/downloads/en/AppNotes/01160b.pdf
- https://www.ti.com/lit/an/sprabq7a/sprabq7a.pdf
- https://www.ti.com/lit/ds/symlink/drv8353.pdf
- https://www.ti.com/lit/ds/symlink/drv8308.pdf
- https://onlinedocs.microchip.com/oxy/GUID-D6315DA4-4399-4D39-80F4-F1F66A173640-en-US-4/GUID-D2200056-E6D2-42A7-9368-AD030724D356.html
- https://betaflight-com.pages.dev/docs/development/API/Dshot
- https://simplefoc.com/

## 关键数字的证据

- DRV8353 9～100 V、1 A 源/2 A 灌、VDS 0.06～2 V、消隐 1/2/4/8 µs、CSA 5/10/20/40、死区 50/100/200/400 ns、tDRIVE 500 ns～4 µs：DRV8353 数据手册 SLVSDY6A 电气特性表、Table 17、Gate Drive HS/LS 寄存器表。
- 电荷泵 25 mA（48 V）、45 kHz 下梯形 Qg < 556 nC：DRV8353 数据手册 §9.2.1.2.1 式 11 与算例。
- IDRIVE 13 nC/100～300 ns → 43～130 mA，选 100 mA；50～150 ns → 87～260 mA，选 200 mA：DRV8353 数据手册 §9.2.1.2.2 算例。
- VDS_OCP 75 A × 7.92 mΩ = 0.594 V → 0.6 V：DRV8353 数据手册 §9.2.1.2.3 算例。
- RSENSE 3.3 V、±40 A、增益 20、R < 2.5 mΩ：DRV8353 数据手册 §9.2.1.2.4 算例。
- 40 脚 WQFN RθJA 26.1°C/W：DRV8353 数据手册热信息表。
- 120° 三霍尔换相表：DRV8308 数据手册 SLVSCF7B Table 2。
- 过零在换相后 30°、200 ms 对齐、虚拟中性点、majority filter：AN1160。
- 硬/软斩波、单电阻采样、PWM 中点采样、NOISE_WIN、30° = v_timer/12：SPRABQ7A。
- 霍尔 4～24 V/5～15 mA、开集电极、60°/120° 安装、PWM 频率 ≥10× 电频率：AN885。
- DShot 16 位帧、CRC、DShot150/300/600 时序、0/1～47/48～2047：Betaflight 官方 DShot 文档。

## sidebars.ts 待复核步骤插入（本步不改）

父栏目 hardwareSidebar；位置：当前「NFC 与 RFID（3 篇）」分类之后、「传感器与执行器（4 篇）」之前。标题「无刷电机（3 篇）」，link doc hardware/bldc-esc/index，items 为 index、01-six-step、02-esc-hardware。完整块见 round-027.json 的 sidebar_notes。

## 本步实测（全部 exit 0）

- gate --round %TEMP%\r27-e2.json --strict：4 页，错误 0，告警 0。
- sources --round：8 个 URL，失败 0 / 8。
- check_sidebar：sidebars.ts OK。
- check_docid：所有 id 与文件名一致（751 文件）。
- check_jsx_safe：指定 4 页 0 处。
- check_links：所有相对链接有效。
- check_mdx_all：751 文件 0 问题。
- check_frontmatter：751 文件 0 问题。
- git diff --check：通过。

## 给复核/发布

- docs 748 → 751 页；构建基线应 ≥753（上一轮 750）。
- 本步未跑 npm run build（留给复核步统一跑）；未改 sidebars.ts、未改 round-027.json、未删页。
- 新增路由：/docs/hardware/bldc-esc/、/docs/hardware/bldc-esc/01-six-step、/docs/hardware/bldc-esc/02-esc-hardware。
- 发布抽检关键词建议：index「六步换相」、01「DRV8308」或「NOISE_WIN」、02「DRV8353」或「DShot」、hardware 首页「十九个横向专题」。
- 临时 node_modules junction 已删除，主工作区 node_modules 未受损。
