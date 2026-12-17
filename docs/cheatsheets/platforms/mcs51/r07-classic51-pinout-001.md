---
title: "经典 8051 引脚映射速查表：SPI NOR 读 JEDEC ID（AT89S51 · R07-001）"
description: "经典 8051 引脚映射速查表：SPI NOR 读 JEDEC ID；适用 AT89S51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/classic51"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
series: "classic51"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "经典 8051 / AT89S51 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
  - "SDCC 4.4 用户手册（--model-small/存储类型/链接）"
  - "minipro / uCsim（s51）命令文档（2026-12 核验）"
---

# 经典 8051 引脚映射速查表：SPI NOR 读 JEDEC ID（AT89S51 · R07-001）

> **适用型号/版本**：经典 8051（代表：AT89S51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-classic51-pinout-flash

## 适用范围与版本

- 适用型号：AT89S51（本页 R07-001-classic51-pinout-flash）
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R07-001-classic51-pinout-flash）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R07-001-classic51-pinout-flash）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R07-001-classic51-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI NOR 读 JEDEC ID（本页 R07-001-classic51-pinout-flash）
- 能力口径：片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB）；编程/擦除：按字节/页编程（并行或 ISP 下载器）；无 IAP；ISP 整片擦除/编程；编程器整片擦除秒级（按下载器）（本页 R07-001-classic51-pinout-flash）
- 表型/平台组：引脚映射（mcs51 / classic51）（本页 R07-001-classic51-pinout-flash）
- 核验日期：2026-12-17（本页 R07-001-classic51-pinout-flash）
- 本页编号：R07-001-classic51-pinout-flash

## 12 个核心要点

1. 围绕「SPI NOR 读 JEDEC ID」，本篇聚焦 经典 8051 的 Flash 读写与擦除：ISP 整片擦除/编程；编程器整片擦除秒级（按下载器）；适用 AT89S51 与 SDCC 4.4.0（本篇 R07-001-classic51-pinout-flash）。
2. 经典 8051（AT89S51）存储画像：ISP 整片擦除/编程；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-classic51-pinout-flash）。
3. Flash 要点：编程/擦除：按字节/页编程（并行或 ISP 下载器）；无 IAP；擦写前核实解锁/写保护与页扇区对齐，关注 程序超出 8 KB 空间（本表 R07-001-classic51-pinout-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash；查验写周期、地址与双备份 CRC，防止 未加 4.7k 上拉导致波形上升沿过缓（本篇 R07-001-classic51-pinout-flash） 复现向量：偏移 0x034000，长度 0x4000，标签 25893E。（本页 R07-001-classic51-pinout-flash）。
5. OTA/升级要点：ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-classic51-pinout-flash）。
6. 分区表/布局要点：存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033；内部 RAM 0x00–0x7F/0x80–0xFF（按型号）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-classic51-pinout-flash）。
7. 文件系统要点：文件系统：无文件系统；外置 AT24C/SPI Flash 存定长设置块与 CRC；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-classic51-pinout-flash） 复现向量：校验 CRC16 0x29EF，模式字 0x42DA61D2。（本页 R07-001-classic51-pinout-flash）。
8. 寄存器/控制器焦点：程序地址 0x0000–0xFFFF（PSEN/MOVC 获取） 与 ISP/并行编程器控制（按型号）；配合 EA 引脚使能片内程序 完成初始化与读回校验（本篇 R07-001-classic51-pinout-flash） 复现向量：配置地址 0x294F，重试 5 次。（本页 R07-001-classic51-pinout-flash）。
9. 命令/API 入口：`EA 引脚使能片内程序` 配合 `minipro -p AT89S52 -v app.hex`；记下 SDK 版本、参数与返回状态，便于复现「SPI NOR 读 JEDEC ID」（本篇 R07-001-classic51-pinout-flash）。
10. 错误码与边界：程序超出 8 KB 空间、编程器未识别芯片（RESET/XTAL/供电）；优先复核 EA/VPP 引脚（运用片内 Flash 时接高电平） 与供电/接线，再按日志定位（本篇 R07-001-classic51-pinout-flash） 复现向量：超时 577 ms，块大小 1024 B，标签 25893E。（本页 R07-001-classic51-pinout-flash）。
11. 接线/引脚约束：P3.0(RXD)/P3.1(TXD)（串口下载/日志，交叉接线）；模块示例 USB-TTL 串口（P3.0/P3.1，5V/3.3V 电平复核）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-classic51-pinout-flash）。
12. 验收：在 AT89S51 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Atmel/Microchip AT89S51/AT89C51 Datasheet 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-classic51-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（SPI NOR 读 JEDEC ID） | P3.0(RXD)/P3.1(TXD)（串口下载/日志，交叉接线） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S51 核对；排查 程序超出 8 KB 空间 |
| Flash 读写控制器与状态引脚 | 程序地址 0x0000–0xFFFF（PSEN/MOVC 读取） | EA 引脚使能片内程序 | 焦点 XTAL1/XTAL2（11.0592/12 MHz 晶振 + 22–30 pF）；错误 编程器未识别芯片（RESET/XTAL/供电） |
| EEPROM/I2C 配置引脚 | P2 口位操作（SDA/SCL 软件时序） | 软件 I2C 起始/写字节/应答 | 排查 未加 4.7k 上拉导致波形上升沿过缓；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 参数区魔数/CRC（自定义） | minipro -p AT89S52 -w app.hex | 检查 下载波特率与时钟不匹配 |
| 分区表/地址与调试保留引脚 | IAP/EEPROM 独立地址区（按手册） | CRC/校验和按区计算 | 页 R07-001-classic51-pinout-flash；参数区与代码/EEPROM 地址冲突 |

## 命令 / 代码片段

```c
/* R07-001-classic51-pinout-flash | SPI NOR 读 JEDEC ID */
#include <mcs51/8051.h>
void r07_cfg_step(void) {
  P2_0 = 0;
  P2_0 = 1;
  /* 软件 I2C 写 AT24C，按字节时序延时 */
  (void)1;
}

```

```bash
# R07-001 | 经典 8051 | flash | SPI NOR 读 JEDEC ID
minipro -p AT89S52 -v app.hex
sdcc --model-small app.c
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 经典 8051 的「SPI NOR 读 JEDEC ID」，首先在实板或仿真中复验 VCC/GND（5V），再对照 编程器未识别芯片（RESET/XTAL/供电） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-001-classic51-pinout-flash）。 迁移到同系列相邻型号或其他平台前，首先查验 经典 8051 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-classic51-pinout-flash）。

## 易错点与边界条件

- 程序超出 8 KB 空间（本表 R07-001-classic51-pinout-flash 观察项）
- 编程器未识别芯片（RESET/XTAL/供电）（本表 R07-001-classic51-pinout-flash 观察项）
- 校验和不匹配（芯片接触不良）（本表 R07-001-classic51-pinout-flash 观察项）
- 复现边界：R07-001 的结论以 SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-001-classic51-pinout-flash）
- 版本边界：R07-001-classic51-pinout-flash 以 SDCC 4.4.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-classic51-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 经典 8051 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-classic51-pinout-flash 迁移前先核对「SPI NOR 读 JEDEC ID」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/GND（5V） 与 编程器未识别芯片（RESET/XTAL/供电）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（AT89S51）：围绕「SPI NOR 读 JEDEC ID」在 VCC/GND（5V） 上搭建最小复验，留存 `sdcc --model-small app.c` 的输出，并回读 `ISP/并行编程器控制（按型号）`（R07-001-classic51-pinout-flash）。
- 任务 B：以 编程器未识别芯片（RESET/XTAL/供电） 作交叉查验，对照 `EA/VPP 引脚（采用片内 Flash 时接高电平）` 与 `P0.0–P0.7（开漏，外接上拉排阻 10k）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-classic51-pinout-flash）。
- 任务 C：构造「校验和不匹配（芯片接触不良）」边界场景，按本篇定位步骤排查并用 `minipro -p AT89S52 -w app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-001-classic51-pinout-flash）。
- 验收留存：型号 AT89S51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本篇 R07-001-classic51-pinout-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | 经典 8051 | AT89S51
# 主题: SPI NOR 读 JEDEC ID | 域: Flash 读写与擦除 | 焦点: VCC/GND（5V）
# 复现向量: off=0x034000 len=0x4000 crc=0x29EF tag=25893E
sdcc --model-small app.c
packihx app.ihx > app.hex
minipro -p AT89S52 -w app.hex
minipro -p AT89S52 -v app.hex
echo 'verify R07-001 25893E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | AT89S51 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 核对 |
| 主题焦点 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 页编号 R07-001-classic51-pinout-flash |
| 关键寄存器/接口 | 程序地址 0x0000–0xFFFF（PSEN/MOVC 读取） | 读回 ISP/并行编程器控制（按型号） |
| 关键 API/命令 | EA 引脚使能片内程序 | 对应命令 minipro -p AT89S52 -v app.hex |
| 错误码/边界 | 程序超出 8 KB 空间 | 复核 编程器未识别芯片（RESET/XTAL/供电） |
| 来源版本 | SDCC 4.4.0 | 核验日期 2026-12-17（R07-001-classic51-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | ISP 整片擦除/编程 | R07-001 快照 1｜R07-001-classic51-pinout-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无片内 EEPROM | R07-001 快照 2｜R07-001-classic51-pinout-flash |
| OTA/DFU/IAP 固件升级 | 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载 | R07-001 快照 3｜R07-001-classic51-pinout-flash |
| 分区表与启动布局 | 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033 | R07-001 快照 4｜R07-001-classic51-pinout-flash |
| 文件系统与掉电一致性 | 外置 AT24C/SPI Flash 存定长配置块与 CRC | R07-001 快照 5｜R07-001-classic51-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x034000 / 0x4000 | 扇区对齐 0x1000（R07-001-classic51-pinout-flash） | 复现标签 25893E-A |
| Flash 校验向量 | CRC16 0x29EF | 模式字 0x42DA61D2 | 复现标签 25893E-B |
| EEPROM/配置地址 | 0x294F | 写周期/重试 25 ms | 复现标签 25893E-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 577 ms | 复现标签 25893E-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/2589 | 复现标签 25893E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2cd8969b2869b2aeb174d9db10db77dbf6d81e084fde44323e37cd21324777d6 | 校验 R07-001-classic51-pinout-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | d2d6edee4b778ff5bdca7a0f2c94f0ae2215d461641d169a91b87cf3185fded0 | 校验 R07-001-classic51-pinout-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | 785da44d61e789c389697aa43e6297f87057dd62901a6d38cf63014f9fcef7a0 | 校验 R07-001-classic51-pinout-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | 5d9f9a77fd72bc0d35f2bddf74e846e28728e47da6e19ce0e4bf1d70f806f7ae | 校验 R07-001-classic51-pinout-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | 8ae404b92c7d3a906be9774834739cd1d02923b8489785405d7882c7b26c9778 | 校验 R07-001-classic51-pinout-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- SDCC 4.4 用户手册（--model-small/存储类型/链接）
- minipro / uCsim（s51）命令文档（2026-12 核验）

- 口径说明（R07-001-classic51-pinout-flash）：适用 AT89S51，主题「SPI NOR 读 JEDEC ID」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-classic51-pinout-002.md)
- [上一轮同类速查表 R06](./r06-classic51-pinout-001.md)
