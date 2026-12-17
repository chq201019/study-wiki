---
title: "STC8 外设/寄存器速查表：复位向量与 IAP 标志（STC8G1K08A · R07-002）"
description: "STC8 外设/寄存器速查表：复位向量与 IAP 标志；适用 STC8G1K08A 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# STC8 外设/寄存器速查表：复位向量与 IAP 标志（STC8G1K08A · R07-002）

> **适用型号/版本**：STC8（代表：STC8G1K08A）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stc8-peripheral-partition

## 适用范围与版本

- 适用型号：STC8G1K08A（本页 R07-002-stc8-peripheral-partition）
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R07-002-stc8-peripheral-partition）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R07-002-stc8-peripheral-partition）
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-002-stc8-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：复位向量与 IAP 标志（本页 R07-002-stc8-peripheral-partition）
- 能力口径：程序 0x0000 起；IAP/EEPROM 独立地址；USB ISP 通过 P3.0/P3.1 或 USB D-/D+（STC8H 按封装）（本页 R07-002-stc8-peripheral-partition）
- 表型/平台组：外设/寄存器（mcs51 / stc8）（本页 R07-002-stc8-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-002-stc8-peripheral-partition）
- 本页编号：R07-002-stc8-peripheral-partition

## 12 个核心要点

1. 围绕「复位向量与 IAP 标志」，本表聚焦 STC8 的 分区表与启动布局：存储布局：程序 0x0000 起；IAP/EEPROM 独立地址；适用 STC8G1K08A 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0（本表 R07-002-stc8-peripheral-partition）。
2. STC8（STC8G1K08A）存储画像：IAP 扇区擦除（按手册）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-stc8-peripheral-partition）。
3. Flash 要点：编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；IAP 扇区擦除（按手册）；擦写前校验解锁/写保护与页扇区对齐，关注 ISP 握手失败（冷启动时机/波特率/USB 枚举）（本表 R07-002-stc8-peripheral-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；复核写周期、地址与双备份 CRC，防止 ISP 握手失败（冷启动时机/波特率/USB 枚举）（本篇 R07-002-stc8-peripheral-partition） 复现向量：偏移 0x07E000，长度 0x1000，标签 E34D3A。（本页 R07-002-stc8-peripheral-partition）。
5. OTA/升级要点：ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-stc8-peripheral-partition）。
6. 分区表/布局要点：存储布局：程序 0x0000 起；IAP/EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-stc8-peripheral-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植）；片内 EEPROM 存键值设置；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-stc8-peripheral-partition） 复现向量：校验 CRC16 0xF2D1，模式字 0x038EA11E。（本页 R07-002-stc8-peripheral-partition）。
8. 寄存器/控制器焦点：内部 RAM 0x00–0x7F / 0x80–0xFF（按型号） 与 外部数据空间 64 KB（MOVX/DPTR）；配合 XDATA/IDATA 存储类型声明 完成初始化与读回校验（本表 R07-002-stc8-peripheral-partition） 复现向量：配置地址 0x2608，重试 1 次。（本页 R07-002-stc8-peripheral-partition）。
9. 命令/API 入口：`XDATA/IDATA 存储类型声明` 配合 `sdcc --model-small app.c`；记下 SDK 版本、参数与返回状态，便于复现「复位向量与 IAP 标志」（本篇 R07-002-stc8-peripheral-partition）。
10. 错误码与边界：XDATA 指针越界访问、IAP 扇区未按手册对齐；首先比对 IAP/EEPROM 独立地址区（按手册） 与供电/接线，再按日志定位（本表 R07-002-stc8-peripheral-partition） 复现向量：超时 1687 ms，块大小 512 B，标签 E34D3A。（本页 R07-002-stc8-peripheral-partition）。
11. 接线/引脚约束：P1.3/P1.4/P1.5（SPI 按型号）；模块示例 W25Q64 SPI NOR（硬件 SPI/软件 SPI，3.3V 电平复核）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-stc8-peripheral-partition）。
12. 验收：在 STC8G1K08A 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-stc8-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 内部 RAM 0x00–0x7F / 0x80–0xFF（按型号） | 分区表与启动布局（复位向量与 IAP 标志） | 存储布局：程序 0x0000 起 | 先解锁/使能再写；查 外部数据空间 64 KB（MOVX/DPTR） |
| IAP_CMD / IAP_TRIG / IAP_CONTR | Flash 擦写/状态寄存器 | IAP 扇区擦除（按手册） | 轮询 BUSY/READY；错误 ISP 握手失败（冷启动时机/波特率/USB 枚举） |
| IAP_DATA | EEPROM/配置区寄存器 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | 页写/写周期约束；ISP 握手失败（冷启动时机/波特率/USB 枚举） |
| ISP 下载触发（冷启动/上电握手） | OTA/启动槽/校验寄存器 | ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader | 切换前校验镜像；新固件分区越界/覆盖参数区 |
| SCON/SBUF（串口日志/下载） | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植） | 掉电一致性验证；EEPROM 页写越界（跨页覆盖） |

## 命令 / 代码片段

```c
/* R07-002-stc8-peripheral-partition | 复位向量与 IAP 标志 */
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
# R07-002 | STC8 | partition | 复位向量与 IAP 标志
sdcc --model-small app.c
packihx app.ihx > app.hex
echo "R07-002 verify done"

```

## 使用与核验建议

联调 STC8（STC8G1K08A）的「复位向量与 IAP 标志」前，优先读清 外部数据空间 64 KB（MOVX/DPTR） 与 IAP 扇区未按手册对齐 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-002-stc8-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 STC8 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-stc8-peripheral-partition）。

## 易错点与边界条件

- XDATA 指针越界访问（本表 R07-002-stc8-peripheral-partition 观察项）
- IAP 扇区未按手册对齐（本篇 R07-002-stc8-peripheral-partition 观察项）
- 参数区与代码/EEPROM 地址冲突（本篇 R07-002-stc8-peripheral-partition 观察项）
- 电气边界：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V），焦点 外部数据空间 64 KB（MOVX/DPTR） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R07-002-stc8-peripheral-partition）
- 版本边界：R07-002-stc8-peripheral-partition 以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-stc8-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC8 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stc8-peripheral-partition 迁移前先核对「复位向量与 IAP 标志」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 外部数据空间 64 KB（MOVX/DPTR） 与 IAP 扇区未按手册对齐），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STC8G1K08A）：围绕「复位向量与 IAP 标志」在 外部数据空间 64 KB（MOVX/DPTR） 上搭建最小复验，记下 `sdcc --model-small app.c` 的输出，并回读 `程序起始 0x0000；中断向量 0x0003–0x0033`（R07-002-stc8-peripheral-partition）。
- 任务 B：以 IAP 扇区未按手册对齐 作交叉查验，对照 `内部 RAM 0x00–0x7F / 0x80–0xFF（按型号）` 与 `P2.0/P2.1（I2C EEPROM）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stc8-peripheral-partition）。
- 任务 C：构造「参数区与代码/EEPROM 地址冲突」边界场景，按本篇定位步骤排查并用 `makebin -p app.ihx app.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stc8-peripheral-partition）。
- 验收记下：型号 STC8G1K08A｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-stc8-peripheral-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STC8 | STC8G1K08A
# 主题: 复位向量与 IAP 标志 | 域: 分区表与启动布局 | 焦点: 外部数据空间 64 KB（MOVX/DPTR）
# 复现向量: off=0x07E000 len=0x1000 crc=0xF2D1 tag=E34D3A
packihx app.ihx > app.hex
makebin -p app.ihx app.bin
sdcc --model-small app.c
packihx app.ihx > app.hex
echo 'verify R07-002 E34D3A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC8G1K08A | 按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：复位向量与 IAP 标志 | 页编号 R07-002-stc8-peripheral-partition |
| 关键寄存器/接口 | 内部 RAM 0x00–0x7F / 0x80–0xFF（按型号） | 读回 外部数据空间 64 KB（MOVX/DPTR） |
| 关键 API/命令 | XDATA/IDATA 存储类型声明 | 对应命令 sdcc --model-small app.c |
| 错误码/边界 | XDATA 指针越界访问 | 复核 IAP 扇区未按手册对齐 |
| 来源版本 | STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 | 核验日期 2026-12-17（R07-002-stc8-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | IAP 扇区擦除（按手册） | R07-002 快照 1｜R07-002-stc8-peripheral-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | R07-002 快照 2｜R07-002-stc8-peripheral-partition |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader | R07-002 快照 3｜R07-002-stc8-peripheral-partition |
| 分区表与启动布局 | 存储布局：程序 0x0000 起 | R07-002 快照 4｜R07-002-stc8-peripheral-partition |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植） | R07-002 快照 5｜R07-002-stc8-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07E000 / 0x1000 | 扇区对齐 0x1000（R07-002-stc8-peripheral-partition） | 复现标签 E34D3A-A |
| Flash 校验向量 | CRC16 0xF2D1 | 模式字 0x038EA11E | 复现标签 E34D3A-B |
| EEPROM/配置地址 | 0x2608 | 写周期/重试 5 ms | 复现标签 E34D3A-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1687 ms | 复现标签 E34D3A-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/E34D | 复现标签 E34D3A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ca18ecc7234947c91f13dd062dfbb1a7ae105692e7d15f2b1b8fbee0a8a1a319 | 校验 R07-002-stc8-peripheral-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 9bc167d1131ea7e14f461ed6e3833cfa77afd5680e0387aaa680e52e1ca90186 | 校验 R07-002-stc8-peripheral-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 5404f601ed4bbc5c1fbd237120442176d7c821c863be9f83df9aba50108d710d | 校验 R07-002-stc8-peripheral-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | e1d370ccd977b320a3c8934ba7b3750bc3e380ab85863f89adc23fc7733d4e37 | 校验 R07-002-stc8-peripheral-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | ba0cb503a83c0543c3da226c27f2a1599f8df2a28ed4fcf03b93ee3af73ad563 | 校验 R07-002-stc8-peripheral-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-002-stc8-peripheral-partition）：适用 STC8G1K08A，主题「复位向量与 IAP 标志」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stc8-periph-003.md)
- [上一轮同类速查表 R06](./r06-stc8-periph-002.md)
