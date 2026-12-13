# 第 9 轮选页与选题（study_wiki）

**轮号：第 9 轮**（上一轮为第 8 轮，commit `d73e5fd`）
**分支：** `kettu/session-c92b70`（工作区 `D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`）
**本步只选页，不写作、不改正文。** 除 `_ops/wiki_state.json` 的 backlog 与 `_ops/rounds/round-009.json` 外，未改动任何 `docs/` 文件。

## 一、起点事实（来自 `node _ops/pipeline.mjs status`）

| 项 | 值 |
| --- | --- |
| 页面总数 | 693 |
| 状态分布 | baseline 453、polished 189、created 21、verified 20、expanded 10 |
| 已处理线路 | E1=10、V=20、Q=189、E2=21 |
| backlog | **0 条**（因此本步先按真实缺口补候选，再从中选） |
| 含 TODO / 占位的页 | 0 |
| 上一轮 commit | `d73e5fd` |

选择依据按 `_ops/PIPELINE.md` 阶段 0 的优先级：无 TODO 页 → 取断言密度高的页（V）→ 取篇幅明显不足且非索引页的页（E1）→ backlog 里 priority 最小者（E2）。

## 二、三条线的选页结果

### 校验线 V：4 页（3～5 页区间内）

选页标准：断言密度最高、数字最多、最容易被读者当真照抄的「开发板图鉴」页。这类页一页里有几十个引脚号、寄存器位与电气参数，错一个就误导一批人。

| # | 页面 | 现有行数 | 断言密度 | 这轮要核什么 |
| --- | --- | --- | --- | --- |
| V1 | `docs/hardware/boards/mcu/atmega328p.mdx`（ATmega328P / Uno R3） | 792 | 288 | 32 KB Flash / 2 KB SRAM / 1 KB EEPROM 与写擦寿命；三档速度分级；GPIO 23 条与 PDIP-28、TQFP-32 的 ADC 通道差；ADC 输入时钟 50～200 kHz、13 周期（首转换 25）、15 kSPS 与降分辨率 76.9 kSPS；REFS1:REFS0 三档参考源；定时器 2×8 位 + 1×16 位与 6 路 PWM 的 D3/D5/D6/D9/D10/D11 对应；USART0/TWI/SPI/INT0-1+PCINT；40 mA 单脚绝对最大与 20 mA@5 V 测试条件、200 mA 合计；四条功耗数字的条件；Arduino core 128 分频→125 kHz、bootloader 0.5 KB；avrdude 两条命令行参数 |
| V2 | `docs/hardware/boards/esp/esp32-s2.mdx`（ESP32-S2 / Saola-1） | 1149 | 260 | 43 个 GPIO 与 22～25 号不存在、GPIO46 仅输入；320 KB SRAM 与 RTC SRAM 16 KB 拆分；RTC ADC 13 位 vs 数字控制器 12 位、20 通道与 ADC1/ADC2 引脚区间、各衰减档有效区间；DAC 两路在 GPIO17/18 与 Saola-1 的 WS2812 占用；Flash/PSRAM 总线脚 26～37 在四种模式下的映射；strapping GPIO0/45/46 默认电平与下载模式组合；深睡唤醒源仅 RTCIO 0～21；输入门限 0.75/0.25×VDD、不耐 5 V、5.6 节电流表与 PSRAM 附加电流；UART 2 路 5 Mbps、SPI2 固定 IOMUX 脚；Table 1-1 变体与 EOL 状态。**数据手册写 12-bit、HAL 头文件写 13-bit 的冲突必须写明取舍依据** |
| V3 | `docs/hardware/boards/stm/l4.mdx`（STM32L4 / NUCLEO-L476RG） | 899 | 245 | DS10198 Table 4/5 的全部电流数字与唤醒时间（Run 100/39 µA/MHz、LP Run 136、Sleep 13～37、LP Sleep 40、Stop0 108 µA、Stop1 6.6/6.9、Stop2 1.1/1.4、Standby 0.12/0.42、Shutdown 0.03/0.33、14 µs 与 256 µs）；SRAM1/SRAM2 与 RRS 位保留规则；VDD 1.71～3.6 V、VBAT 1.55～3.6 V、FT 引脚范围；L452（DS11912）7 行电流对照；80 MHz 与 Range1/Range2 的电压-频率约束；封装脚数与可用 GPIO；Nucleo-64 板载 PA5/USART2/ST-LINK VCP；STOP2 代码的唤醒源与时钟恢复步骤 |
| V4 | `docs/hardware/boards/mcu/msp430.mdx`（MSP430 / MSP-EXP430G2ET） | 849 | 240 | SLAS735J 存储器表（16 KB Flash `0xC000～0xFFFF`、512 B RAM `0x0200～0x03FF`、256 B 信息区 `0x1000～0x10FF`、向量 `0xFFC0～0xFFFF`、Segment A 存校准且默认写保护）；电压-频率三档与 Flash 擦写 ≥2.2 V；ADC10 的 10 位/200 ksps/8 通道/1.5 与 2.5 V 参考/DTC；Timer0_A3 与 Timer1_A3 各 3 CCR、15 位 WDT+；USCI_A0 与 USCI_B0 的分工、G2452 用 USI；GPIO 24/16；SBW 与 eZ-FET；SLAU144 的三源三域与 DCO 四档校准；SLAU772A 的 LaunchPad 默认 1 MHz 口径；五档 LPM 电流与唤醒源、LPM3 代码段寄存器操作 |

每页的验收口径：每条 claim 给结论（**正确 / 已改正 / 无法核实并降级表述**）；只改有证据的错误，不改无据内容；补齐 `## 参考资料`，数字必须能指到「型号 + 文档 + 章节/表号」。

### 扩充现有页 E1：3 页（2～4 页区间内）

| # | 页面 | 现有 → 目标行数 | 这轮要补什么 |
| --- | --- | --- | --- |
| E1 | `docs/course/l1-hardware/03-minimum-system.mdx`（最小系统与复位电路） | 111 → 280～400 | 现在只有四件套表格、一个 RC 算式和一张排查图，缺可执行的取值依据。补：RC 与 EN/NRST 门限、LDO 上升时间对取值的约束；晶振负载电容 `CL=(C1·C2)/(C1+C2)+Cs`、ppm 与温漂、起振裕量；去耦按频段分工与摆放；启动脚表补 STM32 BOOT0/BOOT1 与 AVR 熔丝位（CKSEL/SUT）；四信号判据补测量方法；≥2 段带语言代码（ESP-IDF 读 `esp_reset_reason()`、AVR 熔丝写入或 STM32 复位源） |
| E1 | `docs/chips/stm32/first-project.mdx`（第一个工程：蓝板点灯全流程） | 107 → 300～420 | 现有流程能照做，但「为什么是这些数」缺失。补：时钟树逐项算清 HSE 8 MHz→PLL×9→72 MHz、APB1 /2=36 MHz 上限、APB2 /1、Flash 2WS 的出处；启动文件、向量表、链接脚本 MEMORY 与 map 文件里的栈/堆；SWD 排错矩阵（Connect under reset、频率、BOOT0、克隆芯片、PA13/14 被复用后的救援）；串口 ISP 的 AN2606 依据与 `stm32flash` 参数；`HAL_Delay` 与 `osDelay` 的差别；≥3 段带语言代码 |
| E1 | `docs/chips/stm32/from-esp32.mdx`（ESP32 ↔ STM32 迁移对照） | 85 → 280～380 | 现在是对照表集合，缺「同一件事两边怎么写」。补：GPIO 翻转、UART 发送、PWM/定时器、ADC 单次采样的双份代码；APB1/APB2 上限与外设时钟默认开关；NVIC 优先级分组 vs ESP 中断分配与 ISR 限制（IRAM、不可阻塞）；RTOS API 对照（任务/延时/队列/信号量/事件组）；Flash 分区表 vs 链接脚本、OTA vs IAP；迁移验收清单 |

三页都保留原 `id`、原标题与既有站内链接，只做加深，不重写与门禁无关的内容。

### 开新内容 E2：2 个主题（1～2 个区间内）

backlog 为空，所以先按站点真实缺口提出 **7 条候选**写进 `_ops/wiki_state.json` 的 `backlog`，再从中选 priority 最小的两条。

| 候选 | 优先级 | 为什么缺 | 权威资料在哪 |
| --- | --- | --- | --- |
| `hardware/fieldbus` 工业现场总线 | **p1（选中）** | 全站仅 5 页顺带出现 Modbus 这个词（esp-basics/01、esp-basics/30、esp-basics/33-uart-deep、stm-basics/20、reference/libraries），没有任何一页讲差分电平与共模范围、终端电阻与失效安全偏置、隔离与浪涌、帧格式与 CRC、异常码与主站轮询 | modbus.org 的 Application Protocol V1.1b3、Modbus over serial line V1.02、Messaging Implementation Guide；TI SLLA070D；ADI MAX3485 / ADM2483 数据手册 |
| `hardware/rf/05-lora` LoRa 与 LoRaWAN | **p2（选中）** | 7 页提到 LoRa 但都只是一句名词；射频栏目现有 4 篇只覆盖 2.4G，Sub-GHz 是空缺 | Semtech SX1262 产品页与 LoRa Design Guide；LoRa Alliance LoRaWAN 1.0.4 规范 |
| `hardware/measurement` 测量与仪器 | p2（保留） | 54 页出现「示波器」、21 页出现「逻辑分析仪」，都只在具体任务里顺带一句，缺带宽/采样率选型、探头补偿、地环路、分流电阻测电流 | Tektronix 示波器与探头白皮书 |
| `software/rust-embedded` 嵌入式 Rust | p3（保留） | 软件线只有 Python/C/C++ 三个 sidebar，Rust 仅在 10 页被提及，没有入门页 | rust-embedded book、embedonomicon、embassy 手册 |
| `hardware/thermal` 热设计 | p4（保留） | 13 页提到「热设计」，多是一句「注意散热」，缺 θJA/θJC、结温计算、散热路径与降额 | JEDEC JESD51-1、TI SPRA953C |
| `hardware/bms` 电池管理与 BMS | p4（保留） | 电源栏目有充电与保护，但 BMS 关键词全站 0 命中：缺保护 IC 与 MOS 选型、电量计、SOC 误差、均衡 | TI BQ34Z100-G1、BQ25895、ADI LTC6811 |
| `hardware/canopen-lin` CAN 上层协议 | p5（保留） | `chips/stm32/can.mdx` 只讲 STM32 CAN 外设，缺 CANopen 对象字典与 PDO/SDO/NMT、缺 LIN 主从调度 | CiA CANopen 知识库、LIN Subbus 规范入口 |

选中的两个主题本轮拆成以下 4 个页面任务：

| # | 页面 | 类型 | 规模 | 这轮要写什么 |
| --- | --- | --- | --- | --- |
| E2-1 | `docs/hardware/fieldbus/index.mdx` | 栏目首页（不写 id、`sidebar_position: 0`） | 50～80 行 | 这一栏解决什么问题、与 CAN/以太网/Modbus TCP 的分工表、两页目录与阅读顺序、接线与安全边界、与相邻栏目互链 |
| E2-2 | `docs/hardware/fieldbus/01-rs485.mdx` | 正文新页 | 280～420 行 | 差分与共模范围 −7～+12 V、门限 ±200 mV、单位负载与 32 节点、120 Ω 终端与失效安全偏置取值计算、速率-距离权衡、RE/DE 时序与 TC 中断、隔离与 TVS/共模电感/地环路、拓扑禁忌、收发器选型、验证方法；≥2 段代码（STM32 DE 控制、ESP-IDF RS-485 半双工） |
| E2-3 | `docs/hardware/fieldbus/02-modbus.mdx` | 正文新页 | 300～450 行 | PDU/RTU ADU/TCP ADU 分层、功能码 01/02/03/04/05/06/0F/10 字节布局、0-based 与 4xxxx 地址差一坑、大端与 32 位拼接、异常码、CRC16（0xA001）、3.5 字符帧间隔表、主站轮询策略（≤125 寄存器）、从站实现要点、抓包调试；≥2 段代码（CRC16 C、pymodbus 主站） |
| E2-4 | `docs/hardware/rf/05-lora.mdx` | 正文新页 | 300～450 行 | CSS 调制与 SF7～SF12 取舍、空中时间与占空比法规、灵敏度与链路预算算例、SX1262 的 SPI 命令流与 DIO1/TCXO/RF 开关、LoRaWAN 帧结构与 OTAA/ABP、Class A/B/C 与两个接收窗、与 WiFi/BLE/NB-IoT 的分工、天线净空、验证方法；≥2 段代码 |

伴随的两处小改（不计入三条线的页数，走 Q 通道）：

- `docs/hardware/rf/index.mdx`：目录表加第 5 行指向 `05-lora`，标题与 description 的「四页」改「五页」。
- `docs/hardware/index.mdx`：「五个横向专题」改「六个」，表格加一行指向 `./fieldbus/`。

## 三、验收标准（本步交给后续步骤执行）

| 项 | 标准 |
| --- | --- |
| 门禁 | `node _ops/pipeline.mjs gate --round _ops/rounds/round-009.json --strict` 退出码 0 |
| 来源 | `node _ops/pipeline.mjs sources --round _ops/rounds/round-009.json` 无 4xx/5xx，失效链接必须换成同等级权威来源 |
| 六个固定检查 | `check_sidebar.js`、`check_docid.py`、`check_jsx_safe.py`、`check_links.py`、`check_mdx_all.py`、`check_frontmatter.py` 全过 |
| 构建 | `npm run build` 成功，页数 ≥ 693（本轮新增 4 页，预期 ≥ 697） |
| 新页（E2 正文） | id 与文件名一致；description 40～120 字；≥250 行；≥1 mermaid；≥1 表格；≥2 段带语言代码；≥2 条参考资料 URL；无半角 `~`；无 TODO；站内链接真实存在 |
| 扩充页（E1） | ≥200 行（目标 280～420，硬上限 450）；≥1 mermaid；≥1 表格；≥2 段带语言代码；≥2 条参考资料；保留原 id 与既有链接 |
| 校验页（V） | 每条 claim 有结论；`## 参考资料` ≥1 条可访问 URL；只改有证据的错误 |
| 内容红线 | 数字能指到「型号 + 文档 + 章节/表号」；不认 CSDN/博客园/知乎/百度百科/内容农场；不写「实测」除非真跑过；不复制既有页面大段内容 |
| 侧边栏 | 由复核步骤统一改 `sidebars.ts`：新增「工业现场总线（3 篇）」分类（link 指向 `hardware/fieldbus/index`），「射频与天线（4 篇）」改「（5 篇）」并在末尾加 `hardware/rf/05-lora`；写作 agent 不碰该文件 |
| 发布 | 本步不发布。发布与线上抽检在第 7～8 步：新页 200 且正文命中关键词、随机路径 404、`systemctl is-active nginx` 与后台服务 active、`git status` 干净 |

## 四、判断与交代

1. **为什么 V 选开发板页而不是基础教程页**：`select --lane V` 给出的前五名里四名是开发板图鉴（atmega328p 288、esp32-s2 260、l4 245、msp430 240），这类页的每个数字都会被读者当作接线依据，改错代价最高；`power-levels.mdx` 分数虽最高（365），但第 8 轮刚校验过（状态 expanded，V 线已覆盖），本轮跳过以避免重复劳动。
2. **为什么 E1 选这三页**：它们都在 `select --lane E1` 的前列（52/59/60/61 行区间），且都不是 `index.mdx` 分页索引页，符合 PIPELINE 阶段 0 的排除规则。`advanced-index.mdx` 是栏目索引，按规则排除。
3. **为什么 E2 的新栏目首页用 `strict: false`**：站内 53 个 `index.mdx` 一律不写 `id`、篇幅 24～30 行；若强行要求 250 行，会与既有栏目首页风格冲突（第 4、5 轮的 `E2-*-index` 也是这么处理的）。两篇正文页仍走 `strict: true` 的 250 行门槛，栏目首页的实质内容由它链接的两篇正文承担。
4. **本轮不做的事**：不改 `sidebars.ts`、不改站点技术栈与依赖、不删既有页面、不动赛事内容、不把 `_ops/` 之外的东西纳入提交。
5. **环境坑复述**（后续步骤会真实撞到）：跑 `git` 前先清 `GIT_CONFIG_COUNT`、`GIT_CONFIG_VALUE_0`、`GIT_CONFIG_KEY_0`；MDX 不支持 `<!-- -->`；admonition 写 `:::tip[标题]`；正文半角 `~` 统一改 `～`；`index.mdx` 不写 `id`；站内链接指向目录首页写 `../xxx/`。

## 五、本步产出物

| 文件 | 说明 |
| --- | --- |
| `_ops/rounds/round-009.json` | 本轮任务单：13 个任务（V 4、E1 3、E2 4、Q 2），含每页的校验/写作要点、来源清单、行数目标与验收口径 |
| `_ops/wiki_state.json` | `backlog` 由 0 条扩到 7 条候选，选走 p1 `hardware/fieldbus` 与 p2 `hardware/rf/05-lora`，余 5 条留给后续轮次 |
| 本文件 | 选页与选题的说明与验收标准 |

未改动任何 `docs/` 下的页面：本步只选页，写作从下一步开始。
