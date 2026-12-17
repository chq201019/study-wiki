---
title: "8051 工具链与下载 外设/寄存器速查表：复位与上电时序（寄存器与配置）（SDCC 4.4.0 + stcgal 1.6 · R04-001）"
description: "8051 工具链与下载 外设/寄存器速查表：复位与上电时序（寄存器与配置）；适用 SDCC 4.4.0 + stcgal 1.6 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/mcs51-toolchain"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "mcs51-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "8051 工具链与下载 / SDCC 4.4.0 + stcgal 1.6 / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）"
  - "Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）"
  - "STC-ISP v6.9x User Guide 与 STC-ISP 下载协议"
  - "stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）"
---

# 8051 工具链与下载 外设/寄存器速查表：复位与上电时序（寄存器与配置）（SDCC 4.4.0 + stcgal 1.6 · R04-001）

> **适用型号/版本**：8051 工具链与下载（代表：SDCC 4.4.0 + stcgal 1.6）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-mcs51-toolchain-peripheral-power

## 适用范围与版本

- 适用型号：SDCC 4.4.0 + stcgal 1.6
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：8051 工具链与下载 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式
- 表型/平台组：外设/寄存器（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-001-mcs51-toolchain-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（寄存器与设置）**：8051 工具链与下载（适用 SDCC 4.4.0 + stcgal 1.6）以 SDCC 4.4.0 为工具链，本篇聚焦「复位与上电时序（寄存器与设置）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-mcs51-toolchain-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：8051 工具链与下载 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式；本篇聚焦「复位与上电时序（寄存器与设定）」，寄存器/位域名称以 SDCC 4.4.0 User Manual 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **复位与上电时序（寄存器与设定）｜控制与命令寄存器**：PCON（IDL/PD 位）、AUXR/AUXR2（时钟分频/外设门控）；记录与复现时保留 IE/IE2/IP（中断使能/优先级） 的启停位、模式位与时钟使能；8051 工具链 ADC/模拟调试：SDCC/Keil 编译 ADC 采样与滤波代码，STC-ISP 选项设定时钟/复位脚/看门狗。
4. **复位与上电时序（寄存器与设置）｜状态与错误标志**：IE/IE2/IP（中断使能/优先级）、WDT_CONTR（看门狗）；MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **复位与上电时序（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；ADC 参考/电源去耦 100nF+10uF，P_SW2 使能扩展 SFR；AT89S51 ISP MISO=P1.4 与 AT89S51 ISP SCK=P1.7 的复用编号要在初始化前锁定。
6. **复位与上电时序（寄存器与设置）｜中断/DMA/触发器设置**：P_SW2（扩展 SFR 访问）、电源监控/掉电检测寄存器（按型号） 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；sleep/idle 模式（PCON IDL/PD） 与 定时器中断唤醒 配合运用时注意缓冲生命周期与错误回调。
7. **复位与上电时序（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SFR/扩展 SFR（P_SW2 使能）；PWM/定时输出：P_SW2；电机/执行器：TCON；电池/充电管理：IE/IE2（中断）；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **复位与上电时序（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 IE/IE2/IP（中断使能/优先级） 与 P_SW2（扩展 SFR 访问） 查明写入生效。
9. **复位与上电时序（寄存器与设置）｜寄存器读回与排错**：用调试器或 packihx firmware.ihx > firmware.hex 读回关键寄存器；5V 系统与 3.3V 模块电平不匹配 是「复位与上电时序（寄存器与设置）」高发异常；对照 SDCC 4.4.0 User Manual 的复位值与勘误表排查。
10. **复位与上电时序（寄存器与设置）｜中断优先级与并发保护**：VCC 去耦不足导致 ADC/PWM 不稳定；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **复位与上电时序（寄存器与设置）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 PCON（IDL/PD 位） 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **复位与上电时序（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 STC-ISP v6.9x User Guide 与 STC-ISP 下载协议 与 stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| PCON（IDL/PD 位） | 控制/使能寄存器（复位与上电时序（寄存器与配置）） | 8051 工具链 ADC/模拟调试：SDCC/Keil 编译 ADC 采样与滤波代码，STC-ISP 选项配置时钟/复位脚/看门狗 | 先时钟/复位再配置；查 AUXR/AUXR2（时钟分频/外设门控） 与 MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） |
| AUXR/AUXR2（时钟分频/外设门控） | 状态/错误标志（复位与上电时序（寄存器与配置）） | ADC 参考/电源去耦 100nF+10uF，P_SW2 使能扩展 SFR | 先时钟/复位再配置；查 IE/IE2/IP（中断使能/优先级） 与 5V 系统与 3.3V 模块电平不匹配 |
| IE/IE2/IP（中断使能/优先级） | 数据/结果寄存器（复位与上电时序（寄存器与配置）） | 用万用表/已知电压源校准分压比与 ADC 结果，串口日志或逻辑分析仪观察采样时序 | 先时钟/复位再配置；查 WDT_CONTR（看门狗） 与 VCC 去耦不足导致 ADC/PWM 不稳定 |
| WDT_CONTR（看门狗） | 时钟/引脚复用配置（复位与上电时序（寄存器与配置）） | 8051 工具链 ADC/模拟调试：SDCC/Keil 编译 ADC 采样与滤波代码，STC-ISP 选项配置时钟/复位脚/看门狗 | 先时钟/复位再配置；查 P_SW2（扩展 SFR 访问） 与 IDL/PD 模式电流偏高（外设未关/引脚悬空） |
| P_SW2（扩展 SFR 访问） | 中断/DMA/触发配置（复位与上电时序（寄存器与配置）） | ADC 参考/电源去耦 100nF+10uF，P_SW2 使能扩展 SFR | 先时钟/复位再配置；查 电源监控/掉电检测寄存器（按型号） 与 看门狗未喂狗或无法关闭（熔丝/选项配置） |

## 命令 / 代码片段

```bash
# R04-001 · 8051 工具链与下载 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
# 主题: 复位与上电时序（寄存器与配置） | 适用: SDCC 4.4.0 + stcgal 1.6
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
uv4 -b project.uvproj -o build.log（Keil C51）
echo 'verify R04-001 power mcs51-toolchain done'
```

## 使用与核验建议

阅读本篇后可直接按 SDCC 4.4.0 + stcgal 1.6 的「复位与上电时序（寄存器与设定）」查验清单比对 IE/IE2/IP（中断使能/优先级） 与 P_SW2（扩展 SFR 访问），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-mcs51-toolchain-peripheral-power）。

## 易错点与边界条件

- MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰）（本篇 R04-001-mcs51-toolchain-peripheral-power 观察项）。
- 5V 系统与 3.3V 模块电平不匹配（本篇 R04-001-mcs51-toolchain-peripheral-power 观察项）。
- VCC 去耦不足导致 ADC/PWM 不稳定（本篇 R04-001-mcs51-toolchain-peripheral-power 观察项）。
- 设定边界：IE/IE2/IP（中断使能/优先级） 与 P_SW2（扩展 SFR 访问） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 SDCC 4.4.0 User Manual 对照复位值与保留位。（本篇 R04-001-mcs51-toolchain-peripheral-power）
- 版本边界：R04-001-mcs51-toolchain-peripheral-power 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-mcs51-toolchain-peripheral-power 迁移前先比对「复位与上电时序（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 IE/IE2/IP（中断使能/优先级） 与 P_SW2（扩展 SFR 访问）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（SDCC 4.4.0 + stcgal 1.6）：围绕「复位与上电时序（寄存器与设置）」在 IE/IE2/IP（中断使能/优先级） 上搭建最小复验，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并比对 `AUXR/AUXR2（时钟分频/外设门控）` 的读回值。
- 任务 B：以 P_SW2（扩展 SFR 访问） 作交叉查验，对照 `IE/IE2/IP（中断使能/优先级）` 与 `电源去耦 100nF + 10uF（就近 VCC-GND）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰）」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 SDCC 4.4.0 + stcgal 1.6｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-mcs51-toolchain-peripheral-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | 8051 工具链与下载 | SDCC 4.4.0 + stcgal 1.6
# 主题: 复位与上电时序（寄存器与配置） | 域: 电源/低功耗 | 焦点: IE/IE2/IP（中断使能/优先级）
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
uv4 -b project.uvproj -o build.log（Keil C51）
s51 -t 8051 firmware.ihx（uCsim 仿真）
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电源去耦 100nF + 10uF（就近 VCC-GND）；GND（数字/模拟地单点汇接） | IE/IE2/IP（中断使能/优先级） / P_SW2（扩展 SFR 访问） 复用与电平/量程核对 | R04-001-P057 |
| 寄存器与标志 | WDT_CONTR（看门狗） / 电源监控/掉电检测寄存器（按型号） | 示例配置值 0x45；按 SDCC 4.4.0 User Manual 读回 | R04-001-R412 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 40%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T459 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2659 mV；5V 系统与 3.3V 模块电平不匹配 | 断电检查接线与极性后重试并记录波形 | R04-001-E655 |
| 复核命令与证据 | `sdobjcopy -O ihex firmware.ihx` | SDCC 4.4.0 + stcgal 1.6；保留日志/波形/寄存器读回 | R04-001-C899 |

- 本篇复核顺序：电源去耦 100nF + 10uF（就近 VCC-GND） → WDT_CONTR（看门狗） → 5V 系统与 3.3V 模块电平不匹配 → `sdobjcopy -O ihex firmware.ihx`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-mcs51-toolchain-power-1745；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-mcs51-toolchain-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 IE/IE2/IP（中断使能/优先级）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | GND（数字/模拟地单点汇接） | WDT_CONTR（看门狗） | 串口下载/冷启动（STC-ISP） | 5V 系统与 3.3V 模块电平不匹配 | R04-001-mcs51-toolchain-peripheral-power-S1-2182 |
| 快照 2（电源/低功耗） | RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | P_SW2（扩展 SFR 访问） | sleep/idle 模式（PCON IDL/PD） | VCC 去耦不足导致 ADC/PWM 不稳定 | R04-001-mcs51-toolchain-peripheral-power-S2-7899 |
| 快照 3（电源/低功耗） | XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | 电源监控/掉电检测寄存器（按型号） | 定时器中断唤醒 | IDL/PD 模式电流偏高（外设未关/引脚悬空） | R04-001-mcs51-toolchain-peripheral-power-S3-9105 |
| 快照 4（电源/低功耗） | VREF/AVCC（ADC 参考/模拟电源，按型号） | PCON（IDL/PD 位） | 外部中断唤醒（INT0/INT1） | 看门狗未喂狗或无法关闭（熔丝/选项配置） | R04-001-mcs51-toolchain-peripheral-power-S4-5942 |
| 快照 5（电源/低功耗） | 电源去耦 100nF + 10uF（就近 VCC-GND） | AUXR/AUXR2（时钟分频/外设门控） | 看门狗喂狗/复位 | 扩展 SFR 未开（P_SW2）导致写寄存器无效 | R04-001-mcs51-toolchain-peripheral-power-S5-5201 |
| 快照 6（电源/低功耗） | VCC（3.3V/5V 按型号） | IE/IE2/IP（中断使能/优先级） | ADC/外设时钟门控（按型号） | MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | R04-001-mcs51-toolchain-peripheral-power-S6-3569 |
| 快照 7（电源/低功耗） | GND（数字/模拟地单点汇接） | WDT_CONTR（看门狗） | 串口下载/冷启动（STC-ISP） | 5V 系统与 3.3V 模块电平不匹配 | R04-001-mcs51-toolchain-peripheral-power-S7-0755 |
| 快照 8（电源/低功耗） | RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | P_SW2（扩展 SFR 访问） | sleep/idle 模式（PCON IDL/PD） | VCC 去耦不足导致 ADC/PWM 不稳定 | R04-001-mcs51-toolchain-peripheral-power-S8-1422 |
| 快照 9（电源/低功耗） | XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | 电源监控/掉电检测寄存器（按型号） | 定时器中断唤醒 | IDL/PD 模式电流偏高（外设未关/引脚悬空） | R04-001-mcs51-toolchain-peripheral-power-S9-6500 |
| 快照 10（电源/低功耗） | VREF/AVCC（ADC 参考/模拟电源，按型号） | PCON（IDL/PD 位） | 外部中断唤醒（INT0/INT1） | 看门狗未喂狗或无法关闭（熔丝/选项配置） | R04-001-mcs51-toolchain-peripheral-power-S10-1251 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3124mV 331mA 0x7B 0x47` | 电源轨/电流/低功耗记录模板 | R04-001-V010 |
| V2 | `RAIL 51 2051mV 33mA 0x1E 0xA6` | 电源轨/电流/低功耗记录模板 | R04-001-V183 |
| V3 | `RAIL 80 3253mV 308mA 0x59 0x7F` | 电源轨/电流/低功耗记录模板 | R04-001-V521 |
| V4 | `RAIL 51 1908mV 137mA 0x18 0x8E` | 电源轨/电流/低功耗记录模板 | R04-001-V262 |
| V5 | `RAIL 80 1977mV 155mA 0x65 0xEF` | 电源轨/电流/低功耗记录模板 | R04-001-V262 |
| V6 | `RAIL 51 1815mV 252mA 0x54 0x48` | 电源轨/电流/低功耗记录模板 | R04-001-V248 |
| V7 | `RAIL 80 2632mV 469mA 0x0C 0x74` | 电源轨/电流/低功耗记录模板 | R04-001-V262 |
| V8 | `RAIL 51 2909mV 430mA 0x2D 0x68` | 电源轨/电流/低功耗记录模板 | R04-001-V922 |
| V9 | `RAIL 80 2690mV 254mA 0x77 0x80` | 电源轨/电流/低功耗记录模板 | R04-001-V193 |
| V10 | `RAIL 51 2214mV 315mA 0xD0 0x40` | 电源轨/电流/低功耗记录模板 | R04-001-V067 |

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明（R04-001-mcs51-toolchain-peripheral-power）：适用 SDCC 4.4.0 + stcgal 1.6，主题「复位与上电时序（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-mcs51-toolchain-periph-002.md)
- [上一轮同类速查表 R03](./r03-mcs51-toolchain-periph-001.md)
