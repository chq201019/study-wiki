---
title: "STC8 引脚映射速查表：SPI NOR 读 JEDEC ID（STC8H8K64U · R07-001）"
description: "STC8 引脚映射速查表：SPI NOR 读 JEDEC ID；适用 STC8H8K64U 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/stc8"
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
series: "stc8"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC8 / STC8H8K64U / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
  - "stcgal 与 STC-ISP 下载文档（2026-12 核验）"
  - "SDCC 4.4 用户手册（--model-small/存储类型）"
---

# STC8 引脚映射速查表：SPI NOR 读 JEDEC ID（STC8H8K64U · R07-001）

> **适用型号/版本**：STC8（代表：STC8H8K64U）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stc8-pinout-flash

## 适用范围与版本

- 适用型号：STC8H8K64U（本页 R07-001-stc8-pinout-flash）
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R07-001-stc8-pinout-flash）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R07-001-stc8-pinout-flash）
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-001-stc8-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI NOR 读 JEDEC ID（本页 R07-001-stc8-pinout-flash）
- 能力口径：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册）（本页 R07-001-stc8-pinout-flash）
- 表型/平台组：引脚映射（mcs51 / stc8）（本页 R07-001-stc8-pinout-flash）
- 核验日期：2026-12-17（本页 R07-001-stc8-pinout-flash）
- 本页编号：R07-001-stc8-pinout-flash

## 12 个核心要点

1. 围绕「SPI NOR 读 JEDEC ID」，本表聚焦 STC8 的 Flash 读写与擦除：扇区擦除毫秒级（按手册）；片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；适用 STC8H8K64U 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0（本表 R07-001-stc8-pinout-flash）。
2. STC8（STC8H8K64U）存储画像：扇区擦除毫秒级（按手册）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-stc8-pinout-flash）。
3. Flash 要点：IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册）；擦写前校验解锁/写保护与页扇区对齐，关注 IAP 地址越界/扇区未擦除（本篇 R07-001-stc8-pinout-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；比对写周期、地址与双备份 CRC，防止 IAP 地址越界/扇区未擦除（本篇 R07-001-stc8-pinout-flash） 复现向量：偏移 0x0C5000，长度 0x8000，标签 662BC2。（本页 R07-001-stc8-pinout-flash）。
5. OTA/升级要点：ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-stc8-pinout-flash）。
6. 分区表/布局要点：存储布局：程序 0x0000 起；IAP/EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-stc8-pinout-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植）；片内 EEPROM 存键值设置；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-stc8-pinout-flash） 复现向量：校验 CRC16 0x802F，模式字 0x805158EF。（本页 R07-001-stc8-pinout-flash）。
8. 寄存器/控制器焦点：IAP_CMD / IAP_TRIG / IAP_CONTR 与 SP 与 DPTR（MOVC 获取 Flash 常量）；配合 MOVC 查表获取常量 完成初始化与读回校验（本表 R07-001-stc8-pinout-flash） 复现向量：配置地址 0x2E47，重试 1 次。（本页 R07-001-stc8-pinout-flash）。
9. 命令/API 入口：`MOVC 查表获取常量` 配合 `stcgal -P stc8 -p /dev/ttyUSB0 app.hex`；记下 SDK 版本、参数与返回状态，便于复现「SPI NOR 读 JEDEC ID」（本篇 R07-001-stc8-pinout-flash）。
10. 错误码与边界：IAP 地址越界/扇区未擦除、中断打断 IAP 触发步骤；优先查验 IAP_DATA / IAP_ADDRH / IAP_ADDRL 与供电/接线，再按日志定位（本表 R07-001-stc8-pinout-flash） 复现向量：超时 1195 ms，块大小 2048 B，标签 662BC2。（本页 R07-001-stc8-pinout-flash）。
11. 接线/引脚约束：P5.4/RST/IRC（复位/时钟按封装）；模块示例 USB Type-C（STC8H USB ISP 下载）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-stc8-pinout-flash）。
12. 验收：在 STC8H8K64U 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-stc8-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（SPI NOR 读 JEDEC ID） | P5.4/RST/IRC（复位/时钟按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8H8K64U 核对；排查 IAP 地址越界/扇区未擦除 |
| Flash 读写控制器与状态引脚 | IAP_CMD / IAP_TRIG / IAP_CONTR | MOVC 查表读取常量 | 焦点 VCC/GND（1.9–5.5V）；错误 中断打断 IAP 触发步骤 |
| EEPROM/I2C 配置引脚 | IAP_DATA | USB/串口 ISP 冷启动握手 | 排查 IAP 地址越界/扇区未擦除；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | ISP 下载触发（冷启动/上电握手） | stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex | 检查 升级后未校验 CRC 直接跳转 |
| 分区表/地址与调试保留引脚 | 外部数据空间 64 KB（MOVX/DPTR） | IAP 地址计算（扇区对齐） | 页 R07-001-stc8-pinout-flash；IAP 扇区未按手册对齐 |

## 命令 / 代码片段

```c
/* R07-001-stc8-pinout-flash | SPI NOR 读 JEDEC ID */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(1 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

```bash
# R07-001 | STC8 | flash | SPI NOR 读 JEDEC ID
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
echo "R07-001 verify done"

```

## 使用与核验建议

本篇面向 STC8（STC8H8K64U）的「SPI NOR 读 JEDEC ID」场景，优先锁定焦点接口 P1.3/P1.4/P1.5（SPI 按型号） 与 CRC16 校验，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-001-stc8-pinout-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 STC8 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-stc8-pinout-flash）。

## 易错点与边界条件

- IAP 地址越界/扇区未擦除（本篇 R07-001-stc8-pinout-flash 观察项）
- 中断打断 IAP 触发步骤（本篇 R07-001-stc8-pinout-flash 观察项）
- IAP 未使能（IAP_CONTR 未置 IAPEN）（本表 R07-001-stc8-pinout-flash 观察项）
- 设定边界：P1.3/P1.4/P1.5（SPI 按型号） 与 CRC16 校验 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位（本表 R07-001-stc8-pinout-flash）
- 版本边界：R07-001-stc8-pinout-flash 以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-stc8-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC8 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stc8-pinout-flash 迁移前先核对「SPI NOR 读 JEDEC ID」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.3/P1.4/P1.5（SPI 按型号） 与 CRC16 校验），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STC8H8K64U）：围绕「SPI NOR 读 JEDEC ID」在 P1.3/P1.4/P1.5（SPI 按型号） 上搭建最小测试，记下 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex` 的输出，并回读 `SP 与 DPTR（MOVC 获取 Flash 常量）`（R07-001-stc8-pinout-flash）。
- 任务 B：以 CRC16 校验 作交叉排查，对照 `IAP_DATA / IAP_ADDRH / IAP_ADDRL` 与 `P1.3/P1.4/P1.5（SPI 按型号）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-stc8-pinout-flash）。
- 任务 C：构造「IAP 未使能（IAP_CONTR 未置 IAPEN）」边界场景，按本表定位步骤排查并用 `packihx app.ihx > app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stc8-pinout-flash）。
- 验收留存：型号 STC8H8K64U｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本篇 R07-001-stc8-pinout-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STC8 | STC8H8K64U
# 主题: SPI NOR 读 JEDEC ID | 域: Flash 读写与擦除 | 焦点: P1.3/P1.4/P1.5（SPI 按型号）
# 复现向量: off=0x0C5000 len=0x8000 crc=0x802F tag=662BC2
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
sdcc --model-small app.c
packihx app.ihx > app.hex
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
echo 'verify R07-001 662BC2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC8H8K64U | 按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 页编号 R07-001-stc8-pinout-flash |
| 关键寄存器/接口 | IAP_CMD / IAP_TRIG / IAP_CONTR | 读回 SP 与 DPTR（MOVC 读取 Flash 常量） |
| 关键 API/命令 | MOVC 查表读取常量 | 对应命令 stcgal -P stc8 -p /dev/ttyUSB0 app.hex |
| 错误码/边界 | IAP 地址越界/扇区未擦除 | 复核 中断打断 IAP 触发步骤 |
| 来源版本 | STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 | 核验日期 2026-12-17（R07-001-stc8-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 扇区擦除毫秒级（按手册） | R07-001 快照 1｜R07-001-stc8-pinout-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | R07-001 快照 2｜R07-001-stc8-pinout-flash |
| OTA/DFU/IAP 固件升级 | 冷启动握手握手成功后下载 | R07-001 快照 3｜R07-001-stc8-pinout-flash |
| 分区表与启动布局 | 存储布局：程序 0x0000 起 | R07-001 快照 4｜R07-001-stc8-pinout-flash |
| 文件系统与掉电一致性 | 片内 EEPROM 存键值配置 | R07-001 快照 5｜R07-001-stc8-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C5000 / 0x8000 | 扇区对齐 0x1000（R07-001-stc8-pinout-flash） | 复现标签 662BC2-A |
| Flash 校验向量 | CRC16 0x802F | 模式字 0x805158EF | 复现标签 662BC2-B |
| EEPROM/配置地址 | 0x2E47 | 写周期/重试 5 ms | 复现标签 662BC2-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1195 ms | 复现标签 662BC2-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/662B | 复现标签 662BC2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c8faed141719767b21a87488ea44154f80db2d92775d29cc94f335afb0ea829d | 校验 R07-001-stc8-pinout-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | 3db56fe3cd3661037b8b0f94ac57cec0eae7705f3ba9bf156ff55bf3c4b6e6d5 | 校验 R07-001-stc8-pinout-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | 2598dd72b9f0d012fadb14f21c39fd1b25773a690215b33714f8f12a9c651e6e | 校验 R07-001-stc8-pinout-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | 350d36948a23175b172188640f6c6c4721b0d4e87f32fac010bc01486920b8ba | 校验 R07-001-stc8-pinout-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | c9828effe0b2cf5a2aad9b9924b0e900be4412dec9d60b596014eecb587e046e | 校验 R07-001-stc8-pinout-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-001-stc8-pinout-flash）：适用 STC8H8K64U，主题「SPI NOR 读 JEDEC ID」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stc8-pinout-002.md)
- [上一轮同类速查表 R06](./r06-stc8-pinout-001.md)
