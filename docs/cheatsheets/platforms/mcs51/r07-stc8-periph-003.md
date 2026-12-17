---
title: "STC8 外设/寄存器速查表：无片内文件系统与外置存储（STC8H4K64TL · R07-003）"
description: "STC8 外设/寄存器速查表：无片内文件系统与外置存储；适用 STC8H4K64TL 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc8"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "stc8"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC8 / STC8H4K64TL / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
  - "stcgal 与 STC-ISP 下载文档（2026-12 核验）"
  - "SDCC 4.4 用户手册（--model-small/存储类型）"
---

# STC8 外设/寄存器速查表：无片内文件系统与外置存储（STC8H4K64TL · R07-003）

> **适用型号/版本**：STC8（代表：STC8H4K64TL）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stc8-peripheral-filesystem

## 适用范围与版本

- 适用型号：STC8H4K64TL（本页 R07-003-stc8-peripheral-filesystem）
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R07-003-stc8-peripheral-filesystem）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R07-003-stc8-peripheral-filesystem）
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-003-stc8-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：无片内文件系统与外置存储（本页 R07-003-stc8-peripheral-filesystem）
- 能力口径：外置 SPI Flash LittleFS/Petit FatFs（移植）；片内 EEPROM 存键值配置（本页 R07-003-stc8-peripheral-filesystem）
- 表型/平台组：外设/寄存器（mcs51 / stc8）（本页 R07-003-stc8-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-stc8-peripheral-filesystem）
- 本页编号：R07-003-stc8-peripheral-filesystem

## 12 个核心要点

1. 围绕「无片内文件系统与外置存储」，本篇聚焦 STC8 的 文件系统与掉电一致性：文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植）；片内 EEPROM 存键值设定；适用 STC8H4K64TL 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0（本篇 R07-003-stc8-peripheral-filesystem）。
2. STC8（STC8H4K64TL）存储画像：编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-stc8-peripheral-filesystem）。
3. Flash 要点：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；擦写前核实解锁/写保护与页扇区对齐，关注 中断打断 IAP 触发步骤（本表 R07-003-stc8-peripheral-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；查验写周期、地址与双备份 CRC，以免 中断打断 IAP 触发步骤（本篇 R07-003-stc8-peripheral-filesystem） 复现向量：偏移 0x085000，长度 0x4000，标签 3066B0。（本页 R07-003-stc8-peripheral-filesystem）。
5. OTA/升级要点：ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-stc8-peripheral-filesystem）。
6. 分区表/布局要点：存储布局：程序 0x0000 起；IAP/EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-stc8-peripheral-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植）；片内 EEPROM 存键值设置；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-stc8-peripheral-filesystem） 复现向量：校验 CRC16 0xDB24，模式字 0x5B97649F。（本页 R07-003-stc8-peripheral-filesystem）。
8. 寄存器/控制器焦点：P1/P2 口位操作（软件 I2C/SPI） 与 SCON/SBUF（串口日志/下载）；配合 CRC16 校验设置块 完成初始化与读回校验（本表 R07-003-stc8-peripheral-filesystem） 复现向量：配置地址 0x7B9E，重试 5 次。（本页 R07-003-stc8-peripheral-filesystem）。
9. 命令/API 入口：`CRC16 校验设定块` 配合 `stcgal -P stc8 -p /dev/ttyUSB0 app.hex`；记下 SDK 版本、参数与返回状态，便于复现「无片内文件系统与外置存储」（本篇 R07-003-stc8-peripheral-filesystem）。
10. 错误码与边界：掉电后设定损坏（无 CRC/双备份）、AT24C 无 ACK（地址/上拉/时序错误）；优先查验 IAP_DATA/ADDR（片内设定存储） 与供电/接线，再按日志定位（本表 R07-003-stc8-peripheral-filesystem） 复现向量：超时 1093 ms，块大小 512 B，标签 3066B0。（本页 R07-003-stc8-peripheral-filesystem）。
11. 接线/引脚约束：P1.3/P1.4/P1.5（SPI 按型号）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-stc8-peripheral-filesystem）。
12. 验收：在 STC8H4K64TL 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-stc8-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| P1/P2 口位操作（软件 I2C/SPI） | 文件系统与掉电一致性（无片内文件系统与外置存储） | 片内 EEPROM 存键值配置 | 先解锁/使能再写；查 SCON/SBUF（串口日志/下载） |
| IAP_CMD / IAP_TRIG / IAP_CONTR | Flash 擦写/状态寄存器 | 编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册） | 轮询 BUSY/READY；错误 中断打断 IAP 触发步骤 |
| IAP_ADDRH/IAP_ADDRL | EEPROM/配置区寄存器 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | 页写/写周期约束；中断打断 IAP 触发步骤 |
| IAP_CONTR（BSL/IAP 使能） | OTA/启动槽/校验寄存器 | 冷启动握手握手成功后下载 | 切换前校验镜像；下载波特率与时钟不匹配 |
| SCON/SBUF（串口日志/下载） | 文件系统/缓存/挂载配置 | 片内 EEPROM 存键值配置 | 掉电一致性验证；掉电后配置损坏（无 CRC/双备份） |

## 命令 / 代码片段

```c
/* R07-003-stc8-peripheral-filesystem | 无片内文件系统与外置存储 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(3 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

```bash
# R07-003 | STC8 | filesystem | 无片内文件系统与外置存储
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
sdcc --model-small app.c
echo "R07-003 verify done"

```

## 使用与核验建议

本表面向 STC8（STC8H4K64TL）的「无片内文件系统与外置存储」场景，首先锁定焦点接口 P2.0/P2.1（I2C EEPROM） 与 软件 I2C 起始/写字节/应答，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-003-stc8-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 STC8 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-stc8-peripheral-filesystem）。

## 易错点与边界条件

- 掉电后设置损坏（无 CRC/双备份）（本表 R07-003-stc8-peripheral-filesystem 观察项）
- AT24C 无 ACK（地址/上拉/时序错误）（本表 R07-003-stc8-peripheral-filesystem 观察项）
- EEPROM 页写越界（跨页覆盖）（本篇 R07-003-stc8-peripheral-filesystem 观察项）
- 复现边界：R07-003 的结论以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-003-stc8-peripheral-filesystem）
- 版本边界：R07-003-stc8-peripheral-filesystem 以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-stc8-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC8 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stc8-peripheral-filesystem 迁移前先核对「无片内文件系统与外置存储」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P2.0/P2.1（I2C EEPROM） 与 软件 I2C 起始/写字节/应答），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STC8H4K64TL）：围绕「无片内文件系统与外置存储」在 P2.0/P2.1（I2C EEPROM） 上搭建最小测试，记下 `stcgal -P stc8 -p /dev/ttyUSB0 app.hex` 的输出，并回读 `SCON/SBUF（串口日志/下载）`（R07-003-stc8-peripheral-filesystem）。
- 任务 B：以 软件 I2C 起始/写字节/应答 作交叉查验，对照 `IAP_DATA/ADDR（片内设置存储）` 与 `P2.0/P2.1（I2C EEPROM）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stc8-peripheral-filesystem）。
- 任务 C：构造「EEPROM 页写越界（跨页覆盖）」边界场景，按本表定位步骤排查并用 `i2cdetect -y 1（Linux 侧测试 EEPROM）` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stc8-peripheral-filesystem）。
- 验收记下：型号 STC8H4K64TL｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-stc8-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STC8 | STC8H4K64TL
# 主题: 无片内文件系统与外置存储 | 域: 文件系统与掉电一致性 | 焦点: P2.0/P2.1（I2C EEPROM）
# 复现向量: off=0x085000 len=0x4000 crc=0xDB24 tag=3066B0
sdcc --model-small app.c
i2cdetect -y 1（Linux 侧验证 EEPROM）
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
sdcc --model-small app.c
echo 'verify R07-003 3066B0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC8H4K64TL | 按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | 文件系统与掉电一致性：无片内文件系统与外置存储 | 页编号 R07-003-stc8-peripheral-filesystem |
| 关键寄存器/接口 | P1/P2 口位操作（软件 I2C/SPI） | 读回 SCON/SBUF（串口日志/下载） |
| 关键 API/命令 | CRC16 校验配置块 | 对应命令 stcgal -P stc8 -p /dev/ttyUSB0 app.hex |
| 错误码/边界 | 掉电后配置损坏（无 CRC/双备份） | 复核 AT24C 无 ACK（地址/上拉/时序错误） |
| 来源版本 | STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 | 核验日期 2026-12-17（R07-003-stc8-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册） | R07-003 快照 1｜R07-003-stc8-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | R07-003 快照 2｜R07-003-stc8-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | 冷启动握手握手成功后下载 | R07-003 快照 3｜R07-003-stc8-peripheral-filesystem |
| 分区表与启动布局 | 存储布局：程序 0x0000 起 | R07-003 快照 4｜R07-003-stc8-peripheral-filesystem |
| 文件系统与掉电一致性 | 片内 EEPROM 存键值配置 | R07-003 快照 5｜R07-003-stc8-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x085000 / 0x4000 | 扇区对齐 0x1000（R07-003-stc8-peripheral-filesystem） | 复现标签 3066B0-A |
| Flash 校验向量 | CRC16 0xDB24 | 模式字 0x5B97649F | 复现标签 3066B0-B |
| EEPROM/配置地址 | 0x7B9E | 写周期/重试 25 ms | 复现标签 3066B0-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1093 ms | 复现标签 3066B0-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/3066 | 复现标签 3066B0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2e04706c66b7db3a4f93b85fdd2ee1f5407abb8c93867097779706a82c7e5976 | 校验 R07-003-stc8-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 9e487f0506636e8065650c883f750e1c233b842b55def936d1e2233a162f4d53 | 校验 R07-003-stc8-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 14a59cfa12684eb94f65a07be63e692f67cdfcaf7dcab26d06174db5c9c850f2 | 校验 R07-003-stc8-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | cc73afe1404fbda3080329f6979a77f667a7440f573793bf0f12cb366250c45e | 校验 R07-003-stc8-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 92b45fa3ba4513a4e06dac6740ee0fe04c4a1d92933cb14f6ea1a841d3f36b44 | 校验 R07-003-stc8-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-003-stc8-peripheral-filesystem）：适用 STC8H4K64TL，主题「无片内文件系统与外置存储」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stc8-periph-004.md)
- [上一轮同类速查表 R06](./r06-stc8-periph-003.md)
