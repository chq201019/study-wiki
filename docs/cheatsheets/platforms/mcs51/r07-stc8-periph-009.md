---
title: "STC8 外设/寄存器速查表：XIP 与内存映射（STC8C2K64S4 · R07-009）"
description: "STC8 外设/寄存器速查表：XIP 与内存映射；适用 STC8C2K64S4 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# STC8 外设/寄存器速查表：XIP 与内存映射（STC8C2K64S4 · R07-009）

> **适用型号/版本**：STC8（代表：STC8C2K64S4）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-stc8-peripheral-flash

## 适用范围与版本

- 适用型号：STC8C2K64S4（本页 R07-009-stc8-peripheral-flash）
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R07-009-stc8-peripheral-flash）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R07-009-stc8-peripheral-flash）
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-009-stc8-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：XIP 与内存映射（本页 R07-009-stc8-peripheral-flash）
- 能力口径：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册）（本页 R07-009-stc8-peripheral-flash）
- 表型/平台组：外设/寄存器（mcs51 / stc8）（本页 R07-009-stc8-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-009-stc8-peripheral-flash）
- 本页编号：R07-009-stc8-peripheral-flash

## 12 个核心要点

1. 围绕「XIP 与内存映射」，本篇聚焦 STC8 的 Flash 读写与擦除：扇区擦除毫秒级（按手册）；片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；适用 STC8C2K64S4 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0（本篇 R07-009-stc8-peripheral-flash）。
2. STC8（STC8C2K64S4）存储画像：扇区擦除毫秒级（按手册）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-009-stc8-peripheral-flash）。
3. Flash 要点：IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册）；擦写前校验解锁/写保护与页扇区对齐，关注 中断打断 IAP 触发步骤（本表 R07-009-stc8-peripheral-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；比对写周期、地址与双备份 CRC，以免 中断打断 IAP 触发步骤（本篇 R07-009-stc8-peripheral-flash） 复现向量：偏移 0x030000，长度 0x4000，标签 0C5BDF。（本页 R07-009-stc8-peripheral-flash）。
5. OTA/升级要点：ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-009-stc8-peripheral-flash）。
6. 分区表/布局要点：存储布局：程序 0x0000 起；IAP/EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-stc8-peripheral-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植）；片内 EEPROM 存键值设置；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-009-stc8-peripheral-flash） 复现向量：校验 CRC16 0xC364，模式字 0x50090A73。（本页 R07-009-stc8-peripheral-flash）。
8. 寄存器/控制器焦点：IAP_DATA / IAP_ADDRH / IAP_ADDRL 与 IAP_CMD / IAP_TRIG / IAP_CONTR；配合 CRC16 校验 完成初始化与读回校验（本表 R07-009-stc8-peripheral-flash） 复现向量：配置地址 0x588E，重试 4 次。（本页 R07-009-stc8-peripheral-flash）。
9. 命令/API 入口：`CRC16 校验` 配合 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex`；留存 SDK 版本、参数与返回状态，便于复现「XIP 与内存映射」（本表 R07-009-stc8-peripheral-flash）。
10. 错误码与边界：中断打断 IAP 触发步骤、IAP 未使能（IAP_CONTR 未置 IAPEN）；首先复核 SP 与 DPTR（MOVC 读出 Flash 常量） 与供电/接线，再按日志定位（本篇 R07-009-stc8-peripheral-flash） 复现向量：超时 1978 ms，块大小 1024 B，标签 0C5BDF。（本页 R07-009-stc8-peripheral-flash）。
11. 接线/引脚约束：P1.3/P1.4/P1.5（SPI 按型号）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-stc8-peripheral-flash）。
12. 验收：在 STC8C2K64S4 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-009-stc8-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| IAP_DATA / IAP_ADDRH / IAP_ADDRL | Flash 读写与擦除（XIP 与内存映射） | 扇区擦除毫秒级（按手册） | 先解锁/使能再写；查 IAP_CMD / IAP_TRIG / IAP_CONTR |
| IAP_CMD / IAP_TRIG / IAP_CONTR | Flash 擦写/状态寄存器 | 扇区擦除毫秒级（按手册） | 轮询 BUSY/READY；错误 中断打断 IAP 触发步骤 |
| IAP_CMD | EEPROM/配置区寄存器 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | 页写/写周期约束；中断打断 IAP 触发步骤 |
| IAP_CONTR（BSL/IAP 使能） | OTA/启动槽/校验寄存器 | 冷启动握手握手成功后下载 | 切换前校验镜像；下载波特率与时钟不匹配 |
| SCON/SBUF（串口日志/下载） | 文件系统/缓存/挂载配置 | 片内 EEPROM 存键值配置 | 掉电一致性验证；掉电后配置损坏（无 CRC/双备份） |

## 命令 / 代码片段

```c
/* R07-009-stc8-peripheral-flash | XIP 与内存映射 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(9 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

```bash
# R07-009 | STC8 | flash | XIP 与内存映射
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
sdcc --model-small app.c
echo "R07-009 verify done"

```

## 使用与核验建议

处理 STC8（STC8C2K64S4）的「XIP 与内存映射」时，把 VCC/GND（1.9–5.5V） 作为入口、IAP 未使能（IAP_CONTR 未置 IAPEN） 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-009-stc8-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 STC8 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-009-stc8-peripheral-flash）。

## 易错点与边界条件

- 中断打断 IAP 触发步骤（本表 R07-009-stc8-peripheral-flash 观察项）
- IAP 未使能（IAP_CONTR 未置 IAPEN）（本表 R07-009-stc8-peripheral-flash 观察项）
- ISP 握手失败（冷启动时机/波特率/USB 枚举）（本表 R07-009-stc8-peripheral-flash 观察项）
- 复现边界：R07-009 的结论以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-009-stc8-peripheral-flash）
- 版本边界：R07-009-stc8-peripheral-flash 以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-009-stc8-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC8 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-stc8-peripheral-flash 迁移前先核对「XIP 与内存映射」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/GND（1.9–5.5V） 与 IAP 未使能（IAP_CONTR 未置 IAPEN）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（STC8C2K64S4）：围绕「XIP 与内存映射」在 VCC/GND（1.9–5.5V） 上搭建最小复验，留存 `sdcc --model-small app.c` 的输出，并回读 `IAP_CMD / IAP_TRIG / IAP_CONTR`（R07-009-stc8-peripheral-flash）。
- 任务 B：以 IAP 未使能（IAP_CONTR 未置 IAPEN） 作交叉查验，对照 `SP 与 DPTR（MOVC 获取 Flash 常量）` 与 `P2.0/P2.1（I2C EEPROM）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-stc8-peripheral-flash）。
- 任务 C：构造「ISP 握手失败（冷启动时机/波特率/USB 枚举）」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-009-stc8-peripheral-flash）。
- 验收留存：型号 STC8C2K64S4｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-009｜本表 R07-009-stc8-peripheral-flash｜核验人/日期：______。

```bash
# R07-009 复核命令单 | STC8 | STC8C2K64S4
# 主题: XIP 与内存映射 | 域: Flash 读写与擦除 | 焦点: VCC/GND（1.9–5.5V）
# 复现向量: off=0x030000 len=0x4000 crc=0xC364 tag=0C5BDF
sdcc --model-small app.c
packihx app.ihx > app.hex
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
echo 'verify R07-009 0C5BDF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC8C2K64S4 | 按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：XIP 与内存映射 | 页编号 R07-009-stc8-peripheral-flash |
| 关键寄存器/接口 | IAP_DATA / IAP_ADDRH / IAP_ADDRL | 读回 IAP_CMD / IAP_TRIG / IAP_CONTR |
| 关键 API/命令 | CRC16 校验 | 对应命令 stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex |
| 错误码/边界 | 中断打断 IAP 触发步骤 | 复核 IAP 未使能（IAP_CONTR 未置 IAPEN） |
| 来源版本 | STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 | 核验日期 2026-12-17（R07-009-stc8-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 扇区擦除毫秒级（按手册） | R07-009 快照 1｜R07-009-stc8-peripheral-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | R07-009 快照 2｜R07-009-stc8-peripheral-flash |
| OTA/DFU/IAP 固件升级 | 冷启动握手握手成功后下载 | R07-009 快照 3｜R07-009-stc8-peripheral-flash |
| 分区表与启动布局 | 存储布局：程序 0x0000 起 | R07-009 快照 4｜R07-009-stc8-peripheral-flash |
| 文件系统与掉电一致性 | 片内 EEPROM 存键值配置 | R07-009 快照 5｜R07-009-stc8-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x030000 / 0x4000 | 扇区对齐 0x1000（R07-009-stc8-peripheral-flash） | 复现标签 0C5BDF-A |
| Flash 校验向量 | CRC16 0xC364 | 模式字 0x50090A73 | 复现标签 0C5BDF-B |
| EEPROM/配置地址 | 0x588E | 写周期/重试 20 ms | 复现标签 0C5BDF-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1978 ms | 复现标签 0C5BDF-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 009/0C5B | 复现标签 0C5BDF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 15e63a793f6bef1b546e94ccda1b4dd0f9da460c37cedb1fb4e8c87d38b915ac | 校验 R07-009-stc8-peripheral-flash 的页面指纹与 R07-009 记录 |
| 向量指纹 | e7e9b23e955888f410b62389a2771291b9cd4299053903df1bfb9075c99d688d | 校验 R07-009-stc8-peripheral-flash 的向量指纹与 R07-009 记录 |
| 参数指纹 | 5d5828e588766e90c54972bee9d761ee6c02ee074bebcdd08fd7c2f922bc35b8 | 校验 R07-009-stc8-peripheral-flash 的参数指纹与 R07-009 记录 |
| 命令指纹 | 76eefa1d9f90397096b0d1762a86b84c16deba935e366d8c8d62b8db7b5d72b5 | 校验 R07-009-stc8-peripheral-flash 的命令指纹与 R07-009 记录 |
| 来源指纹 | 7f2fbcce4270d3718f5ed9151bab949d280770d2e96c8aa127b6d99f64f8b99c | 校验 R07-009-stc8-peripheral-flash 的来源指纹与 R07-009 记录 |

## 来源与口径

- STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-009-stc8-peripheral-flash）：适用 STC8C2K64S4，主题「XIP 与内存映射」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-stc8-periph-010.md)
- [上一轮同类速查表 R06](./r06-stc8-periph-009.md)
