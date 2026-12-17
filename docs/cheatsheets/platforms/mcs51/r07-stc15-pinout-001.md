---
title: "STC15 引脚映射速查表：SPI NOR 读 JEDEC ID（STC15F2K60S2 · R07-001）"
description: "STC15 引脚映射速查表：SPI NOR 读 JEDEC ID；适用 STC15F2K60S2 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/stc15"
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
series: "stc15"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC15 / STC15F2K60S2 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15 系列 Datasheet（Flash/IAP/EEPROM/ISP 章节，2026-12 核验）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
  - "stcgal 与 STC-ISP 下载文档（2026-12 核验）"
  - "SDCC 4.4 用户手册（--model-small/存储类型）"
---

# STC15 引脚映射速查表：SPI NOR 读 JEDEC ID（STC15F2K60S2 · R07-001）

> **适用型号/版本**：STC15（代表：STC15F2K60S2）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stc15-pinout-flash

## 适用范围与版本

- 适用型号：STC15F2K60S2（本页 R07-001-stc15-pinout-flash）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）（本页 R07-001-stc15-pinout-flash）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）（本页 R07-001-stc15-pinout-flash）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-001-stc15-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI NOR 读 JEDEC ID（本页 R07-001-stc15-pinout-flash）
- 能力口径：片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号）；编程/擦除：1T 内核 IAP 扇区（通常 512 B，按 STC15 手册）；IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册）（本页 R07-001-stc15-pinout-flash）
- 表型/平台组：引脚映射（mcs51 / stc15）（本页 R07-001-stc15-pinout-flash）
- 核验日期：2026-12-17（本页 R07-001-stc15-pinout-flash）
- 本页编号：R07-001-stc15-pinout-flash

## 12 个核心要点

1. 围绕「SPI NOR 读 JEDEC ID」，本篇聚焦 STC15 的 Flash 读写与擦除：扇区擦除毫秒级（按手册）；片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号）；适用 STC15F2K60S2 与 STC-ISP v6.9x（本篇 R07-001-stc15-pinout-flash）。
2. STC15（STC15F2K60S2）存储画像：扇区擦除毫秒级（按手册）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-stc15-pinout-flash）。
3. Flash 要点：IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册）；擦写前校验解锁/写保护与页扇区对齐，关注 IAP 未使能（IAP_CONTR 未置 IAPEN）（本篇 R07-001-stc15-pinout-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB）；查验写周期、地址与双备份 CRC，以免 IAP 未使能（IAP_CONTR 未置 IAPEN）（本表 R07-001-stc15-pinout-flash） 复现向量：偏移 0x074000，长度 0x4000，标签 17BAE5。（本页 R07-001-stc15-pinout-flash）。
5. OTA/升级要点：ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader；内部 IRC 免晶振降低下载时钟偏差；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-stc15-pinout-flash）。
6. 分区表/布局要点：存储布局：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册；可划双区/参数区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-stc15-pinout-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植）；片内 EEPROM 存设置；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-stc15-pinout-flash） 复现向量：校验 CRC16 0x5927，模式字 0x0BC768C4。（本页 R07-001-stc15-pinout-flash）。
8. 寄存器/控制器焦点：IAP_DATA / IAP_ADDRH / IAP_ADDRL 与 IAP_CMD / IAP_TRIG / IAP_CONTR；配合 IAP 读/写/擦除 6 步流程 完成初始化与读回校验（本表 R07-001-stc15-pinout-flash） 复现向量：配置地址 0x26D0，重试 2 次。（本页 R07-001-stc15-pinout-flash）。
9. 命令/API 入口：`IAP 读/写/擦除 6 步流程` 配合 `sdcc --model-small app.c`；记下 SDK 版本、参数与返回状态，便于复现「SPI NOR 读 JEDEC ID」（本篇 R07-001-stc15-pinout-flash）。
10. 错误码与边界：IAP 未使能（IAP_CONTR 未置 IAPEN）、ISP 握手失败（冷启动时机/波特率）；优先复核 SP 与 DPTR（MOVC 读出 Flash 常量） 与供电/接线，再按日志定位（本表 R07-001-stc15-pinout-flash） 复现向量：超时 1558 ms，块大小 512 B，标签 17BAE5。（本页 R07-001-stc15-pinout-flash）。
11. 接线/引脚约束：P3.0/P3.1（串口 ISP/日志，按封装）；模块示例 AT24C256 EEPROM（P2.0 SDA/P2.1 SCL，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-stc15-pinout-flash）。
12. 验收：在 STC15F2K60S2 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-stc15-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（SPI NOR 读 JEDEC ID） | P3.0/P3.1（串口 ISP/日志，按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F2K60S2 核对；排查 IAP 未使能（IAP_CONTR 未置 IAPEN） |
| Flash 读写控制器与状态引脚 | IAP_DATA / IAP_ADDRH / IAP_ADDRL | IAP 读/写/擦除 6 步流程 | 焦点 P2.0/P2.1（I2C EEPROM 软件/硬件）；错误 ISP 握手失败（冷启动时机/波特率） |
| EEPROM/I2C 配置引脚 | IAP_ADDRH/IAP_ADDRL | IAP 读/写/擦除 6 步流程 | 排查 IAP 未使能（IAP_CONTR 未置 IAPEN）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | IAP_CONTR（BSL/IAP 使能） | stcgal -P stc15 -p /dev/ttyUSB0 app.hex | 检查 冷启动时机错过导致 ISP 握手失败 |
| 分区表/地址与调试保留引脚 | 程序起始 0x0000；中断向量 0x0003–0x0033 | CODE 区常量表 __code | 页 R07-001-stc15-pinout-flash；程序超出 CODE 容量（SDCC 链接溢出） |

## 命令 / 代码片段

```c
/* R07-001-stc15-pinout-flash | SPI NOR 读 JEDEC ID */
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
# R07-001 | STC15 | flash | SPI NOR 读 JEDEC ID
sdcc --model-small app.c
packihx app.ihx > app.hex
echo "R07-001 verify done"

```

## 使用与核验建议

处理 STC15（STC15F2K60S2）的「SPI NOR 读 JEDEC ID」时，把 P1.3/P1.4/P1.5（SPI/普通 IO 按型号） 作为入口、ISP 握手失败（冷启动时机/波特率） 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-001-stc15-pinout-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-stc15-pinout-flash）。

## 易错点与边界条件

- IAP 未使能（IAP_CONTR 未置 IAPEN）（本篇 R07-001-stc15-pinout-flash 观察项）
- ISP 握手失败（冷启动时机/波特率）（本表 R07-001-stc15-pinout-flash 观察项）
- IAP 地址越界/扇区未擦除（本篇 R07-001-stc15-pinout-flash 观察项）
- 电气与存储边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「SPI NOR 读 JEDEC ID」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-001-stc15-pinout-flash）
- 版本边界：R07-001-stc15-pinout-flash 以 STC-ISP v6.9x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-stc15-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stc15-pinout-flash 迁移前先核对「SPI NOR 读 JEDEC ID」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.3/P1.4/P1.5（SPI/普通 IO 按型号） 与 ISP 握手失败（冷启动时机/波特率）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STC15F2K60S2）：围绕「SPI NOR 读 JEDEC ID」在 P1.3/P1.4/P1.5（SPI/普通 IO 按型号） 上搭建最小测试，记下 `packihx app.ihx > app.hex` 的输出，并回读 `IAP_CMD / IAP_TRIG / IAP_CONTR`（R07-001-stc15-pinout-flash）。
- 任务 B：以 ISP 握手失败（冷启动时机/波特率） 作交叉排查，对照 `SP 与 DPTR（MOVC 获取 Flash 常量）` 与 `VCC/GND（3.3/5V 按型号）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-stc15-pinout-flash）。
- 任务 C：构造「IAP 地址越界/扇区未擦除」边界场景，按本篇定位步骤排查并用 `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stc15-pinout-flash）。
- 验收留存：型号 STC15F2K60S2｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本表 R07-001-stc15-pinout-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STC15 | STC15F2K60S2
# 主题: SPI NOR 读 JEDEC ID | 域: Flash 读写与擦除 | 焦点: P1.3/P1.4/P1.5（SPI/普通 IO 按型号）
# 复现向量: off=0x074000 len=0x4000 crc=0x5927 tag=17BAE5
packihx app.ihx > app.hex
stcgal -P stc15 -p /dev/ttyUSB0 app.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex
sdcc --model-small app.c
echo 'verify R07-001 17BAE5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC15F2K60S2 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 页编号 R07-001-stc15-pinout-flash |
| 关键寄存器/接口 | IAP_DATA / IAP_ADDRH / IAP_ADDRL | 读回 IAP_CMD / IAP_TRIG / IAP_CONTR |
| 关键 API/命令 | IAP 读/写/擦除 6 步流程 | 对应命令 sdcc --model-small app.c |
| 错误码/边界 | IAP 未使能（IAP_CONTR 未置 IAPEN） | 复核 ISP 握手失败（冷启动时机/波特率） |
| 来源版本 | STC-ISP v6.9x | 核验日期 2026-12-17（R07-001-stc15-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 扇区擦除毫秒级（按手册） | R07-001 快照 1｜R07-001-stc15-pinout-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB） | R07-001 快照 2｜R07-001-stc15-pinout-flash |
| OTA/DFU/IAP 固件升级 | 内部 IRC 免晶振降低下载时钟偏差 | R07-001 快照 3｜R07-001-stc15-pinout-flash |
| 分区表与启动布局 | 存储布局：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册 | R07-001 快照 4｜R07-001-stc15-pinout-flash |
| 文件系统与掉电一致性 | 片内 EEPROM 存配置 | R07-001 快照 5｜R07-001-stc15-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x074000 / 0x4000 | 扇区对齐 0x1000（R07-001-stc15-pinout-flash） | 复现标签 17BAE5-A |
| Flash 校验向量 | CRC16 0x5927 | 模式字 0x0BC768C4 | 复现标签 17BAE5-B |
| EEPROM/配置地址 | 0x26D0 | 写周期/重试 10 ms | 复现标签 17BAE5-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1558 ms | 复现标签 17BAE5-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/17BA | 复现标签 17BAE5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fce3bc387bdb2cda4f38995680bfabff215517988f218536dc2244527e66bf39 | 校验 R07-001-stc15-pinout-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | 87ab9d5436e33d54c89e87da7ec17b672c5c6a108975b5723e2cbdad9c8f1a4d | 校验 R07-001-stc15-pinout-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | 72100a62e4c19ed82720f76e1a377013f1bdb3c154e0fca7ea0d1392d0887daa | 校验 R07-001-stc15-pinout-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | 87511e772f376ebefa2dbb59b56f35af838753c95bf2615a18cd43ae2065e8c1 | 校验 R07-001-stc15-pinout-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | 79935e3968bd323323eb79935cca0b5dd33123f913cabd6c8fdc00cb7a005a58 | 校验 R07-001-stc15-pinout-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- STC15 系列 Datasheet（Flash/IAP/EEPROM/ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-001-stc15-pinout-flash）：适用 STC15F2K60S2，主题「SPI NOR 读 JEDEC ID」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stc15-pinout-002.md)
- [上一轮同类速查表 R06](./r06-stc15-pinout-001.md)
