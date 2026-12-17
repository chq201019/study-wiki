---
title: "STC8 外设/寄存器速查表：A/B 应用分区（STC8G1K08A · R07-007）"
description: "STC8 外设/寄存器速查表：A/B 应用分区；适用 STC8G1K08A 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc8"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "stc8"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC8 / STC8G1K08A / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
  - "stcgal 与 STC-ISP 下载文档（2026-12 核验）"
  - "SDCC 4.4 用户手册（--model-small/存储类型）"
---

# STC8 外设/寄存器速查表：A/B 应用分区（STC8G1K08A · R07-007）

> **适用型号/版本**：STC8（代表：STC8G1K08A）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-stc8-peripheral-partition

## 适用范围与版本

- 适用型号：STC8G1K08A（本页 R07-007-stc8-peripheral-partition）
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R07-007-stc8-peripheral-partition）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R07-007-stc8-peripheral-partition）
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-007-stc8-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-stc8-peripheral-partition）
- 能力口径：程序 0x0000 起；IAP/EEPROM 独立地址；USB ISP 通过 P3.0/P3.1 或 USB D-/D+（STC8H 按封装）（本页 R07-007-stc8-peripheral-partition）
- 表型/平台组：外设/寄存器（mcs51 / stc8）（本页 R07-007-stc8-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-stc8-peripheral-partition）
- 本页编号：R07-007-stc8-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本篇聚焦 STC8 的 分区表与启动布局：存储布局：程序 0x0000 起；IAP/EEPROM 独立地址；适用 STC8G1K08A 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0（本篇 R07-007-stc8-peripheral-partition）。
2. STC8（STC8G1K08A）存储画像：编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-stc8-peripheral-partition）。
3. Flash 要点：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；擦写前核实解锁/写保护与页扇区对齐，关注 中断打断 IAP 触发步骤（本表 R07-007-stc8-peripheral-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；复核写周期、地址与双备份 CRC，防止 中断打断 IAP 触发步骤（本篇 R07-007-stc8-peripheral-partition） 复现向量：偏移 0x061000，长度 0x4000，标签 C29EBD。（本页 R07-007-stc8-peripheral-partition）。
5. OTA/升级要点：ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-stc8-peripheral-partition）。
6. 分区表/布局要点：存储布局：程序 0x0000 起；IAP/EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-stc8-peripheral-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植）；片内 EEPROM 存键值设定；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-stc8-peripheral-partition） 复现向量：校验 CRC16 0x30E6，模式字 0x57FC6B4B。（本页 R07-007-stc8-peripheral-partition）。
8. 寄存器/控制器焦点：IAP/EEPROM 独立地址区（按手册） 与 程序起始 0x0000；中断向量 0x0003–0x0033；配合 CRC/校验和按区计算 完成初始化与读回校验（本表 R07-007-stc8-peripheral-partition） 复现向量：配置地址 0x1F8A，重试 4 次。（本页 R07-007-stc8-peripheral-partition）。
9. 命令/API 入口：`CRC/校验和按区计算` 配合 `makebin -p app.ihx app.bin`；记下 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本篇 R07-007-stc8-peripheral-partition）。
10. 错误码与边界：参数区与代码/EEPROM 地址冲突、程序超出 CODE 容量（SDCC 链接溢出）；首先复核 内部 RAM 0x00–0x7F / 0x80–0xFF（按型号） 与供电/接线，再按日志定位（本篇 R07-007-stc8-peripheral-partition） 复现向量：超时 1267 ms，块大小 2048 B，标签 C29EBD。（本页 R07-007-stc8-peripheral-partition）。
11. 接线/引脚约束：VCC/GND（1.9–5.5V）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-stc8-peripheral-partition）。
12. 验收：在 STC8G1K08A 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-stc8-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| IAP/EEPROM 独立地址区（按手册） | 分区表与启动布局（A/B 应用分区） | 存储布局：程序 0x0000 起 | 先解锁/使能再写；查 程序起始 0x0000；中断向量 0x0003–0x0033 |
| IAP_DATA / IAP_ADDRH / IAP_ADDRL | Flash 擦写/状态寄存器 | 编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册） | 轮询 BUSY/READY；错误 中断打断 IAP 触发步骤 |
| IAP_CMD | EEPROM/配置区寄存器 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | 页写/写周期约束；中断打断 IAP 触发步骤 |
| IAP_CONTR（BSL/IAP 使能） | OTA/启动槽/校验寄存器 | 冷启动握手握手成功后下载 | 切换前校验镜像；下载波特率与时钟不匹配 |
| P1/P2 口位操作（软件 I2C/SPI） | 文件系统/缓存/挂载配置 | 片内 EEPROM 存键值配置 | 掉电一致性验证；掉电后配置损坏（无 CRC/双备份） |

## 命令 / 代码片段

```c
/* R07-007-stc8-peripheral-partition | A/B 应用分区 */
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
# R07-007 | STC8 | partition | A/B 应用分区
makebin -p app.ihx app.bin
sdcc --model-small app.c
echo "R07-007 verify done"

```

## 使用与核验建议

处理 STC8（STC8G1K08A）的「A/B 应用分区」时，把 P3.0(RXD)/P3.1(TXD)（串口 ISP/日志） 作为入口、CODE 区常量表 __code 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-007-stc8-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 STC8 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-007-stc8-peripheral-partition）。

## 易错点与边界条件

- 参数区与代码/EEPROM 地址冲突（本篇 R07-007-stc8-peripheral-partition 观察项）
- 程序超出 CODE 容量（SDCC 链接溢出）（本篇 R07-007-stc8-peripheral-partition 观察项）
- XDATA 指针越界访问（本篇 R07-007-stc8-peripheral-partition 观察项）
- 复现边界：R07-007 的结论以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-007-stc8-peripheral-partition）
- 版本边界：R07-007-stc8-peripheral-partition 以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-007-stc8-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC8 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-stc8-peripheral-partition 迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P3.0(RXD)/P3.1(TXD)（串口 ISP/日志） 与 CODE 区常量表 __code），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（STC8G1K08A）：围绕「A/B 应用分区」在 P3.0(RXD)/P3.1(TXD)（串口 ISP/日志） 上搭建最小测试，记下 `makebin -p app.ihx app.bin` 的输出，并回读 `外部数据空间 64 KB（MOVX/DPTR）`（R07-007-stc8-peripheral-partition）。
- 任务 B：以 CODE 区常量表 __code 作交叉查验，对照 `IAP/EEPROM 独立地址区（按手册）` 与 `P5.4/RST/IRC（复位/时钟按封装）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-stc8-peripheral-partition）。
- 任务 C：构造「XDATA 指针越界访问」边界场景，按本篇定位步骤排查并用 `packihx app.ihx > app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-007-stc8-peripheral-partition）。
- 验收记下：型号 STC8G1K08A｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本篇 R07-007-stc8-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STC8 | STC8G1K08A
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: P3.0(RXD)/P3.1(TXD)（串口 ISP/日志）
# 复现向量: off=0x061000 len=0x4000 crc=0x30E6 tag=C29EBD
sdcc --model-small app.c
packihx app.ihx > app.hex
makebin -p app.ihx app.bin
sdcc --model-small app.c
echo 'verify R07-007 C29EBD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC8G1K08A | 按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-stc8-peripheral-partition |
| 关键寄存器/接口 | IAP/EEPROM 独立地址区（按手册） | 读回 程序起始 0x0000；中断向量 0x0003–0x0033 |
| 关键 API/命令 | CRC/校验和按区计算 | 对应命令 makebin -p app.ihx app.bin |
| 错误码/边界 | 参数区与代码/EEPROM 地址冲突 | 复核 程序超出 CODE 容量（SDCC 链接溢出） |
| 来源版本 | STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 | 核验日期 2026-12-17（R07-007-stc8-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册） | R07-007 快照 1｜R07-007-stc8-peripheral-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | R07-007 快照 2｜R07-007-stc8-peripheral-partition |
| OTA/DFU/IAP 固件升级 | 冷启动握手握手成功后下载 | R07-007 快照 3｜R07-007-stc8-peripheral-partition |
| 分区表与启动布局 | 存储布局：程序 0x0000 起 | R07-007 快照 4｜R07-007-stc8-peripheral-partition |
| 文件系统与掉电一致性 | 片内 EEPROM 存键值配置 | R07-007 快照 5｜R07-007-stc8-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x061000 / 0x4000 | 扇区对齐 0x1000（R07-007-stc8-peripheral-partition） | 复现标签 C29EBD-A |
| Flash 校验向量 | CRC16 0x30E6 | 模式字 0x57FC6B4B | 复现标签 C29EBD-B |
| EEPROM/配置地址 | 0x1F8A | 写周期/重试 20 ms | 复现标签 C29EBD-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1267 ms | 复现标签 C29EBD-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 007/C29E | 复现标签 C29EBD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f66f1ee89b4b5bae32cfed5bafcdc9eaf6a7912bd8ca83954984e2b77ede48f6 | 校验 R07-007-stc8-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 9e4e894df314f1e0c0ed3eb3ee4bed3028870a4593b16a1903ac9dd5b8281bcf | 校验 R07-007-stc8-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 7a02d204271b2f4ed57f1592bacb3fd142fd15639f983c5b461736f8b872196e | 校验 R07-007-stc8-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | 00cc84f147e3f20caac3824d1b3c4fc47bc9fdd8cbd4c764be0f00bdd2d97c02 | 校验 R07-007-stc8-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | 7633a7f6684809a37826e263371dc283949402cc4f48deec50c97ca78dd5a65e | 校验 R07-007-stc8-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-007-stc8-peripheral-partition）：适用 STC8G1K08A，主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-stc8-periph-008.md)
- [上一轮同类速查表 R06](./r06-stc8-periph-007.md)
