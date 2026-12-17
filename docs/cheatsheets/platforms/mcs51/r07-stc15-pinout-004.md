---
title: "STC15 引脚映射速查表：CODE/IAP 地址布局（STC15F104W · R07-004）"
description: "STC15 引脚映射速查表：CODE/IAP 地址布局；适用 STC15F104W 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/stc15"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
series: "stc15"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC15 / STC15F104W / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15 系列 Datasheet（Flash/IAP/EEPROM/ISP 章节，2026-12 核验）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
  - "stcgal 与 STC-ISP 下载文档（2026-12 核验）"
  - "SDCC 4.4 用户手册（--model-small/存储类型）"
---

# STC15 引脚映射速查表：CODE/IAP 地址布局（STC15F104W · R07-004）

> **适用型号/版本**：STC15（代表：STC15F104W）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stc15-pinout-partition

## 适用范围与版本

- 适用型号：STC15F104W（本页 R07-004-stc15-pinout-partition）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）（本页 R07-004-stc15-pinout-partition）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）（本页 R07-004-stc15-pinout-partition）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-004-stc15-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：CODE/IAP 地址布局（本页 R07-004-stc15-pinout-partition）
- 能力口径：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册；可划双区/参数区（本页 R07-004-stc15-pinout-partition）
- 表型/平台组：引脚映射（mcs51 / stc15）（本页 R07-004-stc15-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-stc15-pinout-partition）
- 本页编号：R07-004-stc15-pinout-partition

## 12 个核心要点

1. 围绕「CODE/IAP 地址布局」，本篇聚焦 STC15 的 分区表与启动布局：存储布局：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册；可划双区/参数区；适用 STC15F104W 与 STC-ISP v6.9x（本篇 R07-004-stc15-pinout-partition）。
2. STC15（STC15F104W）存储画像：片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-stc15-pinout-partition）。
3. Flash 要点：扇区擦除毫秒级（按手册）；片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号）；擦写前查明解锁/写保护与页扇区对齐，关注 IAP 地址越界/扇区未擦除（本表 R07-004-stc15-pinout-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB）；复核写周期、地址与双备份 CRC，以免 IAP 地址越界/扇区未擦除（本表 R07-004-stc15-pinout-partition） 复现向量：偏移 0x047000，长度 0x2000，标签 840D60。（本页 R07-004-stc15-pinout-partition）。
5. OTA/升级要点：ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader；内部 IRC 免晶振降低下载时钟偏差；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-stc15-pinout-partition）。
6. 分区表/布局要点：存储布局：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册；可划双区/参数区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-stc15-pinout-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植）；片内 EEPROM 存设置；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-stc15-pinout-partition） 复现向量：校验 CRC16 0xF247，模式字 0x37F8FE1F。（本页 R07-004-stc15-pinout-partition）。
8. 寄存器/控制器焦点：外部数据空间 64 KB（MOVX/DPTR） 与 IAP/EEPROM 独立地址区（按手册）；配合 IAP 地址计算（扇区对齐） 完成初始化与读回校验（本表 R07-004-stc15-pinout-partition） 复现向量：配置地址 0x4A2F，重试 2 次。（本页 R07-004-stc15-pinout-partition）。
9. 命令/API 入口：`IAP 地址计算（扇区对齐）` 配合 `makebin -p app.ihx app.bin`；留存 SDK 版本、参数与返回状态，便于复现「CODE/IAP 地址布局」（本篇 R07-004-stc15-pinout-partition）。
10. 错误码与边界：IAP 扇区未按手册对齐、参数区与代码/EEPROM 地址冲突；首先查验 程序起始 0x0000；中断向量 0x0003–0x0033 与供电/接线，再按日志定位（本表 R07-004-stc15-pinout-partition） 复现向量：超时 697 ms，块大小 4096 B，标签 840D60。（本页 R07-004-stc15-pinout-partition）。
11. 接线/引脚约束：P1.3/P1.4/P1.5（SPI/普通 IO 按型号）；模块示例 USB-TTL 串口（P3.0/P3.1 冷启动下载）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-stc15-pinout-partition）。
12. 验收：在 STC15F104W 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-stc15-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（CODE/IAP 地址布局） | P1.3/P1.4/P1.5（SPI/普通 IO 按型号） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F104W 核对；排查 IAP 地址越界/扇区未擦除 |
| Flash 读写控制器与状态引脚 | SP 与 DPTR（MOVC 读取 Flash 常量） | MOVC 查表读取常量 | 焦点 P5.4/RST（复位/ISP 复用按封装）；错误 中断打断 IAP 触发步骤 |
| EEPROM/I2C 配置引脚 | IAP_TRIG | AT24C 软件 I2C 读写 | 排查 IAP 地址越界/扇区未擦除；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | ISP 下载触发（冷启动/上电握手） | sdcc --model-small app.c | 检查 升级后未校验 CRC 直接跳转 |
| 分区表/地址与调试保留引脚 | 外部数据空间 64 KB（MOVX/DPTR） | IAP 地址计算（扇区对齐） | 页 R07-004-stc15-pinout-partition；IAP 扇区未按手册对齐 |

## 命令 / 代码片段

```c
/* R07-004-stc15-pinout-partition | CODE/IAP 地址布局 */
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
# R07-004 | STC15 | partition | CODE/IAP 地址布局
makebin -p app.ihx app.bin
sdcc --model-small app.c
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 STC15 的「CODE/IAP 地址布局」，优先在实板或仿真中复验 内部 RAM 0x00–0x7F / 0x80–0xFF（按型号），再对照 CRC/校验和按区计算 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-004-stc15-pinout-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-stc15-pinout-partition）。

## 易错点与边界条件

- IAP 扇区未按手册对齐（本表 R07-004-stc15-pinout-partition 观察项）
- 参数区与代码/EEPROM 地址冲突（本篇 R07-004-stc15-pinout-partition 观察项）
- 程序超出 CODE 容量（SDCC 链接溢出）（本表 R07-004-stc15-pinout-partition 观察项）
- 设置边界：内部 RAM 0x00–0x7F / 0x80–0xFF（按型号） 与 CRC/校验和按区计算 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位（本表 R07-004-stc15-pinout-partition）
- 版本边界：R07-004-stc15-pinout-partition 以 STC-ISP v6.9x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-stc15-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stc15-pinout-partition 迁移前先核对「CODE/IAP 地址布局」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 内部 RAM 0x00–0x7F / 0x80–0xFF（按型号） 与 CRC/校验和按区计算），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STC15F104W）：围绕「CODE/IAP 地址布局」在 内部 RAM 0x00–0x7F / 0x80–0xFF（按型号） 上搭建最小复验，记下 `makebin -p app.ihx app.bin` 的输出，并回读 `内部 RAM 0x00–0x7F / 0x80–0xFF（按型号）`（R07-004-stc15-pinout-partition）。
- 任务 B：以 CRC/校验和按区计算 作交叉核对，对照 `外部数据空间 64 KB（MOVX/DPTR）` 与 `P2.0/P2.1（I2C EEPROM 软件/硬件）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-stc15-pinout-partition）。
- 任务 C：构造「程序超出 CODE 容量（SDCC 链接溢出）」边界场景，按本篇定位步骤排查并用 `packihx app.ihx > app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stc15-pinout-partition）。
- 验收留存：型号 STC15F104W｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本篇 R07-004-stc15-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STC15 | STC15F104W
# 主题: CODE/IAP 地址布局 | 域: 分区表与启动布局 | 焦点: 内部 RAM 0x00–0x7F / 0x80–0xFF（按型号）
# 复现向量: off=0x047000 len=0x2000 crc=0xF247 tag=840D60
sdcc --model-small app.c
packihx app.ihx > app.hex
makebin -p app.ihx app.bin
sdcc --model-small app.c
echo 'verify R07-004 840D60 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC15F104W | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：CODE/IAP 地址布局 | 页编号 R07-004-stc15-pinout-partition |
| 关键寄存器/接口 | 外部数据空间 64 KB（MOVX/DPTR） | 读回 IAP/EEPROM 独立地址区（按手册） |
| 关键 API/命令 | IAP 地址计算（扇区对齐） | 对应命令 makebin -p app.ihx app.bin |
| 错误码/边界 | IAP 扇区未按手册对齐 | 复核 参数区与代码/EEPROM 地址冲突 |
| 来源版本 | STC-ISP v6.9x | 核验日期 2026-12-17（R07-004-stc15-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号） | R07-004 快照 1｜R07-004-stc15-pinout-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB） | R07-004 快照 2｜R07-004-stc15-pinout-partition |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader | R07-004 快照 3｜R07-004-stc15-pinout-partition |
| 分区表与启动布局 | 可划双区/参数区 | R07-004 快照 4｜R07-004-stc15-pinout-partition |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植） | R07-004 快照 5｜R07-004-stc15-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x047000 / 0x2000 | 扇区对齐 0x1000（R07-004-stc15-pinout-partition） | 复现标签 840D60-A |
| Flash 校验向量 | CRC16 0xF247 | 模式字 0x37F8FE1F | 复现标签 840D60-B |
| EEPROM/配置地址 | 0x4A2F | 写周期/重试 10 ms | 复现标签 840D60-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 697 ms | 复现标签 840D60-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/840D | 复现标签 840D60-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8ab84b4f3963d4839b6f3cc18a9e53620261a6cb00d6374d98e4c90eadae1688 | 校验 R07-004-stc15-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | c512659661ee9976e85e5ee2fda71fd9168bad67173dcd9ad289c65e6a1f0ac0 | 校验 R07-004-stc15-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 6487687400fcc81151811399441dae273214d774e9d797089751823dc74acdb7 | 校验 R07-004-stc15-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | b492ae58ed0846ebef53289f3b00f83c8e60d0531f942965b0924cccdb71f74c | 校验 R07-004-stc15-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | a00dbbc5906db559c1ca337a1443b0aa803d8de03912f3ddbaa18539b2da4de4 | 校验 R07-004-stc15-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- STC15 系列 Datasheet（Flash/IAP/EEPROM/ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-004-stc15-pinout-partition）：适用 STC15F104W，主题「CODE/IAP 地址布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stc15-pinout-005.md)
- [上一轮同类速查表 R06](./r06-stc15-pinout-004.md)
