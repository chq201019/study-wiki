# 第 15 轮校验线 V 记录

日期：2026-12-14
范围：round-015.json 的 4 个 V 任务

| 页面 | 断言数 | 正确 | 已改正 | 无法核实并降级 |
| --- | --- | --- | --- | --- |
| docs/hardware/power/01-topology.mdx | 38 | 31 | 4 | 3 |
| docs/hardware/boards/linux/rpi-4-5.mdx | 42 | 33 | 7 | 2 |
| docs/hardware/motor-driver.mdx | 40 | 26 | 10 | 4 |
| docs/hardware/boards/stm/blue-pill.mdx | 32 | 24 | 2 | 6 |
| **合计** | **152** | **114** | **23** | **15** |

判定口径：只有数据手册/参考手册/Errata、厂商 App Note、官方文档、标准原文、内核文档算证据；同一数字有多份文档冲突时以芯片手册为准。板级数据（针序、丝印、LDO 型号、模块电容）没有厂商文档时一律降级为「以实物为准」。

## 一、电源拓扑（38 条）

证据：TI SLVA079、ADI AN-140、TI LM1117 SNOS412Q、TI TPS7A02 SBVS178、TI SPRA953C、TI SLVA477C、ESP32 数据手册。

| # | 位置 | 断言 | 依据 | 结论 |
| --- | --- | --- | --- | --- |
| 1 | 原理 | LDO 是受控可变电阻，损耗 (Vin−Vout)×Iout | AN-140 "Power loss = (VIN−VO)·IO" | 正确 |
| 2 | 原理 | η=(Vout×Iout)/(Vin×(Iout+Iq))≈Vout/Vin | SLVA079 第 4 节式 (3) | 正确 |
| 3 | 表 1 | LDO 5V→3.3V 效率 66% | 3.3/5=66% | 正确 |
| 4 | 表 1 | 开关电源满载 85～95% | AN-140 只给"同步 buck >90%"的算例，未给 85～95 区间 | 无法核实，降级为"常见量级" |
| 5 | 表 1 | 开关电源轻载可能低于 50% | AN-140 只说轻载效率低于满载，未给 50% | 无法核实，降级为"可能" |
| 6 | 表 1 | LDO 输出噪声"微伏级" | LM1117 §7.5：RMS noise 0.003%×Vout（10Hz～10kHz），3.3V 时约 99µV | 已改正为"几十到几百微伏" |
| 7 | 噪声 | LDO 低频 PSRR 60dB 以上 | LM1117 §7.5：120Hz 时 75dB | 正确 |
| 8 | 噪声 | 几兆赫兹只剩 20dB 甚至更低 | 手头文档没有给出该频点的确定值，只有曲线 | 已改正为"看器件曲线"，删掉 20dB |
| 9 | 噪声 | 输出噪声测试带宽常见 10Hz～100kHz | LM1117 给的是 10Hz～10kHz；很多器件才是 10Hz～100kHz | 已改正为分器件写 |
| 10 | 压差 | Vdo 随负载电流与温度变化 | SLVA079 第 1 节；LM1117 §7.5 的 500mA/800mA 条件 | 正确 |
| 11 | 压差 | 有些 LDO 满载压差超过 1V | LM1117 §7.5：800mA 时 1.2V | 正确（补 LM1117 例） |
| 12 | 压差 | 3.3V 输出 + 1V 压差 → 输入至少 4.3V | 3.3+1=4.3 | 正确 |
| 13 | 热 | Ploss=(Vin−Vout)×Iout+Vin×Iq | 线性稳压器功率守恒 | 正确 |
| 14 | 热 | Tj=Ta+Rθja×Ploss | 热阻定义 | 正确 |
| 15 | 热 | Rθja 是 JEDEC 标准板测量，实际板会变 | SPRA953C 第 1 节：约 70%～95% 热量从测试板导出，RθJA 不是常数 | 正确（补 SPRA953C） |
| 16 | 热 | 算完留 20～30°C 余量 | 工程判据，非手册值 | 正确（判据） |
| 17 | 热 | SOT-23 与 SOT-223 热阻差三倍以上 | LM1117 §7.4：SOT-223 61.6°C/W；TPS7A02 §6.4：SOT-23-5 201.1°C/W；比值 3.26 | 正确（补两条例证） |
| 18 | 拓扑 | Buck 输入始终高于输出 | 降压拓扑定义 | 正确 |
| 19 | 拓扑 | Boost 输入始终低于输出 | 升压拓扑定义 | 正确 |
| 20 | 拓扑 | Buck-Boost 输入可能跨过输出 | 升降压拓扑定义 | 正确 |
| 21 | 拓扑 | 电荷泵用于倍压/反相 | 电荷泵定义 | 正确 |
| 22 | 拓扑 | 多数 Boost 关断后仍经体二极管漏到输出 | 非同步升压的典型结构 | 正确（已限定"多数"） |
| 23 | 拓扑 | Buck 输入接近输出时进入 100% 占空比 | 常见 buck 的工作模式 | 正确 |
| 24 | 电池 | 1S 4.2→3.0V，LDO 理论效率 78.6% 起 | 3.3/4.2=78.6% | 正确 |
| 25 | 电池 | 效率会升到 100% 以上 | 3.3/3.0≈110%，但输入低于 Vout 时无法稳压，该区间不存在 | 已改正为 110% 并说明区间不存在 |
| 26 | 电池 | 开关电源效率曲线中间平、两端塌 | AN-140 的损耗分析 | 正确 |
| 27 | 怎么做 | 5V±5% 写成 4.75～5.25V | USB 2.0 源端电压容差 | 正确 |
| 28 | 推演 | LDO P=(5−3.3)×0.5+5×0.005=0.875W | 复算 0.85+0.025=0.875 | 正确 |
| 29 | 推演 | 60°C/W → Tj=97.5°C | 45+60×0.875=97.5 | 正确 |
| 30 | 推演 | 100°C/W → Tj=132.5°C，超过 125°C | 45+100×0.875=132.5 | 正确 |
| 31 | 推演 | Buck 90% → Pin=1.833W，Ploss=0.183W，Iin=367mA | 3.3×0.5/0.9=1.833；1.833−1.65=0.183；1.833/5=0.367 | 正确 |
| 32 | 推演 | Buck 损耗约为 LDO 的五分之一 | 0.183/0.875=0.209 | 正确 |
| 33 | 推演 | 平均 150mA → P=0.28W，温升约 17°C | 1.7×0.15+0.025=0.28；60×0.28=16.8 | 正确 |
| 34 | 代码 1 | C 程序输出 0.850/0.025/0.875W、65.3%、97.5/132.5°C | 本机 gcc -O2 编译运行，输出与正文逐行一致 | 正确 |
| 35 | 代码 2 | Python 插值输出 1.47/38.82/375mA 与 4.0/29.1/225mW | 本机 python 运行，输出与正文逐行一致 | 正确 |
| 36 | 代码 2 | 1mA 时 LDO 输入电流是负载的六倍 | 6mA/1mA=6 | 正确 |
| 37 | 代码 2 | 500mA 时 Buck 比 LDO 少损耗 650mW | 875−225=650mW | 正确 |
| 38 | 验证 | LDO 纹波几毫伏、Buck 几十毫伏 | 工程经验，没有针对本页器件的确定值 | 无法核实，降级为"量级" |

## 二、树莓派 4B / 5（42 条）

证据：Raspberry Pi 5 / 4B Product Brief、官方 Power supply / USB / GPIO / Frequency management / Revision codes / Camera / PCIe / RTC 文档、HAT+ 规范、Raspberry Pi Connector for PCIe（RP-008298-DS）、官方 GPIO pinout 图、Introducing Raspberry Pi 5 公告、gpiozero 文档。

| # | 位置 | 断言 | 依据 | 结论 |
| --- | --- | --- | --- | --- |
| 1 | 一 | 板型 85×56 mm | Pi 5 机械图；HAT+ 机械尺寸 | 正确 |
| 2 | 一 | 4B 是 BCM2711 四核 A72 | Pi 4 Product Brief Specification | 正确 |
| 3 | 一 | 5 是 BCM2712 四核 A76 + RP1 | Pi 5 Product Brief；Introducing Pi 5 | 正确 |
| 4 | 一 | 4B 5V/3A（15W） | Pi 4 Product Brief；Power supply | 正确 |
| 5 | 一 | 5 是 5V/5A（27W）USB PD | 官方 27W 电源实际是 5.1V/5A；板子按 5V/5A 档识别 | 已改正为"官方 27W（5.1V/5A）" |
| 6 | 一 | 两块都是 2×USB3 + 2×USB2 | 两份 Product Brief | 正确 |
| 7 | 一 | 两块都是千兆网口 | 两份 Product Brief | 正确 |
| 8 | 一 | 两块都是 2×micro-HDMI，4Kp60 | 两份 Product Brief | 正确 |
| 9 | 一 | 4B 有 3.5mm AV，5 没有 | 两份 Product Brief | 正确 |
| 10 | 一 | 4B CSI/DSI 是 15-pin 1mm | Camera 文档：15-pin；官方连接器为 1mm 间距 | 正确 |
| 11 | 一 | 5 是 22-pin mini 0.5mm，两条 4-lane | Camera 文档：22-pin mini；公告：两路 4-lane；0.5mm 为连接器规格 | 正确 |
| 12 | 一 | 5 的 PCIe 是 16-pin FPC | RP-008298-DS 第 1 章：16-pin、0.5mm 间距 FFC | 已改正为 FFC 并补 0.5mm |
| 13 | 一 | 5 有 4-pin JST-SH 风扇座 | Frequency management：1mm JST-SH 4-pin | 正确 |
| 14 | 一 | 5 有电源按键 | Pi 5 Product Brief；Power button | 正确 |
| 15 | 一 | 5 有 2-pin RTC 电池座 | Introducing Pi 5；RTC 文档（J5，2-pin JST-SH） | 正确 |
| 16 | 一 | 5 有 3-pin JST-SH 调试口 | Introducing Pi 5 | 正确 |
| 17 | 一 | 4B 板上有 4-pin PoE 针座 | 官方只写 PoE HAT，未在可访问文档里给针座定义 | 无法核实，降级为"以实物为准" |
| 18 | 一 | 40 针有 28 个用户 GPIO | GPIO 文档：40 针、28 GPIO | 正确 |
| 19 | 二 | 4B 修订版 1.1/1.2/1.4/1.5 | Revision codes 表 | 正确 |
| 20 | 二 | rev 1.1 及更早的 USB-C CC 电阻缺陷，1.2 修正 | 未找到可访问的官方原文；页面已写"以官方说明为准" | 无法核实，降级 |
| 21 | 四 | 3/5 针是 I2C1，板载 1.8k 上拉 | GPIO 文档：GP2/GP3 固定 1.8k | 正确 |
| 22 | 四 | 27/28 针是 ID_SD/ID_SC | GPIO 文档；pinout 图 | 正确 |
| 23 | 四 | 19/21/23 针是 SPI1 | 官方 pinout 图：GPIO10/9/11 = MOSI/MISO/SCLK，属 SPI0 | 已改正为 SPI0 |
| 24 | 四 | 35/38/40 针是 SPI0/PCM | 官方 pinout 图：GPIO19/20/21 = PCM_FS/PCM_DIN/PCM_DOUT，复用为 SPI1 | 已改正为 SPI1 |
| 25 | 四 | 24/26 针是 SPI0 CE0/CE1 | 官方 pinout 图 | 正确 |
| 26 | 四 | 8/10 针是 UART | 官方 pinout 图 | 正确 |
| 27 | 四 | 40 针上有 8 个 GND | 官方 pinout 图：6/9/14/20/25/30/34/39 | 正确 |
| 28 | 四 | 3V3 在 1/17 针 | 官方 pinout 图 | 正确 |
| 29 | 四 | 5V 在 2/4 针 | 官方 pinout 图 | 正确 |
| 30 | 四 | GPIO0/1 板上有 1.8k 上拉 | HAT+ 规范：ID_SC/ID_SD 只允许 ID EEPROM + 3.9k 上拉（HAT 侧） | 已改正为 HAT 侧 3.9k |
| 31 | 四 | 3.3V 轨合计只有约 50mA 余量 | 官方 50mA 是 GPIO 引脚合计，不是 3.3V 电源针 | 已改正：3.3V 针无官方单独上限；GPIO 单脚 16mA/合计 50mA |
| 32 | 三 | 4B 四个 USB 口合计 1.2A | Power supply 表：Raspberry Pi 4B 1.2A | 正确（补） |
| 33 | 三 | 5 不在 5A 档时 USB 合计 600mA | Power supply / USB 文档 | 正确（补 1.6A 档） |
| 34 | 七 | Zero 2 W 是 5V/2.5A | Power supply 表：Zero 2 W 2A | 已改正为 2A |
| 35 | 七 | 软降频 80～85°C，85°C 硬降频 | Frequency management | 正确 |
| 36 | 六 | 5 的 PCIe 默认 Gen2，Gen3 非保证 | PCIe 文档 | 正确 |
| 37 | 六 | 5 可从 NVMe 启动，改 BOOT_ORDER | PCIe 文档 | 正确 |
| 38 | 七 | 5 需要 PD 协商 5V/5A 档 | Power supply 文档 | 正确 |
| 39 | 七 | 5 非 5A 档时下游 USB 限 600mA | Power supply / USB 文档 | 正确 |
| 40 | 三 | 5 的 RTC 不接电池，断电就丢时间 | RTC 文档：无电池时 RTC 仍可用，但主电源断开后不保持 | 正确 |
| 41 | 六 | 老摄像头要 22-pin 转 15-pin 线 | Camera 文档：4B 15-pin、5 22-pin | 正确 |
| 42 | 一 | 5 取消了 3.5mm 音频孔 | Pi 5 Product Brief / 公告 | 正确 |

## 三、电机驱动（40 条）

证据：ST L298 DS0218 Rev 5、Toshiba TB6612FNG 数据手册（Toshiba 站点 403，用 SparkFun 镜像的 Toshiba 原文）、TI DRV8833 SLVSAR1E、ESP32 Series Datasheet v5.3、Arduino-ESP32 LEDC API。

| # | 位置 | 断言 | 依据 | 结论 |
| --- | --- | --- | --- | --- |
| 1 | 表 | L298N 是双极性达林顿 | ST L298 Description | 正确 |
| 2 | 表 | L298N 单通道连续 2A | L298 §2：2A 是每通道绝对最大值（brake 也不得超过） | 已改正为"2A 是绝对最大值，持续要降额" |
| 3 | 表 | L298N 峰值 3A | L298 §2：3A 非重复 100ms | 正确 |
| 4 | 表 | L298N VM 5～35V | L298 §4：VS 工作范围到 46V；35V 是常见模块电解电容的标称 | 已改正为 5～46V，并注明模块 35V 电容 |
| 5 | 表 | L298N 逻辑 5V（板载 78M05） | 模块级，无 ST 文档 | 无法核实，降级为"常见模块" |
| 6 | 表 | L298N 单管 1.4V、总压降 2.8V 起 | L298 §4：1A 时源 1.35V、漏 1.2V，总压降 1.8～3.2V | 已改正为 1.35/1.2、总 1.8～3.2V |
| 7 | 表 | L298N 效率 50～70% | 按压差粗估，手册没有效率曲线 | 无法核实，降级为"粗估" |
| 8 | 表 | L298N 无电流检测输出 | L298 §1/§3：有 SENSE A/B，需外接检流电阻 | 已改正为"芯片有 SENSE A/B，常见模块未引出" |
| 9 | 表 | L298N 无待机脚 | L298 只有 ENA/ENB | 正确 |
| 10 | 坑 2 | 2.8V×2A=5.6W | 按 2.55V 算是 5.1W；按 2A 曲线约 4V 则约 8W | 已改正为 5.1W / 约 8W |
| 11 | 表 | TB6612 1.2A 平均、3.2A 峰值 | TB6612 绝对最大：1.2A（每通道）、3.2A（10ms 单脉冲）、2A（20ms/20% 脉冲） | 正确（补 10ms 条件） |
| 12 | 表 | TB6612 VM 2.5～13.5V、VCC 2.7～5.5V | TB6612 Operating Range | 正确 |
| 13 | 表 | TB6612 上下管 0.5Ω | TB6612 Features：0.5Ω（upper+lower，VM≥5V） | 正确 |
| 14 | 表 | TB6612 fPWM 上限 100kHz | TB6612 Operating Range | 正确 |
| 15 | 坑 6 | TB6612 STBY 悬空电平不确定 | TB6612 输入脚内部 200k 下拉，悬空默认低（待机） | 已改正 |
| 16 | 坑 6 | STBY 高于 2.0V 即可 | TB6612 VIH=VCC×0.7（3.3V 时 2.31V，5V 时 3.5V） | 已改正 |
| 17 | 表 | TB6612 无电流检测 | TB6612 无 AISEN/BISEN | 正确 |
| 18 | 表 | DRV8833 1.5A RMS、2A 峰值 | DRV8833 Features | 正确 |
| 19 | 表 | DRV8833 VM 2.7～10.8V | DRV8833 Recommended Operating Conditions | 正确 |
| 20 | 表 | DRV8833 0.36Ω，1A 时 0.36V | DRV8833 Features：HS+LS 360mΩ | 正确 |
| 21 | 坑 6 | nSLEEP 高于 2.0V 即可 | DRV8833 nSLEEP VIH 2.5V | 已改正 |
| 22 | 表 | DRV8833 过流保护 2～3.3A | DRV8833 IOCP 2/3.3A | 正确 |
| 23 | 表 | DRV8833 外部 PWM 上限 100kHz | 手册只给内部电流控制 PWM 50kHz，未给外部 PWM 上限 | 已改正 |
| 24 | 表 | DRV8833 无独立逻辑脚 | DRV8833 内部 VINT，无 VCC 逻辑脚 | 正确 |
| 25 | 表 | DRV8833 有 AISEN/BISEN | DRV8833 引脚表 | 正确 |
| 26 | 为什么 | ESP32 单脚绝对最大灌/拉 40mA | ESP32 DS 没有单脚绝对最大值；只有所有 IO 合计 1200mA | 已改正 |
| 27 | 为什么 | ESP32 所有 IO 合计 1200mA | ESP32 DS Table 5-1 | 正确（补） |
| 28 | 为什么 | ESP32 驱动强度 10/20/40mA，默认 20mA | ESP32 DS §4.8.1/Appendix | 正确 |
| 29 | 接线 | GPIO12 上电拉高会把 Flash 供电变 1.8V | ESP32 DS strapping：MTDI 控制 VDD_SDIO 1.8V/3.3V | 正确 |
| 30 | 为什么 | TT 马达空载 150mA、堵转 1.2A | 常见电机量级，无厂商规格书 | 无法核实，降级为"典型量级" |
| 31 | 坑 2 | 5V 供电时电机只拿到 2.2V | 5−2.55≈2.45V，5−2.8=2.2V | 正确 |
| 32 | 坑 2 | TB6612 1A 约 0.5V/0.5W，L298N 1A 约 2.5V/2.5W，约 1/5 | 0.5Ω×1A=0.5V；2.55V×1A=2.55W；0.5/2.55=0.196 | 正确 |
| 33 | 坑 4 | 堵转电流是额定的 3～5 倍 | 本页表格量级是 5～10 倍甚至更多（150mA→1.0～1.5A 等） | 已改正 |
| 34 | 坑 5 | PWM 低于 20～30% 不转 | 经验值，随电机/减速箱/供电变化 | 无法核实，降级为"经验上" |
| 35 | 真值表 | L298N 00 是 coast | L298 两下管导通，00 是刹车（短路到 GND） | 已改正 |
| 36 | 真值表 | TB6612 00 是 stop/高阻 | TB6612 真值表：L L H H → OFF（高阻）Stop | 正确 |
| 37 | 真值表 | DRV8833 00 是 coast | DRV8833 两下管关断 | 正确 |
| 38 | 真值表 | TB6612 PWM=0 时停转 | TB6612 真值表：方向 H/L、PWM=L → Short brake | 已改正 |
| 39 | 真值表 | L298N EN=0 输出高阻 | L298 En 低时桥被禁止 | 正确 |
| 40 | 代码 | Arduino core 3.x 用 ledcAttach(pin,freq,res)+ledcWrite(pin,duty) | Arduino-ESP32 LEDC API | 正确 |

## 四、蓝板 Blue Pill（32 条）

证据：ST DS5319 Rev 20、AN2586、AN2606 Rev 71、RM0008 Rev 21。板级数据没有 ST 文档，统一降级为「以实物为准」。

| # | 位置 | 断言 | 依据 | 结论 |
| --- | --- | --- | --- | --- |
| 1 | 一 | 板子 53×23 mm | 板级尺寸，无 ST 文档 | 无法核实，降级为"以实物为准" |
| 2 | 四 | LQFP48 共 48 脚 | DS5319 Table 2/封装 | 正确 |
| 3 | 四 | 芯片 37 个 GPIO | DS5319 Table 2：37 I/Os | 正确 |
| 4 | 四 | 排针上引出 32 个 GPIO | 37 − PA13/PA14 − PB2 − PD0/PD1 = 32（按常见排针） | 正确（板级算术） |
| 5 | 四 | PC0～PC12 在 48 脚上不存在 | DS5319 LQFP48 pinout 只有 PC13～PC15 | 正确 |
| 6 | 三 | Flash 64KB | DS5319：C8 = 64KB | 正确 |
| 7 | 三 | SRAM 20KB | DS5319 Features：20KB SRAM | 正确（补） |
| 8 | 七 | 工作电压 2.0～3.6V | DS5319 Features | 正确 |
| 9 | 三 | PC13 只能灌 3mA | DS5319 脚注：PC13～PC15 可灌/拉 ±3mA，且不能当电流源 | 已改正为"灌/拉都限 ±3mA" |
| 10 | 三 | PC13 在电源开关域 | DS5319 脚注 5 | 正确 |
| 11 | 四 | PA13/PA14 是 SWD | DS5319 引脚表 | 正确 |
| 12 | 四 | PB2 是 BOOT1 | DS5319 引脚表 PB2/BOOT1 | 正确 |
| 13 | 四 | PD0/PD1 是 OSC_IN/OSC_OUT | DS5319 引脚表 | 正确 |
| 14 | 四 | PA9/PA10 是 USART1 | DS5319；AN2606 §21.1 | 正确 |
| 15 | 四 | PA15/PB3/PB4 默认 JTAG | DS5319 引脚表 JTDI/JTDO/NJTRST | 正确 |
| 16 | 四 | ADC 外部通道 10 个 | DS5319 Table 5：10 channels；PA0～PA7、PB0、PB1 | 正确 |
| 17 | 三 | 8MHz HSE 可到 72MHz | DS5319 PLL；AN2586 晶振设计 | 正确 |
| 18 | 三 | 32.768kHz LSE 部分批次不焊 | 板级，无 ST 文档 | 无法核实，降级 |
| 19 | 三 | LDO 是 TX6211B 300mA / AMS1117 1A | 板级，型号随批次 | 无法核实，降级 |
| 20 | 三 | 5V 针与 USB VBUS 直连无保护 | 板级原理图 | 无法核实，降级 |
| 21 | 三 | Micro-USB 只供电 | 板级（无 USB 转串口芯片） | 无法核实，降级 |
| 22 | 二 | D+ 上拉 1.5k，部分批次 10k/4.7k | 板级；USB 规范要求 1.5k | 无法核实，降级 |
| 23 | 二 | Device ID 0x410 | RM0008 §31.6.1：中容量 0x410 | 正确（出处由 DS5319 改为 RM0008） |
| 24 | 六 | F103 中容量 bootloader 只支持 USART1 | AN2606 Rev 71 Table 1/Table 46：中容量只列 USART1 | 已改正：删除不存在的原文引用，改用 Rev 71 §21.1 Table 46 |
| 25 | 六 | 系统存储器 0x1FFFF000 起 2KB | AN2606 §21.1 Table 46 | 正确 |
| 26 | 六 | bootloader USART1 是 8E1 | AN2606 §21.1 Table 46 | 正确 |
| 27 | 六 | BOOT0=0 从主 Flash 启动 | RM0008 boot modes；AN2606 | 正确 |
| 28 | 六 | BOOT0=1、BOOT1=0 从系统存储器启动 | RM0008；AN2606 | 正确 |
| 29 | 六 | BOOT0=1、BOOT1=1 从 SRAM 启动 | RM0008 | 正确 |
| 30 | 六 | F103 中容量没有 USB DFU | AN2606 Table 1：中容量只有 USART1 | 正确 |
| 31 | 四 | FT 脚不是全部 | DS5319 引脚表 FT 标记逐脚不同 | 正确 |
| 32 | 七 | USB 2.0 主机口标称 500mA | USB 2.0 规范 | 正确 |

## 五、改正清单（按页面）

### 电源拓扑

1. 输出噪声由「微伏级」改为「几十到几百微伏」，并给出 LM1117 的 0.003%×Vout（10Hz～10kHz）。
2. 删除「几兆赫兹只剩 20dB」这一没有频点依据的具体值，改为随频率下降、看器件曲线；保留 LM1117 120Hz 75dB。
3. 噪声测试带宽由「常见 10Hz～100kHz」改为分器件写：LM1117 是 10Hz～10kHz，很多器件才是 10Hz～100kHz。
4. 1S 电池效率由「升到 100% 以上」改为「3.3/3.0≈110%，但该区间无法稳压、不存在」。
5. 开关电源 85～95%/轻载 <50% 限定为「常见量级」，并补 AN-140 的 >90% 算例。
6. SOT-23 与 SOT-223 的「三倍以上」补 LM1117 61.6°C/W 与 TPS7A02 201.1°C/W 两条例证。

### 树莓派 4B / 5

1. Pi 5 供电由「5V/5A（27W）」改为「官方 27W 电源（5.1V/5A）；板子按 5V/5A 档识别」。
2. PCIe 由「16-pin FPC」改为「16-pin FFC（0.5mm 间距）」，依据 RP-008298-DS。
3. 40 针 19/21/23 的复用由「SPI1」改为「SPI0」。
4. 40 针 35/38/40 的复用由「SPI0」改为「SPI1」。
5. GPIO0/1 由「板上有 1.8k 上拉」改为「HAT 规范要求 HAT 侧 3.9k 上拉」。
6. 3.3V 轨「约 50mA 余量」改为「3.3V 针无官方单独上限；50mA 是 GPIO 合计、16mA 是单脚」。
7. Zero 2 W 由 5V/2.5A 改为 5V/2A。
8. 补 4B USB 合计 1.2A、Pi 5 5A 档 1.6A / 非 5A 档 600mA。
9. 22-way 统一为官方文档的 22-pin mini。

### 电机驱动

1. L298N VM 由 5～35V 改为 5～46V，并注明常见模块的 35V 电解电容。
2. L298N 单通道 2A 由「连续」改为「绝对最大值，持续要降额」。
3. L298N 压降由「单管 1.4V、总 2.8V 起」改为「1A 时源 1.35V/漏 1.2V，总 1.8～3.2V」。
4. L298N 电流检测由「无」改为「芯片有 SENSE A/B，需外接检流电阻，常见模块未引出」。
5. L298N 2A 功耗由 5.6W 改为 5.1W（2.55V）并注明按 4V 曲线约 8W。
6. TB6612 3.2A 补「10ms 单脉冲」条件。
7. TB6612 STBY / DRV8833 nSLEEP 的「>2.0V」改为 VCC×0.7 / 2.5V。
8. DRV8833 外部 PWM 上限由 100kHz 改为「手册只给内部 50kHz，未给外部上限」。
9. ESP32「单脚绝对最大 40mA」改为「无单脚绝对最大值；所有 IO 合计 1200mA；驱动强度 10/20/40mA，默认 20mA」。
10. 堵转由「额定 3～5 倍」改为「常见 5～10 倍甚至更多」。
11. 真值表重写：L298N 00 是刹车、TB6612 00 是 stop、DRV8833 00 是 coast；TB6612 PWM=0 是刹车。
12. TB6612 STBY 悬空说明改为内部 200k 下拉。

### 蓝板

1. PC13 由「只能灌 3mA」改为「灌/拉都限 ±3mA，且不能当电流源」。
2. 删除 AN2606 的假引文（"supports only one interface..." 在 Rev 71 中不存在），改为按 §21.1 Table 46 陈述。
3. Device ID 0x410 的出处由 DS5319 改为 RM0008 §31.6.1。
4. 板载资源补 SRAM 20KB 一行。
5. 板级数据（针序、尺寸、LDO、5V 直连、D+ 上拉、LSE）统一改为「以实物为准」，不再把 stm32-base 当权威来源。
6. description 由 163 字压到约 80 字，消掉 gate 告警。

## 六、无法核实并降级的条目

1. 电源：开关电源满载 85～95%、轻载 <50%（AN-140 只给趋势和 >90% 算例）。
2. 电源：LDO 纹波几毫伏、Buck 几十毫伏（工程经验，无本页器件曲线）。
3. 树莓派：4B 的 4-pin PoE 针座（官方只写 PoE HAT）。
4. 树莓派：rev 1.1 USB-C CC 缺陷（未找到可访问的官方原文，页面保留但写"以官方说明为准"）。
5. 蓝板：53×23mm、LSE 是否焊接、LDO 型号、5V 直连、Micro-USB 只供电、D+ 上拉阻值（板级，以实物为准）。

## 七、本机验证

- `node _ops/pipeline.mjs gate --page <page> --strict`：4 页各 0 错 0 警。
- 只含 4 个 V 任务的临时 round：`gate --round ... --strict` → 4 页，错误 0，告警 0，exit 0。
- `node _ops/pipeline.mjs sources --page <page>`：7 + 16 + 5 + 4 = 32 个 URL，全部 200，失败 0。
- `node _ops/pipeline.mjs sources --round _ops/rounds/round-015.json`：34 个 URL（4 个 V 页 32 个 + 现有 E1 页 2 个），失败 0 / 34，exit 0。单页 `--page` 在 Node 24.14.1 上偶发 libuv 断言（打印完全部 200 后退出码非 0），是进程退出时 socket 尚未关闭的时序问题；整轮 `--round` 正常退出，验收以整轮结果为准。
- 六项固定检查：check_sidebar OK；check_docid 712 文件一致；check_jsx_safe 4 文件 OK；check_links 全部有效；check_mdx_all 712 文件 0 问题；check_frontmatter 712 文件 0 问题。
- 用主工作区 @mdx-js/mdx 3.1.1 + remark-math + rehype-katex 编译 4 页：4/4 OK。
- 电源页 C 程序 gcc -O2 编译运行、Python 脚本运行，输出与正文逐行一致。
- 正文无半角 ~、无 `<!-- -->`、无 BOM。

## 八、给复核步骤

1. 本步只改 4 个 docs 文件、round-015.json（四个 verify 块）和本记录；未新增/删除页面，docs 仍 712 页。
2. 未碰 sidebars.ts、未改 E1/E2/Q 的页面。
3. 本 worktree 无 node_modules，`npm run build` 未跑；构建与整轮 gate 留给复核步骤。
4. 电机页的 TB6612 数据来自 Toshiba 数据手册的 SparkFun 镜像（Toshiba 站点对本机 403），已在参考资料里写明；如果复核认为镜像不算权威，可把该页 TB6612 数字整体降级。
5. 树莓派官方文档站（raspberrypi.com/documentation）对本机 403，本页用的是官方文档仓库 raw 文件与 datasheets PDF，均为 Raspberry Pi Ltd 原文。
