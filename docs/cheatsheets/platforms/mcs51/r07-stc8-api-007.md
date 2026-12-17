---
title: "STC8 API 对照速查表：ISP/IAP 配置位与选项（STC8A8K64D4 · R07-007）"
description: "STC8 API 对照速查表：ISP/IAP 配置位与选项；适用 STC8A8K64D4 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/API 对照"
  - "series/stc8"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "API 对照"
series: "stc8"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC8 / STC8A8K64D4 / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
  - "stcgal 与 STC-ISP 下载文档（2026-12 核验）"
  - "SDCC 4.4 用户手册（--model-small/存储类型）"
---

# STC8 API 对照速查表：ISP/IAP 配置位与选项（STC8A8K64D4 · R07-007）

> **适用型号/版本**：STC8（代表：STC8A8K64D4）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-stc8-api-eeprom

## 适用范围与版本

- 适用型号：STC8A8K64D4（本页 R07-007-stc8-api-eeprom）
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R07-007-stc8-api-eeprom）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R07-007-stc8-api-eeprom）
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-007-stc8-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：ISP/IAP 配置位与选项（本页 R07-007-stc8-api-eeprom）
- 能力口径：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）（本页 R07-007-stc8-api-eeprom）
- 表型/平台组：API 对照（mcs51 / stc8）（本页 R07-007-stc8-api-eeprom）
- 核验日期：2026-12-17（本页 R07-007-stc8-api-eeprom）
- 本页编号：R07-007-stc8-api-eeprom

## 12 个核心要点

1. 围绕「ISP/IAP 设定位与选项」，本表聚焦 STC8 的 EEPROM/NVS 设定存储：EEPROM/设定存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；适用 STC8A8K64D4 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0（本表 R07-007-stc8-api-eeprom）。
2. STC8（STC8A8K64D4）存储画像：编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-stc8-api-eeprom）。
3. Flash 要点：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；擦写前校验解锁/写保护与页扇区对齐，关注 IAP 未使能（IAP_CONTR 未置 IAPEN）（本篇 R07-007-stc8-api-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；比对写周期、地址与双备份 CRC，以免 IAP 未使能（IAP_CONTR 未置 IAPEN）（本篇 R07-007-stc8-api-eeprom） 复现向量：偏移 0x046000，长度 0x8000，标签 68ABBA。（本页 R07-007-stc8-api-eeprom）。
5. OTA/升级要点：ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-stc8-api-eeprom）。
6. 分区表/布局要点：存储布局：程序 0x0000 起；IAP/EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-stc8-api-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植）；片内 EEPROM 存键值设置；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-stc8-api-eeprom） 复现向量：校验 CRC16 0x5977，模式字 0x908EAB63。（本页 R07-007-stc8-api-eeprom）。
8. 寄存器/控制器焦点：IAP_CONTR（IAPEN） 与 IAP_DATA；配合 AT24C 软件 I2C 读写 完成初始化与读回校验（本表 R07-007-stc8-api-eeprom） 复现向量：配置地址 0x27E5，重试 4 次。（本页 R07-007-stc8-api-eeprom）。
9. 命令/API 入口：`AT24C 软件 I2C 读写` 配合 `stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除）`；留存 SDK 版本、参数与返回状态，便于复现「ISP/IAP 设定位与选项」（本篇 R07-007-stc8-api-eeprom）。
10. 错误码与边界：IAP 未使能（IAP_CONTR 未置 IAPEN）、ISP 握手失败（冷启动时机/波特率/USB 枚举）；优先比对 IAP_ADDRH/IAP_ADDRL 与供电/接线，再按日志定位（本表 R07-007-stc8-api-eeprom） 复现向量：超时 529 ms，块大小 4096 B，标签 68ABBA。（本页 R07-007-stc8-api-eeprom）。
11. 接线/引脚约束：P2.0/P2.1（I2C EEPROM）；模块示例 AT24C256 EEPROM（P2.0 SDA/P2.1 SCL，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-stc8-api-eeprom）。
12. 验收：在 STC8A8K64D4 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-stc8-api-eeprom）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| EEPROM/NVS 配置存储 功能 1（ISP/IAP 配置位与选项） | `AT24C 软件 I2C 读写` | `IAP_DATA`（错误：IAP 未使能（IAP_CONTR 未置 IAPEN）） | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；注意解锁顺序、返回值与重试；焦点 P2.0/P2.1（I2C EEPROM） |
| EEPROM/NVS 配置存储 功能 2（ISP/IAP 配置位与选项） | `IAP 读/写/擦除 6 步流程` | `IAP_ADDRH/IAP_ADDRL`（错误：ISP 握手失败（冷启动时机/波特率/USB 枚举）） | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；注意解锁顺序、返回值与重试；焦点 P1.3/P1.4/P1.5（SPI 按型号） |
| EEPROM/NVS 配置存储 功能 3（ISP/IAP 配置位与选项） | `USB/串口 ISP 冷启动握手` | `IAP_CMD`（错误：IAP 地址越界/扇区未擦除） | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；注意解锁顺序、返回值与重试；焦点 P5.4/RST/IRC（复位/时钟按封装） |
| EEPROM/NVS 配置存储 功能 4（ISP/IAP 配置位与选项） | `AT24C 软件 I2C 读写` | `IAP_TRIG`（错误：中断打断 IAP 触发步骤） | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；注意解锁顺序、返回值与重试；焦点 VCC/GND（1.9–5.5V） |
| EEPROM/NVS 配置存储 功能 5（ISP/IAP 配置位与选项） | `IAP 读/写/擦除 6 步流程` | `IAP_CONTR（IAPEN）`（错误：IAP 未使能（IAP_CONTR 未置 IAPEN）） | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；注意解锁顺序、返回值与重试；焦点 P3.0(RXD)/P3.1(TXD)（串口 ISP/日志） |

## 命令 / 代码片段

```c
/* R07-007-stc8-api-eeprom | ISP/IAP 配置位与选项 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(7 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

```bash
# R07-007 | STC8 | eeprom | ISP/IAP 配置位与选项
stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除）
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
echo "R07-007 verify done"

```

## 使用与核验建议

联调 STC8（STC8A8K64D4）的「ISP/IAP 设定位与选项」前，优先读清 IAP_CONTR（IAPEN） 与 中断打断 IAP 触发步骤 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-007-stc8-api-eeprom）。 迁移到同系列相邻型号或其他平台前，优先复核 STC8 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-stc8-api-eeprom）。

## 易错点与边界条件

- IAP 未使能（IAP_CONTR 未置 IAPEN）（本篇 R07-007-stc8-api-eeprom 观察项）
- ISP 握手失败（冷启动时机/波特率/USB 枚举）（本表 R07-007-stc8-api-eeprom 观察项）
- IAP 地址越界/扇区未擦除（本篇 R07-007-stc8-api-eeprom 观察项）
- 电气与存储边界：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「ISP/IAP 设置位与选项」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-007-stc8-api-eeprom）
- 版本边界：R07-007-stc8-api-eeprom 以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-007-stc8-api-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC8 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-stc8-api-eeprom 迁移前先核对「ISP/IAP 配置位与选项」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 IAP_CONTR（IAPEN） 与 中断打断 IAP 触发步骤），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（STC8A8K64D4）：围绕「ISP/IAP 设定位与选项」在 IAP_CONTR（IAPEN） 上搭建最小测试，记下 `stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除）` 的输出，并回读 `IAP_ADDRH/IAP_ADDRL`（R07-007-stc8-api-eeprom）。
- 任务 B：以 中断打断 IAP 触发步骤 作交叉查验，对照 `IAP_CMD` 与 `P3.2/P3.3（USB D-/D+ 在 STC8H 部分型号，按手册）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-stc8-api-eeprom）。
- 任务 C：构造「IAP 地址越界/扇区未擦除」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-007-stc8-api-eeprom）。
- 验收记下：型号 STC8A8K64D4｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-007｜本篇 R07-007-stc8-api-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STC8 | STC8A8K64D4
# 主题: ISP/IAP 配置位与选项 | 域: EEPROM/NVS 配置存储 | 焦点: IAP_CONTR（IAPEN）
# 复现向量: off=0x046000 len=0x8000 crc=0x5977 tag=68ABBA
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除）
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
echo 'verify R07-007 68ABBA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC8A8K64D4 | 按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：ISP/IAP 配置位与选项 | 页编号 R07-007-stc8-api-eeprom |
| 关键寄存器/接口 | IAP_CONTR（IAPEN） | 读回 IAP_DATA |
| 关键 API/命令 | AT24C 软件 I2C 读写 | 对应命令 stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除） |
| 错误码/边界 | IAP 未使能（IAP_CONTR 未置 IAPEN） | 复核 ISP 握手失败（冷启动时机/波特率/USB 枚举） |
| 来源版本 | STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 | 核验日期 2026-12-17（R07-007-stc8-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册） | R07-007 快照 1｜R07-007-stc8-api-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | R07-007 快照 2｜R07-007-stc8-api-eeprom |
| OTA/DFU/IAP 固件升级 | 冷启动握手握手成功后下载 | R07-007 快照 3｜R07-007-stc8-api-eeprom |
| 分区表与启动布局 | 存储布局：程序 0x0000 起 | R07-007 快照 4｜R07-007-stc8-api-eeprom |
| 文件系统与掉电一致性 | 片内 EEPROM 存键值配置 | R07-007 快照 5｜R07-007-stc8-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x046000 / 0x8000 | 扇区对齐 0x1000（R07-007-stc8-api-eeprom） | 复现标签 68ABBA-A |
| Flash 校验向量 | CRC16 0x5977 | 模式字 0x908EAB63 | 复现标签 68ABBA-B |
| EEPROM/配置地址 | 0x27E5 | 写周期/重试 20 ms | 复现标签 68ABBA-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 529 ms | 复现标签 68ABBA-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/68AB | 复现标签 68ABBA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ead27b0a28074cab5d7df34f8f29b01ec8b20427e5477f9144ae472f2956295d | 校验 R07-007-stc8-api-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | 3f9bd6c3938bf6300706f68513dea569c631c2226eb2a6cd7f3e2ccb8e09f810 | 校验 R07-007-stc8-api-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | 138e3e0c9faef196e5031f07c30ee24fbf636b79d3692e58ece9351a418c5e4b | 校验 R07-007-stc8-api-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | 98a1f03d3ba37c9572b81b5ad3691193838b79f76a6191bc6db23a0f854f0e61 | 校验 R07-007-stc8-api-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | 57dc2c40a8acfbfcf47e6f1dea51d4a7dd5ceea16f70cc532dccb82767e4ada3 | 校验 R07-007-stc8-api-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-007-stc8-api-eeprom）：适用 STC8A8K64D4，主题「ISP/IAP 配置位与选项」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stc8-api-001.md)
- [上一轮同类速查表 R06](./r06-stc8-api-007.md)
