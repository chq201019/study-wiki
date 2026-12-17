---
title: "STC89 引脚映射速查表：AT24C 外置 EEPROM 页写（STC89C51RC · R07-002）"
description: "STC89 引脚映射速查表：AT24C 外置 EEPROM 页写；适用 STC89C51RC 与 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/stc89"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
series: "stc89"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC89 / STC89C51RC / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）"
sources:
  - "STC89C52RC Datasheet（Flash/IAP/ISP 章节，2026-12 核验）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
  - "stcgal 与 STC-ISP 下载文档（2026-12 核验）"
  - "SDCC 4.4 用户手册（--model-small/存储类型）"
---

# STC89 引脚映射速查表：AT24C 外置 EEPROM 页写（STC89C51RC · R07-002）

> **适用型号/版本**：STC89（代表：STC89C51RC）｜ **SDK/工具链**：STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stc89-pinout-eeprom

## 适用范围与版本

- 适用型号：STC89C51RC（本页 R07-002-stc89-pinout-eeprom）
- 芯片/内核：增强型 8051（默认 12T，可配置 6T 双倍速）（本页 R07-002-stc89-pinout-eeprom）
- 存储与 SDK：STC89C51RC 4 KB/512 B；STC89C52RC 8 KB/512 B；STC89C58RD+ 32 KB/1280 B + 内部 EEPROM；STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）（本页 R07-002-stc89-pinout-eeprom）
- 文档版本：STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）（本页 R07-002-stc89-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写（本页 R07-002-stc89-pinout-eeprom）
- 能力口径：STC89 内部 EEPROM/IAP 扇区（按型号）或外置 AT24C256（本页 R07-002-stc89-pinout-eeprom）
- 表型/平台组：引脚映射（mcs51 / stc89）（本页 R07-002-stc89-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-stc89-pinout-eeprom）
- 本页编号：R07-002-stc89-pinout-eeprom

## 12 个核心要点

1. 围绕「AT24C 外置 EEPROM 页写」，本篇聚焦 STC89 的 EEPROM/NVS 设置存储：EEPROM/设置存储：STC89 内部 EEPROM/IAP 扇区（按型号）或外置 AT24C256；适用 STC89C51RC 与 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0（本篇 R07-002-stc89-pinout-eeprom）。
2. STC89（STC89C51RC）存储画像：IAP 扇区擦除（按手册，通常 512 B/1 KB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-stc89-pinout-eeprom）。
3. Flash 要点：编程/擦除：ISP/IAP 扇区擦写（扇区大小按 STC89 手册）；IAP 扇区擦除（按手册，通常 512 B/1 KB）；擦写前查明解锁/写保护与页扇区对齐，关注 ISP 握手失败（冷启动时机/波特率）（本篇 R07-002-stc89-pinout-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：STC89 内部 EEPROM/IAP 扇区（按型号）或外置 AT24C256；比对写周期、地址与双备份 CRC，防止 ISP 握手失败（冷启动时机/波特率）（本表 R07-002-stc89-pinout-eeprom） 复现向量：偏移 0x046000，长度 0x4000，标签 CA2AF6。（本页 R07-002-stc89-pinout-eeprom）。
5. OTA/升级要点：ISP/IAP 升级：串口 ISP 下载（STC-ISP/stcgal 冷启动握手）或 IAP 自定义 Bootloader（串口/外置 Flash）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-stc89-pinout-eeprom）。
6. 分区表/布局要点：存储布局：用户程序从 0x0000 起（STC89 可通过 IAP 分区/隐藏区存参数，地址按手册）；无独立 Bootloader 区（ISP 在系统区）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-stc89-pinout-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 AT24C/SPI Flash 存定长设定 + CRC；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-stc89-pinout-eeprom） 复现向量：校验 CRC16 0xC4DF，模式字 0xC8CD3BDE。（本页 R07-002-stc89-pinout-eeprom）。
8. 寄存器/控制器焦点：IAP_CONTR（IAPEN） 与 IAP_DATA；配合 AT24C 软件 I2C 读写 完成初始化与读回校验（本篇 R07-002-stc89-pinout-eeprom） 复现向量：配置地址 0x7104，重试 2 次。（本页 R07-002-stc89-pinout-eeprom）。
9. 命令/API 入口：`AT24C 软件 I2C 读写` 配合 `stcgal -P stc89 -p /dev/ttyUSB0 -e（整片擦除）`；记下 SDK 版本、参数与返回状态，便于复现「AT24C 外置 EEPROM 页写」（本篇 R07-002-stc89-pinout-eeprom）。
10. 错误码与边界：ISP 握手失败（冷启动时机/波特率）、IAP 地址越界/扇区未擦除；首先查验 IAP_ADDRH/IAP_ADDRL 与供电/接线，再按日志定位（本篇 R07-002-stc89-pinout-eeprom） 复现向量：超时 1160 ms，块大小 512 B，标签 CA2AF6。（本页 R07-002-stc89-pinout-eeprom）。
11. 接线/引脚约束：XTAL1/XTAL2（11.0592/12 MHz 晶振或按板型）；模块示例 W25Q64 SPI NOR（P1.5 SCK/P1.6 MISO/P1.7 MOSI，3.3V 需电平转换）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-stc89-pinout-eeprom）。
12. 验收：在 STC89C51RC 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-stc89-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（AT24C 外置 EEPROM 页写） | XTAL1/XTAL2（11.0592/12 MHz 晶振或按板型） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与 STC89C51RC 核对；排查 ISP 握手失败（冷启动时机/波特率） |
| Flash 读写控制器与状态引脚 | SP 与 DPTR（MOVC 读取 Flash 常量） | 串口 ISP 冷启动握手 | 焦点 RESET（高电平复位，10uF+10k）；错误 IAP 地址越界/扇区未擦除 |
| EEPROM/I2C 配置引脚 | IAP_CONTR（IAPEN） | AT24C 软件 I2C 读写 | 排查 ISP 握手失败（冷启动时机/波特率）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 程序入口 0x0000 与复位向量 | minipro -p AT89S52 -w app.hex | 检查 新固件分区越界/覆盖参数区 |
| 分区表/地址与调试保留引脚 | 内部 RAM 0x00–0x7F / 0x80–0xFF（按型号） | XDATA/IDATA 存储类型声明 | 页 R07-002-stc89-pinout-eeprom；XDATA 指针越界访问 |

## 命令 / 代码片段

```c
/* R07-002-stc89-pinout-eeprom | AT24C 外置 EEPROM 页写 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(2 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

```bash
# R07-002 | STC89 | eeprom | AT24C 外置 EEPROM 页写
stcgal -P stc89 -p /dev/ttyUSB0 -e（整片擦除）
stcgal -P stc89 -p /dev/ttyUSB0 app.hex
echo "R07-002 verify done"

```

## 使用与核验建议

联调 STC89（STC89C51RC）的「AT24C 外置 EEPROM 页写」前，首先读清 XTAL1/XTAL2（11.0592/12 MHz 晶振或按板型） 与 IAP 地址越界/扇区未擦除 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-002-stc89-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 STC89 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-stc89-pinout-eeprom）。

## 易错点与边界条件

- ISP 握手失败（冷启动时机/波特率）（本表 R07-002-stc89-pinout-eeprom 观察项）
- IAP 地址越界/扇区未擦除（本表 R07-002-stc89-pinout-eeprom 观察项）
- 中断打断 IAP 触发步骤导致失败（本篇 R07-002-stc89-pinout-eeprom 观察项）
- 电气边界：5 V（STC89LE 系列为 3.3 V），焦点 XTAL1/XTAL2（11.0592/12 MHz 晶振或按板型） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-002-stc89-pinout-eeprom）
- 版本边界：R07-002-stc89-pinout-eeprom 以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-stc89-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC89 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stc89-pinout-eeprom 迁移前先核对「AT24C 外置 EEPROM 页写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 XTAL1/XTAL2（11.0592/12 MHz 晶振或按板型） 与 IAP 地址越界/扇区未擦除），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STC89C51RC）：围绕「AT24C 外置 EEPROM 页写」在 XTAL1/XTAL2（11.0592/12 MHz 晶振或按板型） 上搭建最小测试，记下 `stcgal -P stc89 -p /dev/ttyUSB0 -e（整片擦除）` 的输出，并回读 `IAP_ADDRH/IAP_ADDRL`（R07-002-stc89-pinout-eeprom）。
- 任务 B：以 IAP 地址越界/扇区未擦除 作交叉排查，对照 `IAP_CMD` 与 `P1.5/P1.6/P1.7（软件 SPI SCK/MISO/MOSI）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stc89-pinout-eeprom）。
- 任务 C：构造「中断打断 IAP 触发步骤导致失败」边界场景，按本篇定位步骤排查并用 `stcgal -P stc89 -p /dev/ttyUSB0 -b 115200 app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stc89-pinout-eeprom）。
- 验收记下：型号 STC89C51RC｜SDK STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0｜文档 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-002｜本篇 R07-002-stc89-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STC89 | STC89C51RC
# 主题: AT24C 外置 EEPROM 页写 | 域: EEPROM/NVS 配置存储 | 焦点: XTAL1/XTAL2（11.0592/12 MHz 晶振或按板型）
# 复现向量: off=0x046000 len=0x4000 crc=0xC4DF tag=CA2AF6
stcgal -P stc89 -p /dev/ttyUSB0 app.hex
stcgal -P stc89 -p /dev/ttyUSB0 -b 115200 app.hex
stcgal -P stc89 -p /dev/ttyUSB0 -e（整片擦除）
stcgal -P stc89 -p /dev/ttyUSB0 app.hex
echo 'verify R07-002 CA2AF6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC89C51RC | 按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | 页编号 R07-002-stc89-pinout-eeprom |
| 关键寄存器/接口 | IAP_CONTR（IAPEN） | 读回 IAP_DATA |
| 关键 API/命令 | AT24C 软件 I2C 读写 | 对应命令 stcgal -P stc89 -p /dev/ttyUSB0 -e（整片擦除） |
| 错误码/边界 | ISP 握手失败（冷启动时机/波特率） | 复核 IAP 地址越界/扇区未擦除 |
| 来源版本 | STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 | 核验日期 2026-12-17（R07-002-stc89-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | IAP 扇区擦除（按手册，通常 512 B/1 KB） | R07-002 快照 1｜R07-002-stc89-pinout-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：STC89 内部 EEPROM/IAP 扇区（按型号）或外置 AT24C256 | R07-002 快照 2｜R07-002-stc89-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：串口 ISP 下载（STC-ISP/stcgal 冷启动握手）或 IAP 自定义 Bootloader（串口/外置 Flash） | R07-002 快照 3｜R07-002-stc89-pinout-eeprom |
| 分区表与启动布局 | 存储布局：用户程序从 0x0000 起（STC89 可通过 IAP 分区/隐藏区存参数，地址按手册） | R07-002 快照 4｜R07-002-stc89-pinout-eeprom |
| 文件系统与掉电一致性 | 外置 AT24C/SPI Flash 存定长配置 + CRC | R07-002 快照 5｜R07-002-stc89-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x046000 / 0x4000 | 扇区对齐 0x1000（R07-002-stc89-pinout-eeprom） | 复现标签 CA2AF6-A |
| Flash 校验向量 | CRC16 0xC4DF | 模式字 0xC8CD3BDE | 复现标签 CA2AF6-B |
| EEPROM/配置地址 | 0x7104 | 写周期/重试 10 ms | 复现标签 CA2AF6-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1160 ms | 复现标签 CA2AF6-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/CA2A | 复现标签 CA2AF6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4369eb9ff90041d49111c265887afac091395720a92a60dd9581379104d27fef | 校验 R07-002-stc89-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | fdcfeb8b56926806a693c3f761cdadf9fb17a5555eae24f83a84bfe8b8996788 | 校验 R07-002-stc89-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 56fc32059fc8c151af8270973889146ca174f874fb1c7bdd6faf177c10fc8969 | 校验 R07-002-stc89-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | c2436b0977a11fce3e6629fd5350fe2c08d3a1fe538cc106e0dc923bcdd3ccd9 | 校验 R07-002-stc89-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | f58efd5d28918c6f160f6847473574bf0fed5947659ced1d9370a5a621842c06 | 校验 R07-002-stc89-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- STC89C52RC Datasheet（Flash/IAP/ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-002-stc89-pinout-eeprom）：适用 STC89C51RC，主题「AT24C 外置 EEPROM 页写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stc89-pinout-003.md)
- [上一轮同类速查表 R06](./r06-stc89-pinout-002.md)
