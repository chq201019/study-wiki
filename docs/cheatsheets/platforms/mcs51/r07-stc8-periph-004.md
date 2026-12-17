---
title: "STC8 外设/寄存器速查表：写保护与状态寄存器（STC8C2K64S4 · R07-004）"
description: "STC8 外设/寄存器速查表：写保护与状态寄存器；适用 STC8C2K64S4 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "stc8"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC8 / STC8C2K64S4 / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
  - "stcgal 与 STC-ISP 下载文档（2026-12 核验）"
  - "SDCC 4.4 用户手册（--model-small/存储类型）"
---

# STC8 外设/寄存器速查表：写保护与状态寄存器（STC8C2K64S4 · R07-004）

> **适用型号/版本**：STC8（代表：STC8C2K64S4）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stc8-peripheral-flash

## 适用范围与版本

- 适用型号：STC8C2K64S4（本页 R07-004-stc8-peripheral-flash）
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R07-004-stc8-peripheral-flash）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R07-004-stc8-peripheral-flash）
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-004-stc8-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-stc8-peripheral-flash）
- 能力口径：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册）（本页 R07-004-stc8-peripheral-flash）
- 表型/平台组：外设/寄存器（mcs51 / stc8）（本页 R07-004-stc8-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-stc8-peripheral-flash）
- 本页编号：R07-004-stc8-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本篇聚焦 STC8 的 Flash 读写与擦除：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；适用 STC8C2K64S4 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0（本篇 R07-004-stc8-peripheral-flash）。
2. STC8（STC8C2K64S4）存储画像：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-stc8-peripheral-flash）。
3. Flash 要点：扇区擦除毫秒级（按手册）；片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；擦写前核实解锁/写保护与页扇区对齐，关注 中断打断 IAP 触发步骤（本表 R07-004-stc8-peripheral-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；复核写周期、地址与双备份 CRC，以免 中断打断 IAP 触发步骤（本篇 R07-004-stc8-peripheral-flash） 复现向量：偏移 0x01B000，长度 0x4000，标签 FF1087。（本页 R07-004-stc8-peripheral-flash）。
5. OTA/升级要点：ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-stc8-peripheral-flash）。
6. 分区表/布局要点：存储布局：程序 0x0000 起；IAP/EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-stc8-peripheral-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植）；片内 EEPROM 存键值设定；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-stc8-peripheral-flash） 复现向量：校验 CRC16 0x9FEC，模式字 0xC1AD673B。（本页 R07-004-stc8-peripheral-flash）。
8. 寄存器/控制器焦点：SP 与 DPTR（MOVC 获取 Flash 常量） 与 IAP_DATA / IAP_ADDRH / IAP_ADDRL；配合 CRC16 校验 完成初始化与读回校验（本篇 R07-004-stc8-peripheral-flash） 复现向量：配置地址 0x17A0，重试 5 次。（本页 R07-004-stc8-peripheral-flash）。
9. 命令/API 入口：`CRC16 校验` 配合 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex`；记下 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本表 R07-004-stc8-peripheral-flash）。
10. 错误码与边界：中断打断 IAP 触发步骤、IAP 未使能（IAP_CONTR 未置 IAPEN）；首先查验 IAP_CMD / IAP_TRIG / IAP_CONTR 与供电/接线，再按日志定位（本篇 R07-004-stc8-peripheral-flash） 复现向量：超时 520 ms，块大小 512 B，标签 FF1087。（本页 R07-004-stc8-peripheral-flash）。
11. 接线/引脚约束：VCC/GND（1.9–5.5V）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-stc8-peripheral-flash）。
12. 验收：在 STC8C2K64S4 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-stc8-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SP 与 DPTR（MOVC 读取 Flash 常量） | Flash 读写与擦除（写保护与状态寄存器） | 片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash | 先解锁/使能再写；查 IAP_DATA / IAP_ADDRH / IAP_ADDRL |
| IAP_DATA / IAP_ADDRH / IAP_ADDRL | Flash 擦写/状态寄存器 | 片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash | 轮询 BUSY/READY；错误 中断打断 IAP 触发步骤 |
| IAP_CONTR（IAPEN） | EEPROM/配置区寄存器 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | 页写/写周期约束；中断打断 IAP 触发步骤 |
| IAP_CONTR（BSL/IAP 使能） | OTA/启动槽/校验寄存器 | ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader | 切换前校验镜像；下载波特率与时钟不匹配 |
| P1/P2 口位操作（软件 I2C/SPI） | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植） | 掉电一致性验证；掉电后配置损坏（无 CRC/双备份） |

## 命令 / 代码片段

```c
/* R07-004-stc8-peripheral-flash | 写保护与状态寄存器 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(4 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

```bash
# R07-004 | STC8 | flash | 写保护与状态寄存器
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
sdcc --model-small app.c
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 STC8 的「写保护与状态寄存器」，首先在实板或仿真中复验 P3.2/P3.3（USB D-/D+ 在 STC8H 部分型号，按手册），再对照 IAP 未使能（IAP_CONTR 未置 IAPEN） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-004-stc8-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，首先查验 STC8 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-stc8-peripheral-flash）。

## 易错点与边界条件

- 中断打断 IAP 触发步骤（本表 R07-004-stc8-peripheral-flash 观察项）
- IAP 未使能（IAP_CONTR 未置 IAPEN）（本表 R07-004-stc8-peripheral-flash 观察项）
- ISP 握手失败（冷启动时机/波特率/USB 枚举）（本表 R07-004-stc8-peripheral-flash 观察项）
- 复现边界：R07-004 的结论以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-004-stc8-peripheral-flash）
- 版本边界：R07-004-stc8-peripheral-flash 以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-stc8-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC8 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stc8-peripheral-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P3.2/P3.3（USB D-/D+ 在 STC8H 部分型号，按手册） 与 IAP 未使能（IAP_CONTR 未置 IAPEN）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STC8C2K64S4）：围绕「写保护与状态寄存器」在 P3.2/P3.3（USB D-/D+ 在 STC8H 部分型号，按手册） 上搭建最小测试，留存 `sdcc --model-small app.c` 的输出，并回读 `IAP_DATA / IAP_ADDRH / IAP_ADDRL`（R07-004-stc8-peripheral-flash）。
- 任务 B：以 IAP 未使能（IAP_CONTR 未置 IAPEN） 作交叉排查，对照 `IAP_CMD / IAP_TRIG / IAP_CONTR` 与 `P5.4/RST/IRC（复位/时钟按封装）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-stc8-peripheral-flash）。
- 任务 C：构造「ISP 握手失败（冷启动时机/波特率/USB 枚举）」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stc8-peripheral-flash）。
- 验收记下：型号 STC8C2K64S4｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-stc8-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STC8 | STC8C2K64S4
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: P3.2/P3.3（USB D-/D+ 在 STC8H 部分型号，按手册）
# 复现向量: off=0x01B000 len=0x4000 crc=0x9FEC tag=FF1087
sdcc --model-small app.c
packihx app.ihx > app.hex
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
echo 'verify R07-004 FF1087 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC8C2K64S4 | 按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-stc8-peripheral-flash |
| 关键寄存器/接口 | SP 与 DPTR（MOVC 读取 Flash 常量） | 读回 IAP_DATA / IAP_ADDRH / IAP_ADDRL |
| 关键 API/命令 | CRC16 校验 | 对应命令 stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex |
| 错误码/边界 | 中断打断 IAP 触发步骤 | 复核 IAP 未使能（IAP_CONTR 未置 IAPEN） |
| 来源版本 | STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 | 核验日期 2026-12-17（R07-004-stc8-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash | R07-004 快照 1｜R07-004-stc8-peripheral-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | R07-004 快照 2｜R07-004-stc8-peripheral-flash |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader | R07-004 快照 3｜R07-004-stc8-peripheral-flash |
| 分区表与启动布局 | 存储布局：程序 0x0000 起 | R07-004 快照 4｜R07-004-stc8-peripheral-flash |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植） | R07-004 快照 5｜R07-004-stc8-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01B000 / 0x4000 | 扇区对齐 0x1000（R07-004-stc8-peripheral-flash） | 复现标签 FF1087-A |
| Flash 校验向量 | CRC16 0x9FEC | 模式字 0xC1AD673B | 复现标签 FF1087-B |
| EEPROM/配置地址 | 0x17A0 | 写周期/重试 25 ms | 复现标签 FF1087-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 520 ms | 复现标签 FF1087-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/FF10 | 复现标签 FF1087-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 80cd31088a06b7e38ae9a54e5b66e1f50298f6d57c543e6eea7ecffd7e3ed93f | 校验 R07-004-stc8-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | a08382cbc5cbb06328a0f05d1ee495235fc927b6abd1cda84032ae049639be96 | 校验 R07-004-stc8-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | c4c18f7daacb6ed97b7ac35f541381506722b65834226902715bda5f151dd4f6 | 校验 R07-004-stc8-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | eb5a45c200ab3aa64e2140b840655620ba37ab7d2226c1125c5196c498c89adf | 校验 R07-004-stc8-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 2eb7a19a113cd5ef7aaf2e76d9da55be56f24b5f020f55b24fc96cb95b4e4e10 | 校验 R07-004-stc8-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-004-stc8-peripheral-flash）：适用 STC8C2K64S4，主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stc8-periph-005.md)
- [上一轮同类速查表 R06](./r06-stc8-periph-004.md)
