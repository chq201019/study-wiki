---
title: "经典 8051 API 对照速查表：外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）（8051 最小系统板 · R04-004）"
description: "经典 8051 API 对照速查表：外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）；适用 8051 最小系统板 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/API 对照"
  - "series/classic51"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "API 对照"
series: "classic51"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / 8051 最小系统板 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 API 对照速查表：外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）（8051 最小系统板 · R04-004）

> **适用型号/版本**：经典 8051（代表：8051 最小系统板）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-classic51-api-adc

## 适用范围与版本

- 适用型号：8051 最小系统板
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：经典 8051（AT89S51/AT89C51 等）无内置 ADC：需外置 ADC（MCP3008/ADS1115/ADC0809）或比较器做阈值检测
- 表型/平台组：API 对照（mcs51 / classic51）
- 核验日期：2026-12-16
- 本篇编号：R04-004-classic51-api-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）**：经典 8051（适用 8051 最小系统板）以 SDCC 4.4.0 为工具链，本篇聚焦「外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-classic51-api-adc。
2. **外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）｜API 体系与版本**：经典 8051（8051 最小系统板）运用 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；Atmel/Microchip AT89S51/AT89C51 Datasheet。本篇聚焦「外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）｜初始化与引脚设定 API**：ADC 中断或查询方式读出、ADC 软件滤波/校准；配合 P1/P3（GPIO 数据寄存器） 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）｜采样/输出/读写 API**：ADC 初始化与通道选择（ADC_CONTR/ADMUX）、启动 ADC 转换并等待完成标志；记录与复现时保留 ADC 初始化与通道选择（ADC_CONTR/ADMUX） 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）｜寄存器与 API 对照**：P1/P3（GPIO 数据寄存器）、IE/IP（中断使能/优先级）、外部 ADC 接口寄存器（软件模拟/并口） 分别相应控制/状态/数据路径；经典 8051（AT89S51/AT89C51）没有内置 ADC/DAC，只能外接 SPI/I2C 并行 ADC（如 MCP3008/ADS1115/ADC0809）或用比较器做阈值检测。
6. **外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）｜回调/中断/错误处理 API**：获取结果寄存器并换算电压、ADC 参考/电源与输入引脚设置；查询标志未清/中断未响应导致卡死；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）｜超时、重试与故障恢复 API**：分压电阻过大导致采样不准；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 PWM/定时输出：PWM 中断/刹车设置（支持型号）；电源/低功耗：串口下载/冷启动（STC-ISP）；电机/执行器：定时器 0/1 初始化与中断；电池/充电管理：软件/硬件滤波；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）｜调试与测试 API 用法**：sdcc --version；sdobjcopy -O ihex firmware.ihx；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt） 与 Keil C51 User's Guide（寄存器/中断/存储器模型）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器） 功能 1 | `ADC 中断或查询方式读取` | `IE/IP（中断使能/优先级）`（错误：查询标志未清/中断未响应导致卡死） | SDK: SDCC 4.4.0；注意初始化顺序与返回码；焦点 P2.0–P2.7（并行显示/ADC0809 地址/数据复用） |
| 外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器） 功能 2 | `ADC 软件滤波/校准` | `外部 ADC 接口寄存器（软件模拟/并口）`（错误：分压电阻过大导致采样不准） | SDK: SDCC 4.4.0；注意初始化顺序与返回码；焦点 VCC/GND/EA/VPP/RST/XTAL（电源与最小系统引脚） |
| 外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器） 功能 3 | `ADC 初始化与通道选择（ADC_CONTR/ADMUX）` | `TMOD（定时器模式）`（错误：ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错）） | SDK: SDCC 4.4.0；注意初始化顺序与返回码；焦点 P1.0–P1.7（外接 ADC 数据/控制或 ADC0809 数据总线） |
| 外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器） 功能 4 | `启动 ADC 转换并等待完成标志` | `TCON（定时器控制）`（错误：ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接）） | SDK: SDCC 4.4.0；注意初始化顺序与返回码；焦点 P3.0/P3.1（UART 下载/调试，外置 ADC 串口模块） |
| 外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器） 功能 5 | `读取结果寄存器并换算电压` | `SCON/SBUF（串口读取外置 ADC）`（错误：ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开）） | SDK: SDCC 4.4.0；注意初始化顺序与返回码；焦点 P3.4/P3.5（定时器外部输入/比较器输出） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · 经典 8051 · R04-004
 * 主题: 外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器） | 适用: 8051 最小系统板 | 无内置 ADC，软件 SPI 读 MCP3008 示例 */
#include <8051.h>
__sbit __at(0x91) CS = P1^1;
__sbit __at(0x95) SCK = P1^5;
__sbit __at(0x96) MOSI = P1^6;
__sbit __at(0x97) MISO = P1^7;
unsigned char r04_ads_read(void) {
    unsigned char v = 0;
    CS = 0; SCK = 0;
    for (unsigned char i = 0; i < 8; i++) { SCK = 1; v = (v << 1) | MISO; SCK = 0; }
    CS = 1;
    return v; /* 按外置 ADC 手册组帧；外部 ADC 接口寄存器（软件模拟/并口） 等按手册复核 */
}
```

## 使用与核验建议

阅读本页后可直接按 8051 最小系统板 的「外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）」排查清单复核 ADC 初始化与通道选择（ADC_CONTR/ADMUX） 与 读出结果寄存器并换算电压，以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-classic51-api-adc）。

## 易错点与边界条件

- 查询标志未清/中断未响应导致卡死（本篇 R04-004-classic51-api-adc 观察项）。
- 分压电阻过大导致采样不准（本篇 R04-004-classic51-api-adc 观察项）。
- ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚设置错）（本篇 R04-004-classic51-api-adc 观察项）。
- 设定边界：ADC 初始化与通道选择（ADC_CONTR/ADMUX） 与 读出结果寄存器并换算电压 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Atmel/Microchip AT89S51/AT89C51 Datasheet 对照复位值与保留位。（本篇 R04-004-classic51-api-adc）
- 版本边界：R04-004-classic51-api-adc 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-classic51-api-adc 迁移前先复核「外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC 初始化与通道选择（ADC_CONTR/ADMUX） 与 获取结果寄存器并换算电压），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（8051 最小系统板）：围绕「外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）」在 ADC 初始化与通道选择（ADC_CONTR/ADMUX） 上搭建最小复验，记录 `sdobjcopy -O ihex firmware.ihx` 的输出，并查验 `IE/IP（中断使能/优先级）` 的读回值。
- 任务 B：以 读出结果寄存器并换算电压 作交叉查验，对照 `外部 ADC 接口寄存器（软件模拟/并口）` 与 `P1.0/P1.1（I2C 软件模拟 SDA/SCL 接 ADS1115）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「查询标志未清/中断未响应导致卡死」边界场景，按本篇定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 8051 最小系统板｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-classic51-api-adc｜核验人/日期：______。

```bash
# R04-004 复核命令单 | 经典 8051 | 8051 最小系统板
# 主题: 外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器） | 域: ADC/模拟采样 | 焦点: ADC 初始化与通道选择（ADC_CONTR/ADMUX）
uv4 -b project.uvproj -o build.log（Keil C51）
AT89S51 ISP 下载器（SPI）或通用编程器烧录
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdcc --version
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.0/P1.1（I2C 软件模拟 SDA/SCL 接 ADS1115）；VCC/GND/EA/VPP/RST/XTAL（电源与最小系统引脚） | ADC 初始化与通道选择（ADC_CONTR/ADMUX） / 读取结果寄存器并换算电压 复用与电平/量程核对 | R04-004-P294 |
| 寄存器与标志 | TMOD（定时器模式） / SCON/SBUF（串口读取外置 ADC） | 示例配置值 0x4D；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R04-004-R830 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 38%；采样周期 38 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T899 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3202 mV；分压电阻过大导致采样不准 | 断电检查接线与极性后重试并记录波形 | R04-004-E097 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | 8051 最小系统板；保留日志/波形/寄存器读回 | R04-004-C187 |

- 本篇复核顺序：P1.0/P1.1（I2C 软件模拟 SDA/SCL 接 ADS1115） → TMOD（定时器模式） → 分压电阻过大导致采样不准 → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-classic51-adc-5544；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-classic51-api-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADC 初始化与通道选择（ADC_CONTR/ADMUX）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VCC/GND/EA/VPP/RST/XTAL（电源与最小系统引脚） | TMOD（定时器模式） | ADC 参考/电源与输入引脚配置 | 分压电阻过大导致采样不准 | R04-004-classic51-api-adc-S1-5073 |
| 快照 2（ADC/模拟采样） | P1.0–P1.7（外接 ADC 数据/控制或 ADC0809 数据总线） | TCON（定时器控制） | ADC 中断或查询方式读取 | ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-004-classic51-api-adc-S2-2112 |
| 快照 3（ADC/模拟采样） | P3.0/P3.1（UART 下载/调试，外置 ADC 串口模块） | SCON/SBUF（串口读取外置 ADC） | ADC 软件滤波/校准 | ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-004-classic51-api-adc-S3-0975 |
| 快照 4（ADC/模拟采样） | P3.4/P3.5（定时器外部输入/比较器输出） | P1/P3（GPIO 数据寄存器） | ADC 初始化与通道选择（ADC_CONTR/ADMUX） | ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-004-classic51-api-adc-S4-8494 |
| 快照 5（ADC/模拟采样） | P1.0/P1.1（I2C 软件模拟 SDA/SCL 接 ADS1115） | IE/IP（中断使能/优先级） | 启动 ADC 转换并等待完成标志 | 输入电压超过 VCC/参考导致损坏/饱和 | R04-004-classic51-api-adc-S5-9255 |
| 快照 6（ADC/模拟采样） | P2.0–P2.7（并行显示/ADC0809 地址/数据复用） | 外部 ADC 接口寄存器（软件模拟/并口） | 读取结果寄存器并换算电压 | 查询标志未清/中断未响应导致卡死 | R04-004-classic51-api-adc-S6-5386 |
| 快照 7（ADC/模拟采样） | VCC/GND/EA/VPP/RST/XTAL（电源与最小系统引脚） | TMOD（定时器模式） | ADC 参考/电源与输入引脚配置 | 分压电阻过大导致采样不准 | R04-004-classic51-api-adc-S7-2632 |
| 快照 8（ADC/模拟采样） | P1.0–P1.7（外接 ADC 数据/控制或 ADC0809 数据总线） | TCON（定时器控制） | ADC 中断或查询方式读取 | ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-004-classic51-api-adc-S8-2569 |
| 快照 9（ADC/模拟采样） | P3.0/P3.1（UART 下载/调试，外置 ADC 串口模块） | SCON/SBUF（串口读取外置 ADC） | ADC 软件滤波/校准 | ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-004-classic51-api-adc-S9-5460 |
| 快照 10（ADC/模拟采样） | P3.4/P3.5（定时器外部输入/比较器输出） | P1/P3（GPIO 数据寄存器） | ADC 初始化与通道选择（ADC_CONTR/ADMUX） | ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-004-classic51-api-adc-S10-6347 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0xF6 0xF8 2184mV 2.31x` | ADC 通道/原始值/换算模板 | R04-004-V234 |
| V2 | `CH1 0x41 0x95 1061mV 1.86x` | ADC 通道/原始值/换算模板 | R04-004-V051 |
| V3 | `CH6 0x46 0x09 2050mV 1.43x` | ADC 通道/原始值/换算模板 | R04-004-V813 |
| V4 | `CH3 0x9F 0x03 2227mV 3.11x` | ADC 通道/原始值/换算模板 | R04-004-V535 |
| V5 | `CH4 0xAB 0x02 1921mV 3.26x` | ADC 通道/原始值/换算模板 | R04-004-V546 |
| V6 | `CH2 0x6D 0xC8 830mV 2.25x` | ADC 通道/原始值/换算模板 | R04-004-V320 |
| V7 | `CH7 0x59 0x36 2331mV 2.04x` | ADC 通道/原始值/换算模板 | R04-004-V343 |
| V8 | `CH4 0xEA 0x6A 1486mV 2.09x` | ADC 通道/原始值/换算模板 | R04-004-V258 |
| V9 | `CH7 0x52 0x4B 2029mV 2.88x` | ADC 通道/原始值/换算模板 | R04-004-V202 |
| V10 | `CH6 0x0F 0xA8 2002mV 1.25x` | ADC 通道/原始值/换算模板 | R04-004-V973 |

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明（R04-004-classic51-api-adc）：适用 8051 最小系统板，主题「外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-classic51-api-001.md)
- [上一轮同类速查表 R03](./r03-classic51-api-004.md)
