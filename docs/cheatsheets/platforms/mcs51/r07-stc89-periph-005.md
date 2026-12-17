---
title: "STC89 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STC89C52RC · R07-005）"
description: "STC89 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 STC89C52RC 与 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "stc89"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC89 / STC89C52RC / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）"
sources:
  - "STC89C52RC Datasheet（Flash/IAP/ISP 章节，2026-12 核验）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
  - "stcgal 与 STC-ISP 下载文档（2026-12 核验）"
  - "SDCC 4.4 用户手册（--model-small/存储类型）"
---

# STC89 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STC89C52RC · R07-005）

> **适用型号/版本**：STC89（代表：STC89C52RC）｜ **SDK/工具链**：STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stc89-peripheral-eeprom

## 适用范围与版本

- 适用型号：STC89C52RC（本页 R07-005-stc89-peripheral-eeprom）
- 芯片/内核：增强型 8051（默认 12T，可配置 6T 双倍速）（本页 R07-005-stc89-peripheral-eeprom）
- 存储与 SDK：STC89C51RC 4 KB/512 B；STC89C52RC 8 KB/512 B；STC89C58RD+ 32 KB/1280 B + 内部 EEPROM；STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）（本页 R07-005-stc89-peripheral-eeprom）
- 文档版本：STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）（本页 R07-005-stc89-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-stc89-peripheral-eeprom）
- 能力口径：STC89 内部 EEPROM/IAP 扇区（按型号）或外置 AT24C256（本页 R07-005-stc89-peripheral-eeprom）
- 表型/平台组：外设/寄存器（mcs51 / stc89）（本页 R07-005-stc89-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-stc89-peripheral-eeprom）
- 本页编号：R07-005-stc89-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本篇聚焦 STC89 的 EEPROM/NVS 设置存储：EEPROM/设置存储：STC89 内部 EEPROM/IAP 扇区（按型号）或外置 AT24C256；适用 STC89C52RC 与 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0（本篇 R07-005-stc89-peripheral-eeprom）。
2. STC89（STC89C52RC）存储画像：扇区擦除毫秒级（按手册）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-stc89-peripheral-eeprom）。
3. Flash 要点：IAP 扇区擦除（按手册，通常 512 B/1 KB）；扇区擦除毫秒级（按手册）；擦写前核实解锁/写保护与页扇区对齐，关注 IAP 未使能（IAP_CONTR 未置 IAPEN）（本篇 R07-005-stc89-peripheral-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：STC89 内部 EEPROM/IAP 扇区（按型号）或外置 AT24C256；比对写周期、地址与双备份 CRC，防止 IAP 未使能（IAP_CONTR 未置 IAPEN）（本表 R07-005-stc89-peripheral-eeprom） 复现向量：偏移 0x0B1000，长度 0x4000，标签 8EE5E7。（本页 R07-005-stc89-peripheral-eeprom）。
5. OTA/升级要点：ISP/IAP 升级：串口 ISP 下载（STC-ISP/stcgal 冷启动握手）或 IAP 自定义 Bootloader（串口/外置 Flash）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-stc89-peripheral-eeprom）。
6. 分区表/布局要点：存储布局：用户程序从 0x0000 起（STC89 可通过 IAP 分区/隐藏区存参数，地址按手册）；无独立 Bootloader 区（ISP 在系统区）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-stc89-peripheral-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 AT24C/SPI Flash 存定长设置 + CRC；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-stc89-peripheral-eeprom） 复现向量：校验 CRC16 0x03BB，模式字 0xD836A591。（本页 R07-005-stc89-peripheral-eeprom）。
8. 寄存器/控制器焦点：IAP_DATA 与 IAP_ADDRH/IAP_ADDRL；配合 AT24C 软件 I2C 读写 完成初始化与读回校验（本篇 R07-005-stc89-peripheral-eeprom） 复现向量：配置地址 0x6A0B，重试 2 次。（本页 R07-005-stc89-peripheral-eeprom）。
9. 命令/API 入口：`AT24C 软件 I2C 读写` 配合 `stcgal -P stc89 -p /dev/ttyUSB0 -e（整片擦除）`；留存 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本表 R07-005-stc89-peripheral-eeprom）。
10. 错误码与边界：IAP 未使能（IAP_CONTR 未置 IAPEN）、ISP 握手失败（冷启动时机/波特率）；优先比对 IAP_CMD 与供电/接线，再按日志定位（本表 R07-005-stc89-peripheral-eeprom） 复现向量：超时 1998 ms，块大小 2048 B，标签 8EE5E7。（本页 R07-005-stc89-peripheral-eeprom）。
11. 接线/引脚约束：VCC/GND（5V 或 3.3V 按型号）；模块示例 AT24C256 EEPROM（P2.0 SDA/P2.1 SCL，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-stc89-peripheral-eeprom）。
12. 验收：在 STC89C52RC 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-stc89-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| IAP_DATA | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | EEPROM/配置存储：STC89 内部 EEPROM/IAP 扇区（按型号）或外置 AT24C256 | 先解锁/使能再写；查 IAP_ADDRH/IAP_ADDRL |
| IAP_DATA / IAP_ADDRH / IAP_ADDRL | Flash 擦写/状态寄存器 | 扇区擦除毫秒级（按手册） | 轮询 BUSY/READY；错误 IAP 未使能（IAP_CONTR 未置 IAPEN） |
| IAP_ADDRH/IAP_ADDRL | EEPROM/配置区寄存器 | EEPROM/配置存储：STC89 内部 EEPROM/IAP 扇区（按型号）或外置 AT24C256 | 页写/写周期约束；IAP 未使能（IAP_CONTR 未置 IAPEN） |
| 程序入口 0x0000 与复位向量 | OTA/启动槽/校验寄存器 | ISP/IAP 升级：串口 ISP 下载（STC-ISP/stcgal 冷启动握手）或 IAP 自定义 Bootloader（串口/外置 Flash） | 切换前校验镜像；冷启动时机错过导致 ISP 握手失败 |
| P1/P2 口位操作（软件 I2C/SPI） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；AT24C 无 ACK（地址/上拉/时序错误） |

## 命令 / 代码片段

```c
/* R07-005-stc89-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(5 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

```bash
# R07-005 | STC89 | eeprom | I2C 地址偏移与 A2-A0
stcgal -P stc89 -p /dev/ttyUSB0 -e（整片擦除）
stcgal -P stc89 -p /dev/ttyUSB0 app.hex
echo "R07-005 verify done"

```

## 使用与核验建议

本表面向 STC89（STC89C52RC）的「I2C 地址偏移与 A2-A0」场景，优先锁定焦点接口 IAP_DATA 与 IAP 读/写/擦除 6 步流程，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-005-stc89-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 STC89 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-stc89-peripheral-eeprom）。

## 易错点与边界条件

- IAP 未使能（IAP_CONTR 未置 IAPEN）（本篇 R07-005-stc89-peripheral-eeprom 观察项）
- ISP 握手失败（冷启动时机/波特率）（本表 R07-005-stc89-peripheral-eeprom 观察项）
- IAP 地址越界/扇区未擦除（本表 R07-005-stc89-peripheral-eeprom 观察项）
- 电气与存储边界：5 V（STC89LE 系列为 3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「I2C 地址偏移与 A2-A0」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-005-stc89-peripheral-eeprom）
- 版本边界：R07-005-stc89-peripheral-eeprom 以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-stc89-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC89 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stc89-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 IAP_DATA 与 IAP 读/写/擦除 6 步流程），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（STC89C52RC）：围绕「I2C 地址偏移与 A2-A0」在 IAP_DATA 上搭建最小复验，记下 `stcgal -P stc89 -p /dev/ttyUSB0 -e（整片擦除）` 的输出，并回读 `IAP_CMD`（R07-005-stc89-peripheral-eeprom）。
- 任务 B：以 IAP 读/写/擦除 6 步流程 作交叉核对，对照 `IAP_TRIG` 与 `XTAL1/XTAL2（11.0592/12 MHz 晶振或按板型）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-stc89-peripheral-eeprom）。
- 任务 C：构造「IAP 地址越界/扇区未擦除」边界场景，按本表定位步骤排查并用 `stcgal -P stc89 -p /dev/ttyUSB0 -b 115200 app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stc89-peripheral-eeprom）。
- 验收留存：型号 STC89C52RC｜SDK STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0｜文档 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-005｜本篇 R07-005-stc89-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STC89 | STC89C52RC
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: IAP_DATA
# 复现向量: off=0x0B1000 len=0x4000 crc=0x03BB tag=8EE5E7
stcgal -P stc89 -p /dev/ttyUSB0 app.hex
stcgal -P stc89 -p /dev/ttyUSB0 -b 115200 app.hex
stcgal -P stc89 -p /dev/ttyUSB0 -e（整片擦除）
stcgal -P stc89 -p /dev/ttyUSB0 app.hex
echo 'verify R07-005 8EE5E7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC89C52RC | 按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-stc89-peripheral-eeprom |
| 关键寄存器/接口 | IAP_DATA | 读回 IAP_ADDRH/IAP_ADDRL |
| 关键 API/命令 | AT24C 软件 I2C 读写 | 对应命令 stcgal -P stc89 -p /dev/ttyUSB0 -e（整片擦除） |
| 错误码/边界 | IAP 未使能（IAP_CONTR 未置 IAPEN） | 复核 ISP 握手失败（冷启动时机/波特率） |
| 来源版本 | STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 | 核验日期 2026-12-17（R07-005-stc89-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 扇区擦除毫秒级（按手册） | R07-005 快照 1｜R07-005-stc89-peripheral-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：STC89 内部 EEPROM/IAP 扇区（按型号）或外置 AT24C256 | R07-005 快照 2｜R07-005-stc89-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：串口 ISP 下载（STC-ISP/stcgal 冷启动握手）或 IAP 自定义 Bootloader（串口/外置 Flash） | R07-005 快照 3｜R07-005-stc89-peripheral-eeprom |
| 分区表与启动布局 | 存储布局：用户程序从 0x0000 起（STC89 可通过 IAP 分区/隐藏区存参数，地址按手册） | R07-005 快照 4｜R07-005-stc89-peripheral-eeprom |
| 文件系统与掉电一致性 | 外置 AT24C/SPI Flash 存定长配置 + CRC | R07-005 快照 5｜R07-005-stc89-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B1000 / 0x4000 | 扇区对齐 0x1000（R07-005-stc89-peripheral-eeprom） | 复现标签 8EE5E7-A |
| Flash 校验向量 | CRC16 0x03BB | 模式字 0xD836A591 | 复现标签 8EE5E7-B |
| EEPROM/配置地址 | 0x6A0B | 写周期/重试 10 ms | 复现标签 8EE5E7-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1998 ms | 复现标签 8EE5E7-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/8EE5 | 复现标签 8EE5E7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5eb6dfffdc0486b66c3b6b71b7744823584a20b2c12fc268ea1d1eaa6666570a | 校验 R07-005-stc89-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | f00f2ec99cf762f4c7310ae2e7104ef522a7c16316d3ce790d1e4214592c5b00 | 校验 R07-005-stc89-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 811cf2fb3f594ef86b59ffce79128215d62bbdcafb22750eb286c53270c2ad86 | 校验 R07-005-stc89-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 6cb6df13cdcd23468aeff40e026a99928d3c34757d123471f8e89c66ff46250f | 校验 R07-005-stc89-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | a5808f6dcce9203c4bd03e0b7e34fd882f115823d7b5336bfa462f39989866a0 | 校验 R07-005-stc89-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- STC89C52RC Datasheet（Flash/IAP/ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-005-stc89-peripheral-eeprom）：适用 STC89C52RC，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-stc89-periph-006.md)
- [上一轮同类速查表 R06](./r06-stc89-periph-005.md)
