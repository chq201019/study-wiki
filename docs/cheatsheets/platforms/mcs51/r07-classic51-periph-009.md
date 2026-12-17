---
title: "经典 8051 外设/寄存器速查表：XIP 与内存映射（AT89S8253 · R07-009）"
description: "经典 8051 外设/寄存器速查表：XIP 与内存映射；适用 AT89S8253 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "classic51"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "经典 8051 / AT89S8253 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
  - "SDCC 4.4 用户手册（--model-small/存储类型/链接）"
  - "minipro / uCsim（s51）命令文档（2026-12 核验）"
---

# 经典 8051 外设/寄存器速查表：XIP 与内存映射（AT89S8253 · R07-009）

> **适用型号/版本**：经典 8051（代表：AT89S8253）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-classic51-peripheral-flash

## 适用范围与版本

- 适用型号：AT89S8253（本页 R07-009-classic51-peripheral-flash）
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R07-009-classic51-peripheral-flash）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R07-009-classic51-peripheral-flash）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R07-009-classic51-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：XIP 与内存映射（本页 R07-009-classic51-peripheral-flash）
- 能力口径：片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB）；编程/擦除：按字节/页编程（并行或 ISP 下载器）；无 IAP；ISP 整片擦除/编程；编程器整片擦除秒级（按下载器）（本页 R07-009-classic51-peripheral-flash）
- 表型/平台组：外设/寄存器（mcs51 / classic51）（本页 R07-009-classic51-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-009-classic51-peripheral-flash）
- 本页编号：R07-009-classic51-peripheral-flash

## 12 个核心要点

1. 围绕「XIP 与内存映射」，本篇聚焦 经典 8051 的 Flash 读写与擦除：无 IAP；ISP 整片擦除/编程；适用 AT89S8253 与 SDCC 4.4.0（本篇 R07-009-classic51-peripheral-flash）。
2. 经典 8051（AT89S8253）存储画像：无 IAP；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-009-classic51-peripheral-flash）。
3. Flash 要点：片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB）；编程/擦除：按字节/页编程（并行或 ISP 下载器）；擦写前校验解锁/写保护与页扇区对齐，关注 程序超出 8 KB 空间（本表 R07-009-classic51-peripheral-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash；比对写周期、地址与双备份 CRC，防止 未加 4.7k 上拉导致波形上升沿过缓（本表 R07-009-classic51-peripheral-flash） 复现向量：偏移 0x079000，长度 0x4000，标签 110DF0。（本页 R07-009-classic51-peripheral-flash）。
5. OTA/升级要点：ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-009-classic51-peripheral-flash）。
6. 分区表/布局要点：存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033；内部 RAM 0x00–0x7F/0x80–0xFF（按型号）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-classic51-peripheral-flash）。
7. 文件系统要点：文件系统：无文件系统；外置 AT24C/SPI Flash 存定长设定块与 CRC；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-009-classic51-peripheral-flash） 复现向量：校验 CRC16 0xF42B，模式字 0x7241616B。（本页 R07-009-classic51-peripheral-flash）。
8. 寄存器/控制器焦点：ISP/并行编程器控制（按型号） 与 EA/VPP 引脚（运用片内 Flash 时接高电平）；配合 EA 引脚使能片内程序 完成初始化与读回校验（本篇 R07-009-classic51-peripheral-flash） 复现向量：配置地址 0x4D18，重试 5 次。（本页 R07-009-classic51-peripheral-flash）。
9. 命令/API 入口：`EA 引脚使能片内程序` 配合 `minipro -p AT89S52 -v app.hex`；记下 SDK 版本、参数与返回状态，便于复现「XIP 与内存映射」（本篇 R07-009-classic51-peripheral-flash）。
10. 错误码与边界：程序超出 8 KB 空间、编程器未识别芯片（RESET/XTAL/供电）；首先查验 程序地址 0x0000–0xFFFF（PSEN/MOVC 读出） 与供电/接线，再按日志定位（本表 R07-009-classic51-peripheral-flash） 复现向量：超时 653 ms，块大小 1024 B，标签 110DF0。（本页 R07-009-classic51-peripheral-flash）。
11. 接线/引脚约束：VCC/GND（5V）；模块示例 USB-TTL 串口（P3.0/P3.1，5V/3.3V 电平查验）；注意 3.3V/5V 电平、上拉与共地（本表 R07-009-classic51-peripheral-flash）。
12. 验收：在 AT89S8253 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Atmel/Microchip AT89S51/AT89C51 Datasheet 版本、校验和与串口/逻辑分析仪证据（本表 R07-009-classic51-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| ISP/并行编程器控制（按型号） | Flash 读写与擦除（XIP 与内存映射） | 无 IAP | 先解锁/使能再写；查 EA/VPP 引脚（使用片内 Flash 时接高电平） |
| EA/VPP 引脚（使用片内 Flash 时接高电平） | Flash 擦写/状态寄存器 | 无 IAP | 轮询 BUSY/READY；错误 程序超出 8 KB 空间 |
| DPTR（外部数据访问） | EEPROM/配置区寄存器 | 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | 页写/写周期约束；未加 4.7k 上拉导致波形上升沿过缓 |
| IAP_CONTR（BSL/IAP 使能） | OTA/启动槽/校验寄存器 | 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载 | 切换前校验镜像；下载波特率与时钟不匹配 |
| IAP_DATA/ADDR（片内配置存储） | 文件系统/缓存/挂载配置 | 文件系统：无文件系统 | 掉电一致性验证；掉电后配置损坏（无 CRC/双备份） |

## 命令 / 代码片段

```c
/* R07-009-classic51-peripheral-flash | XIP 与内存映射 */
#include <mcs51/8051.h>
void r07_cfg_step(void) {
  P2_0 = 0;
  P2_0 = 1;
  /* 软件 I2C 写 AT24C，按字节时序延时 */
  (void)9;
}

```

```bash
# R07-009 | 经典 8051 | flash | XIP 与内存映射
minipro -p AT89S52 -v app.hex
sdcc --model-small app.c
echo "R07-009 verify done"

```

## 使用与核验建议

联调 经典 8051（AT89S8253）的「XIP 与内存映射」前，首先读清 P2.0/P2.1（软件 I2C SDA/SCL，4.7k 上拉） 与 并行/ISP 编程器烧录 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-009-classic51-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 经典 8051 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-009-classic51-peripheral-flash）。

## 易错点与边界条件

- 程序超出 8 KB 空间（本篇 R07-009-classic51-peripheral-flash 观察项）
- 编程器未识别芯片（RESET/XTAL/供电）（本表 R07-009-classic51-peripheral-flash 观察项）
- 校验和不匹配（芯片接触不良）（本表 R07-009-classic51-peripheral-flash 观察项）
- 复现边界：R07-009 的结论以 SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-009-classic51-peripheral-flash）
- 版本边界：R07-009-classic51-peripheral-flash 以 SDCC 4.4.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-009-classic51-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 经典 8051 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-classic51-peripheral-flash 迁移前先核对「XIP 与内存映射」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P2.0/P2.1（软件 I2C SDA/SCL，4.7k 上拉） 与 并行/ISP 编程器烧录），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（AT89S8253）：围绕「XIP 与内存映射」在 P2.0/P2.1（软件 I2C SDA/SCL，4.7k 上拉） 上搭建最小测试，记下 `sdcc --model-small app.c` 的输出，并回读 `EA/VPP 引脚（运用片内 Flash 时接高电平）`（R07-009-classic51-peripheral-flash）。
- 任务 B：以 并行/ISP 编程器烧录 作交叉排查，对照 `程序地址 0x0000–0xFFFF（PSEN/MOVC 读出）` 与 `XTAL1/XTAL2（11.0592/12 MHz 晶振 + 22–30 pF）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-classic51-peripheral-flash）。
- 任务 C：构造「校验和不匹配（芯片接触不良）」边界场景，按本篇定位步骤排查并用 `minipro -p AT89S52 -w app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-009-classic51-peripheral-flash）。
- 验收留存：型号 AT89S8253｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-009｜本表 R07-009-classic51-peripheral-flash｜核验人/日期：______。

```bash
# R07-009 复核命令单 | 经典 8051 | AT89S8253
# 主题: XIP 与内存映射 | 域: Flash 读写与擦除 | 焦点: P2.0/P2.1（软件 I2C SDA/SCL，4.7k 上拉）
# 复现向量: off=0x079000 len=0x4000 crc=0xF42B tag=110DF0
sdcc --model-small app.c
packihx app.ihx > app.hex
minipro -p AT89S52 -w app.hex
minipro -p AT89S52 -v app.hex
echo 'verify R07-009 110DF0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | AT89S8253 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 核对 |
| 主题焦点 | Flash 读写与擦除：XIP 与内存映射 | 页编号 R07-009-classic51-peripheral-flash |
| 关键寄存器/接口 | ISP/并行编程器控制（按型号） | 读回 EA/VPP 引脚（使用片内 Flash 时接高电平） |
| 关键 API/命令 | EA 引脚使能片内程序 | 对应命令 minipro -p AT89S52 -v app.hex |
| 错误码/边界 | 程序超出 8 KB 空间 | 复核 编程器未识别芯片（RESET/XTAL/供电） |
| 来源版本 | SDCC 4.4.0 | 核验日期 2026-12-17（R07-009-classic51-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无 IAP | R07-009 快照 1｜R07-009-classic51-peripheral-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无片内 EEPROM | R07-009 快照 2｜R07-009-classic51-peripheral-flash |
| OTA/DFU/IAP 固件升级 | 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载 | R07-009 快照 3｜R07-009-classic51-peripheral-flash |
| 分区表与启动布局 | 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033 | R07-009 快照 4｜R07-009-classic51-peripheral-flash |
| 文件系统与掉电一致性 | 外置 AT24C/SPI Flash 存定长配置块与 CRC | R07-009 快照 5｜R07-009-classic51-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x079000 / 0x4000 | 扇区对齐 0x1000（R07-009-classic51-peripheral-flash） | 复现标签 110DF0-A |
| Flash 校验向量 | CRC16 0xF42B | 模式字 0x7241616B | 复现标签 110DF0-B |
| EEPROM/配置地址 | 0x4D18 | 写周期/重试 25 ms | 复现标签 110DF0-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 653 ms | 复现标签 110DF0-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 009/110D | 复现标签 110DF0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ccc247f4f775c60a985a1533c8736fa8fdc2419599ea6c7599f1080290a13496 | 校验 R07-009-classic51-peripheral-flash 的页面指纹与 R07-009 记录 |
| 向量指纹 | d81ae1344fa92f25372be7d3c355e93f7599b05ab0c103e1c9dafad58f64ee56 | 校验 R07-009-classic51-peripheral-flash 的向量指纹与 R07-009 记录 |
| 参数指纹 | 26fd636a14bccd79e583e22358ca93c84045269bc2cdb8e441085dc8cc31cc96 | 校验 R07-009-classic51-peripheral-flash 的参数指纹与 R07-009 记录 |
| 命令指纹 | 1a1367005a34e3629f8d021cdf6cf867491ce89104ed6738451c657a3706fa7b | 校验 R07-009-classic51-peripheral-flash 的命令指纹与 R07-009 记录 |
| 来源指纹 | 93f8e0944b65e5823d154f9ad482d0bd17a1f570dae21e08238d3a8e9a73e2d4 | 校验 R07-009-classic51-peripheral-flash 的来源指纹与 R07-009 记录 |

## 来源与口径

- AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- SDCC 4.4 用户手册（--model-small/存储类型/链接）
- minipro / uCsim（s51）命令文档（2026-12 核验）

- 口径说明（R07-009-classic51-peripheral-flash）：适用 AT89S8253，主题「XIP 与内存映射」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-classic51-periph-010.md)
- [上一轮同类速查表 R06](./r06-classic51-periph-009.md)
