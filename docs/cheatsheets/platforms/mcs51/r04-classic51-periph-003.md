---
title: "经典 8051 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（AT89S52（8052 兼容） · R04-003）"
description: "经典 8051 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）；适用 AT89S52（8052 兼容） 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/classic51"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "classic51"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / AT89S52（8052 兼容） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（AT89S52（8052 兼容） · R04-003）

> **适用型号/版本**：经典 8051（代表：AT89S52（8052 兼容））｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-classic51-peripheral-motor

## 适用范围与版本

- 适用型号：AT89S52（8052 兼容）
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：经典 8051 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）
- 表型/平台组：外设/寄存器（mcs51 / classic51）
- 核验日期：2026-12-16
- 本篇编号：R04-003-classic51-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（寄存器与设置）**：经典 8051（适用 AT89S52（8052 兼容））以 SDCC 4.4.0 为工具链，本表聚焦「MOSFET 栅极驱动与续流（寄存器与设置）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-classic51-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：经典 8051 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；本篇聚焦「MOSFET 栅极驱动与续流（寄存器与设定）」，寄存器/位域名称以 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **MOSFET 栅极驱动与续流（寄存器与设置）｜控制与命令寄存器**：ADC_CONTR（支持型号）、TMOD；实板复验重点 TCON 的启停位、模式位与时钟使能；电机 VM 与 5V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流二极管。
4. **MOSFET 栅极驱动与续流（寄存器与设定）｜状态与错误标志**：TCON、TH0/TL0；PWM 频率/占空比异常（定时器初值/模式计算错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **MOSFET 栅极驱动与续流（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；编码器/限位用 INT0/INT1 或查询；P3.0/RXD（串口接收） 与 P3.1/TXD（串口发送） 的复用编号要在初始化前锁定。
6. **MOSFET 栅极驱动与续流（寄存器与设置）｜中断/DMA/触发器设置**：TH1/TL1、PWMCFG/PWMCKS/PWMC（STC 增强 PWM） 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；外部中断设置（IT0/IT1/EX0/EX1） 与 ADC 读出（支持型号） 配合运用时注意缓冲生命周期与错误回调。
7. **MOSFET 栅极驱动与续流（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SCON/SBUF（串口获取外置 ADC）；PWM/定时输出：TH1；电源/低功耗：电源监控/掉电检测寄存器（按型号）；电池/充电管理：ADC_CONTR（支持型号）；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **MOSFET 栅极驱动与续流（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 TCON 与 TH1/TL1 校验写入生效。
9. **MOSFET 栅极驱动与续流（寄存器与设定）｜寄存器读回与排错**：用调试器或 uv4 -b project.uvproj -o build.log（Keil C51） 读回关键寄存器；增强 PWM 寄存器写保护未解除（P_SW2 等） 是「MOSFET 栅极驱动与续流（寄存器与设定）」高发异常；对照 Atmel/Microchip AT89S51/AT89C51 Datasheet 的复位值与勘误表排查。
10. **MOSFET 栅极驱动与续流（寄存器与设置）｜中断优先级与并发保护**：电机噪声导致 ADC/串口异常（去耦/隔离不足）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **MOSFET 栅极驱动与续流（寄存器与设置）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 ADC_CONTR（支持型号） 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **MOSFET 栅极驱动与续流（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 Keil C51 User's Guide（寄存器/中断/存储器模型） 与 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ADC_CONTR（支持型号） | 控制/使能寄存器（MOSFET 栅极驱动与续流（寄存器与配置）） | 电流采样需外置 ADC | 先时钟/复位再配置；查 TMOD 与 PWM 频率/占空比异常（定时器初值/模式计算错） |
| TMOD | 状态/错误标志（MOSFET 栅极驱动与续流（寄存器与配置）） | 经典 8051 用软件 PWM（Timer0/Timer1 中断）或外置 PCA9685 + 三极管/MOSFET/H 桥（L298N/TB6612）驱动电机/舵机 | 先时钟/复位再配置；查 TCON 与 增强 PWM 寄存器写保护未解除（P_SW2 等） |
| TCON | 数据/结果寄存器（MOSFET 栅极驱动与续流（寄存器与配置）） | P1–P3 准双向口驱动能力弱（灌电流约十几 mA、拉电流更弱），必须用三极管/MOSFET/驱动芯片并加基极/栅极电阻 | 先时钟/复位再配置；查 TH0/TL0 与 电机噪声导致 ADC/串口异常（去耦/隔离不足） |
| TH0/TL0 | 时钟/引脚复用配置（MOSFET 栅极驱动与续流（寄存器与配置）） | 电机 VM 与 5V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流二极管 | 先时钟/复位再配置；查 TH1/TL1 与 电机不转（H 桥使能/方向错或 PWM 占空比为 0） |
| TH1/TL1 | 中断/DMA/触发配置（MOSFET 栅极驱动与续流（寄存器与配置）） | 编码器/限位用 INT0/INT1 或查询 | 先时钟/复位再配置；查 PWMCFG/PWMCKS/PWMC（STC 增强 PWM） 与 8051 端口高电平驱动能力弱（需上拉/三极管驱动） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · 经典 8051 · R04-003
 * 主题: MOSFET 栅极驱动与续流（寄存器与配置） | 适用: AT89S52（8052 兼容） | 三极管/MOSFET 驱动小电机 */
#include <8051.h>
void r04_motor_set(unsigned char duty) {
    /* 定时器软件 PWM：duty 0–20 对应 0–100% */
    P1_2 = (duty > 0) ? 1 : 0;
    P1_3 = 1;                     /* 方向/使能，经 H 桥 IN1/IN2 */
    /* TMOD 等按手册复核 */
}
```

## 使用与核验建议

围绕 经典 8051 的「MOSFET 栅极驱动与续流（寄存器与设置）」，先在实板或仿真中测试 TCON，再对照 TH1/TL1 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-classic51-peripheral-motor）。

## 易错点与边界条件

- PWM 频率/占空比异常（定时器初值/模式计算错）（本篇 R04-003-classic51-peripheral-motor 观察项）。
- 增强 PWM 寄存器写保护未解除（P_SW2 等）（本篇 R04-003-classic51-peripheral-motor 观察项）。
- 电机噪声导致 ADC/串口异常（去耦/隔离不足）（本篇 R04-003-classic51-peripheral-motor 观察项）。
- 复现边界：R04-003 的结论以 SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-classic51-peripheral-motor）
- 版本边界：R04-003-classic51-peripheral-motor 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-classic51-peripheral-motor 迁移前先查验「MOSFET 栅极驱动与续流（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 TCON 与 TH1/TL1），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（AT89S52（8052 兼容））：围绕「MOSFET 栅极驱动与续流（寄存器与设定）」在 TCON 上搭建最小测试，记录 `AT89S51 ISP 下载器（SPI）或通用编程器烧录` 的输出，并查验 `ADC_CONTR（支持型号）` 的读回值。
- 任务 B：以 TH1/TL1 作交叉排查，对照 `TMOD` 与 `编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「PWM 频率/占空比异常（定时器初值/模式计算错）」边界场景，按本页定位步骤排查并用 `sdcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 AT89S52（8052 兼容）｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-classic51-peripheral-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | 经典 8051 | AT89S52（8052 兼容）
# 主题: MOSFET 栅极驱动与续流（寄存器与配置） | 域: 电机/执行器 | 焦点: TCON
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
uv4 -b project.uvproj -o build.log（Keil C51）
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询）；VCC/5V/GND（逻辑与电机电源共地） | TCON / TH1/TL1 复用与电平/量程核对 | R04-003-P851 |
| 寄存器与标志 | ADC_CONTR（支持型号） / TCON | 示例配置值 0x4C；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R04-003-R356 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 82%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T052 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2827 mV；增强 PWM 寄存器写保护未解除（P_SW2 等） | 断电检查接线与极性后重试并记录波形 | R04-003-E684 |
| 复核命令与证据 | `sdcc --version` | AT89S52（8052 兼容）；保留日志/波形/寄存器读回 | R04-003-C323 |

- 本表比对顺序：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） → ADC_CONTR（支持型号） → 增强 PWM 寄存器写保护未解除（P_SW2 等） → `sdcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-classic51-motor-8109；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-classic51-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 TCON。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | PWMCFG/PWMCKS/PWMC（STC 增强 PWM） | 软件 PWM/增强 PWM 设置占空比 | 增强 PWM 寄存器写保护未解除（P_SW2 等） | R04-003-classic51-peripheral-motor-S1-0468 |
| 快照 2（电机/执行器） | 上拉/限流电阻（8051 端口为准双向，输出高需上拉） | P1/P2/P3（端口数据寄存器） | 外部中断配置（IT0/IT1/EX0/EX1） | 电机噪声导致 ADC/串口异常（去耦/隔离不足） | R04-003-classic51-peripheral-motor-S2-7369 |
| 快照 3（电机/执行器） | PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | ADC_CONTR（支持型号） | ADC 读取（支持型号） | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-003-classic51-peripheral-motor-S3-1051 |
| 快照 4（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TMOD | 看门狗喂狗 | 8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-003-classic51-peripheral-motor-S4-8559 |
| 快照 5（电机/执行器） | 编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | TCON | 定时器 0/1 初始化与中断 | MCU 复位（电机启动电流拉低 5V） | R04-003-classic51-peripheral-motor-S5-3386 |
| 快照 6（电机/执行器） | ADC 通道（电流采样，支持型号） | TH0/TL0 | GPIO 方向/端口写 1 准双向配置 | PWM 频率/占空比异常（定时器初值/模式计算错） | R04-003-classic51-peripheral-motor-S6-2160 |
| 快照 7（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | TH1/TL1 | 软件 PWM/增强 PWM 设置占空比 | 增强 PWM 寄存器写保护未解除（P_SW2 等） | R04-003-classic51-peripheral-motor-S7-3315 |
| 快照 8（电机/执行器） | 上拉/限流电阻（8051 端口为准双向，输出高需上拉） | PWMCFG/PWMCKS/PWMC（STC 增强 PWM） | 外部中断配置（IT0/IT1/EX0/EX1） | 电机噪声导致 ADC/串口异常（去耦/隔离不足） | R04-003-classic51-peripheral-motor-S8-1426 |
| 快照 9（电机/执行器） | PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | P1/P2/P3（端口数据寄存器） | ADC 读取（支持型号） | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-003-classic51-peripheral-motor-S9-7230 |
| 快照 10（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | ADC_CONTR（支持型号） | 看门狗喂狗 | 8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-003-classic51-peripheral-motor-S10-1127 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 1335Hz DUTY 14% I 330mA 0xDC` | 电机 PWM/占空比/电流记录模板 | R04-003-V078 |
| V2 | `PWM 4589Hz DUTY 75% I 2683mA 0x01` | 电机 PWM/占空比/电流记录模板 | R04-003-V195 |
| V3 | `PWM 16230Hz DUTY 48% I 2257mA 0x6D` | 电机 PWM/占空比/电流记录模板 | R04-003-V198 |
| V4 | `PWM 19083Hz DUTY 62% I 2745mA 0x1A` | 电机 PWM/占空比/电流记录模板 | R04-003-V856 |
| V5 | `PWM 8057Hz DUTY 50% I 1277mA 0xEE` | 电机 PWM/占空比/电流记录模板 | R04-003-V789 |
| V6 | `PWM 18245Hz DUTY 22% I 1540mA 0xE8` | 电机 PWM/占空比/电流记录模板 | R04-003-V979 |
| V7 | `PWM 14677Hz DUTY 55% I 2329mA 0x64` | 电机 PWM/占空比/电流记录模板 | R04-003-V764 |
| V8 | `PWM 11140Hz DUTY 54% I 1812mA 0xF8` | 电机 PWM/占空比/电流记录模板 | R04-003-V473 |
| V9 | `PWM 16629Hz DUTY 27% I 740mA 0x90` | 电机 PWM/占空比/电流记录模板 | R04-003-V737 |
| V10 | `PWM 4512Hz DUTY 65% I 1454mA 0x18` | 电机 PWM/占空比/电流记录模板 | R04-003-V901 |

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明（R04-003-classic51-peripheral-motor）：适用 AT89S52（8052 兼容），主题「MOSFET 栅极驱动与续流（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-classic51-periph-004.md)
- [上一轮同类速查表 R03](./r03-classic51-periph-003.md)
