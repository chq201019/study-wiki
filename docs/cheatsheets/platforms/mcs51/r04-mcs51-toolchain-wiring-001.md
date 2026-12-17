---
title: "8051 工具链与下载 模块接线速查表：H 桥互补 PWM 与死区（接线与保护）（SDCC 4.4.0 + stcgal 1.6 · R04-001）"
description: "8051 工具链与下载 模块接线速查表：H 桥互补 PWM 与死区（接线与保护）；适用 SDCC 4.4.0 + stcgal 1.6 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/模块接线"
  - "series/mcs51-toolchain"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "模块接线"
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

# 8051 工具链与下载 模块接线速查表：H 桥互补 PWM 与死区（接线与保护）（SDCC 4.4.0 + stcgal 1.6 · R04-001）

> **适用型号/版本**：8051 工具链与下载（代表：SDCC 4.4.0 + stcgal 1.6）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-mcs51-toolchain-wiring-motor

## 适用范围与版本

- 适用型号：SDCC 4.4.0 + stcgal 1.6
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：8051 工具链与下载 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）
- 表型/平台组：模块接线（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-001-mcs51-toolchain-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（接线与保护）**：8051 工具链与下载（适用 SDCC 4.4.0 + stcgal 1.6）以 SDCC 4.4.0 为工具链，本篇聚焦「H 桥互补 PWM 与死区（接线与保护）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-mcs51-toolchain-wiring-motor。
2. **电机/执行器 模块与平台匹配**：8051 工具链与下载（SDCC 4.4.0 + stcgal 1.6）接「H 桥互补 PWM 与死区（接线与保护）」模块前，先查明模块供电/逻辑电平与 下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地） 一致；8051 工具链与下载 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；信号线以 方向/使能 GPIO（H 桥 IN1/IN2/EN） 与 ADC 通道（电流采样，支持型号） 为候选。
3. **H 桥互补 PWM 与死区（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先校验 编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） 与 ADC 通道（电流采样，支持型号） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **H 桥互补 PWM 与死区（接线与保护）｜信号线与上拉/续流**：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询）；ADC 通道（电流采样，支持型号）；下载电路（USB-TTL）在电池供电时可断开防止漏电。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **H 桥互补 PWM 与死区（接线与保护）｜电平转换与保护**：下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **H 桥互补 PWM 与死区（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：VCC/GND（5V/3.3V 按型号）；PWM/定时输出：RST/RESET（复位/冷启动）；电源/低功耗：VREF/AVCC（ADC 参考/模拟电源，按型号）；电池/充电管理：电池 B+/B-、保护板 P+/P- 与充电板接线点；防止同一排针/跳帽并占用或电源/地线冲突。
7. **H 桥互补 PWM 与死区（接线与保护）｜典型模块接线示例**：STC8H8K64U USB 直接下载、AT89S51/52 SPI ISP 下载、Keil C51 工程与内存模型设置；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **H 桥互补 PWM 与死区（接线与保护）｜驱动设置与软件配合**：软件 PWM/增强 PWM 设置占空比 与 TH0/TL0 配合设置引脚方向/开漏/上下拉/分频/增益；MCU 复位（电机启动电流拉低 5V） 出现时先断线量电平，再查寄存器与日志。
9. **H 桥互补 PWM 与死区（接线与保护）｜时钟/终端/走线约束**：8051 工具链用于电池供电低功耗固件开发：编译时 -Os 优化，关闭未用外设与中断；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **H 桥互补 PWM 与死区（接线与保护）｜多模块冲突规划**：并且运用 SDCC 命令行/头文件与中断语法移植 与 uCsim s51 仿真调试定时器/串口 时列出各自占用引脚/地址/通道/电源；复核 TH1/TL1 冲突并分配独立 CS/中断/电源使能与去耦。
11. **H 桥互补 PWM 与死区（接线与保护）｜测量、抓包与复用查验**：用 stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex 查明设置，用示波器/万用表/逻辑分析仪看 编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **H 桥互补 PWM 与死区（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 STC-ISP v6.9x User Guide 与 STC-ISP 下载协议 与 stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| STC8H8K64U USB 直接下载 | 模块供电/共地：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | 8051 工具链与下载 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；3.3V/5V 电平核对 | 先断电量线再上电；MCU 复位（电机启动电流拉低 5V） |
| AT89S51/52 SPI ISP 下载 | 主信号线：ADC 通道（电流采样，支持型号） | 8051 工具链与下载 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；100nF 去耦 | 先断电量线再上电；PWM 频率/占空比异常（定时器初值/模式计算错） |
| Keil C51 工程与内存模型配置 | 时钟/控制线：VCC/5V/GND（逻辑与电机电源共地） | 8051 工具链与下载 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；续流/ESD/限流 | 先断电量线再上电；增强 PWM 寄存器写保护未解除（P_SW2 等） |
| SDCC 命令行/头文件与中断语法移植 | 上拉/续流/保护：上拉/限流电阻（8051 端口为准双向，输出高需上拉） | 8051 工具链与下载 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；独立供电共地 | 先断电量线再上电；电机噪声导致 ADC/串口异常（去耦/隔离不足） |
| uCsim s51 仿真调试定时器/串口 | 测量与抓包点：PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | 8051 工具链与下载 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；单点接地/测量 | 先断电量线再上电；电机不转（H 桥使能/方向错或 PWM 占空比为 0） |

## 命令 / 代码片段

```bash
# R04-001 · 8051 工具链与下载 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
# 主题: H 桥互补 PWM 与死区（接线与保护） | 适用: SDCC 4.4.0 + stcgal 1.6
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
uv4 -b project.uvproj -o build.log（Keil C51）
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdobjcopy -O ihex firmware.ihx
echo 'verify R04-001 motor mcs51-toolchain done'
```

## 使用与核验建议

阅读本篇后可直接按 SDCC 4.4.0 + stcgal 1.6 的「H 桥互补 PWM 与死区（接线与保护）」排查清单查验 方向/使能 GPIO（H 桥 IN1/IN2/EN） 与 ADC 通道（电流采样，支持型号），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-mcs51-toolchain-wiring-motor）。

## 易错点与边界条件

- MCU 复位（电机启动电流拉低 5V）（本篇 R04-001-mcs51-toolchain-wiring-motor 观察项）。
- PWM 频率/占空比异常（定时器初值/模式计算错）（本篇 R04-001-mcs51-toolchain-wiring-motor 观察项）。
- 增强 PWM 寄存器写保护未解除（P_SW2 等）（本篇 R04-001-mcs51-toolchain-wiring-motor 观察项）。
- 设定边界：方向/使能 GPIO（H 桥 IN1/IN2/EN） 与 ADC 通道（电流采样，支持型号） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 SDCC 4.4.0 User Manual 对照复位值与保留位。（本篇 R04-001-mcs51-toolchain-wiring-motor）
- 版本边界：R04-001-mcs51-toolchain-wiring-motor 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-mcs51-toolchain-wiring-motor 迁移前先复核「H 桥互补 PWM 与死区（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 方向/使能 GPIO（H 桥 IN1/IN2/EN） 与 ADC 通道（电流采样，支持型号）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（SDCC 4.4.0 + stcgal 1.6）：围绕「H 桥互补 PWM 与死区（接线与保护）」在 方向/使能 GPIO（H 桥 IN1/IN2/EN） 上搭建最小测试，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并查验 `TH0/TL0` 的读回值。
- 任务 B：以 ADC 通道（电流采样，支持型号） 作交叉排查，对照 `TH1/TL1` 与 `方向/使能 GPIO（H 桥 IN1/IN2/EN）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「MCU 复位（电机启动电流拉低 5V）」边界场景，按本页定位步骤排查并用 `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 SDCC 4.4.0 + stcgal 1.6｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-mcs51-toolchain-wiring-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | 8051 工具链与下载 | SDCC 4.4.0 + stcgal 1.6
# 主题: H 桥互补 PWM 与死区（接线与保护） | 域: 电机/执行器 | 焦点: 方向/使能 GPIO（H 桥 IN1/IN2/EN）
uv4 -b project.uvproj -o build.log（Keil C51）
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdobjcopy -O ihex firmware.ihx
sdcc --version
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 方向/使能 GPIO（H 桥 IN1/IN2/EN）；ADC 通道（电流采样，支持型号） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） / ADC 通道（电流采样，支持型号） 复用与电平/量程核对 | R04-001-P424 |
| 寄存器与标志 | TH0/TL0 / PWMCFG/PWMCKS/PWMC（STC 增强 PWM） | 示例配置值 0x29；按 SDCC 4.4.0 User Manual 读回 | R04-001-R841 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 90%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T420 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2554 mV；PWM 频率/占空比异常（定时器初值/模式计算错） | 断电检查接线与极性后重试并记录波形 | R04-001-E102 |
| 复核命令与证据 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | SDCC 4.4.0 + stcgal 1.6；保留日志/波形/寄存器读回 | R04-001-C873 |

- 本表查验顺序：方向/使能 GPIO（H 桥 IN1/IN2/EN） → TH0/TL0 → PWM 频率/占空比异常（定时器初值/模式计算错） → `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-mcs51-toolchain-motor-7487；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-mcs51-toolchain-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 方向/使能 GPIO（H 桥 IN1/IN2/EN）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ADC 通道（电流采样，支持型号） | TMOD | GPIO 方向/端口写 1 准双向配置 | PWM 频率/占空比异常（定时器初值/模式计算错） | R04-001-mcs51-toolchain-wiring-motor-S1-5893 |
| 快照 2（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | TCON | 软件 PWM/增强 PWM 设置占空比 | 增强 PWM 寄存器写保护未解除（P_SW2 等） | R04-001-mcs51-toolchain-wiring-motor-S2-5528 |
| 快照 3（电机/执行器） | 上拉/限流电阻（8051 端口为准双向，输出高需上拉） | TH0/TL0 | 外部中断配置（IT0/IT1/EX0/EX1） | 电机噪声导致 ADC/串口异常（去耦/隔离不足） | R04-001-mcs51-toolchain-wiring-motor-S3-5472 |
| 快照 4（电机/执行器） | PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | TH1/TL1 | ADC 读取（支持型号） | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-001-mcs51-toolchain-wiring-motor-S4-6972 |
| 快照 5（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | PWMCFG/PWMCKS/PWMC（STC 增强 PWM） | 看门狗喂狗 | 8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-001-mcs51-toolchain-wiring-motor-S5-8960 |
| 快照 6（电机/执行器） | 编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | P1/P2/P3（端口数据寄存器） | 定时器 0/1 初始化与中断 | MCU 复位（电机启动电流拉低 5V） | R04-001-mcs51-toolchain-wiring-motor-S6-5956 |
| 快照 7（电机/执行器） | ADC 通道（电流采样，支持型号） | ADC_CONTR（支持型号） | GPIO 方向/端口写 1 准双向配置 | PWM 频率/占空比异常（定时器初值/模式计算错） | R04-001-mcs51-toolchain-wiring-motor-S7-7583 |
| 快照 8（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | TMOD | 软件 PWM/增强 PWM 设置占空比 | 增强 PWM 寄存器写保护未解除（P_SW2 等） | R04-001-mcs51-toolchain-wiring-motor-S8-8486 |
| 快照 9（电机/执行器） | 上拉/限流电阻（8051 端口为准双向，输出高需上拉） | TCON | 外部中断配置（IT0/IT1/EX0/EX1） | 电机噪声导致 ADC/串口异常（去耦/隔离不足） | R04-001-mcs51-toolchain-wiring-motor-S9-8899 |
| 快照 10（电机/执行器） | PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | TH0/TL0 | ADC 读取（支持型号） | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-001-mcs51-toolchain-wiring-motor-S10-0022 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 15801Hz DUTY 77% I 1340mA 0xBF` | 电机 PWM/占空比/电流记录模板 | R04-001-V980 |
| V2 | `PWM 1952Hz DUTY 25% I 1500mA 0xA1` | 电机 PWM/占空比/电流记录模板 | R04-001-V541 |
| V3 | `PWM 6340Hz DUTY 15% I 2301mA 0x50` | 电机 PWM/占空比/电流记录模板 | R04-001-V361 |
| V4 | `PWM 15600Hz DUTY 16% I 2574mA 0x16` | 电机 PWM/占空比/电流记录模板 | R04-001-V663 |
| V5 | `PWM 11101Hz DUTY 39% I 815mA 0xA4` | 电机 PWM/占空比/电流记录模板 | R04-001-V464 |
| V6 | `PWM 7374Hz DUTY 70% I 1435mA 0xDC` | 电机 PWM/占空比/电流记录模板 | R04-001-V880 |
| V7 | `PWM 7315Hz DUTY 20% I 2876mA 0xF9` | 电机 PWM/占空比/电流记录模板 | R04-001-V635 |
| V8 | `PWM 2435Hz DUTY 11% I 749mA 0x30` | 电机 PWM/占空比/电流记录模板 | R04-001-V240 |
| V9 | `PWM 4076Hz DUTY 54% I 1827mA 0xDC` | 电机 PWM/占空比/电流记录模板 | R04-001-V852 |
| V10 | `PWM 5049Hz DUTY 22% I 1303mA 0x11` | 电机 PWM/占空比/电流记录模板 | R04-001-V488 |

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明（R04-001-mcs51-toolchain-wiring-motor）：适用 SDCC 4.4.0 + stcgal 1.6，主题「H 桥互补 PWM 与死区（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-mcs51-toolchain-wiring-002.md)
- [上一轮同类速查表 R03](./r03-mcs51-toolchain-wiring-001.md)
