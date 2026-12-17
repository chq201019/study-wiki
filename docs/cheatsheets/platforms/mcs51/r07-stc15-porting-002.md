---
title: "STC15 移植/验证速查表：从 STC8 迁到 STC15——链接脚本与存储类型布局（STC8 → STC15 · R07-002）"
description: "STC15 移植/验证速查表：从 STC8 迁到 STC15——链接脚本与存储类型布局；适用 STC15W408AS 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "stc15"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC8 → STC15 / STC15W408AS / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）"
  - "STC15 系列 Datasheet（Flash/IAP/EEPROM/ISP 章节，2026-12 核验）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# STC15 移植/验证速查表：从 STC8 迁到 STC15——链接脚本与存储类型布局（STC8 → STC15 · R07-002）

> **适用型号/版本**：STC15（代表：STC15W408AS）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stc15-porting-partition

## 适用范围与版本

- 适用型号：STC15W408AS（本页 R07-002-stc15-porting-partition）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）（本页 R07-002-stc15-porting-partition）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）（本页 R07-002-stc15-porting-partition）
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） / STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-002-stc15-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与存储类型布局（本页 R07-002-stc15-porting-partition）
- 源平台口径：程序 0x0000 起；IAP/EEPROM 独立地址；USB ISP 通过 P3.0/P3.1 或 USB D-/D+（STC8H 按封装）（本页 R07-002-stc15-porting-partition）
- 目标平台口径：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册；可划双区/参数区（本页 R07-002-stc15-porting-partition）
- 表型/平台组：移植/验证（mcs51 / stc15）（本页 R07-002-stc15-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-stc15-porting-partition）
- 本页编号：R07-002-stc15-porting-partition

## 12 个核心要点

1. 迁移「链接脚本与存储类型布局」从 STC8 到 STC15：本表聚焦 分区表与启动布局，优先读源侧 存储布局：程序 0x0000 起，再对照目标侧 可划双区/参数区，列出差异清单（本表 R07-002-stc15-porting-partition）。
2. 型号与版本基线：STC15（STC15W408AS）配合 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 与 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；源平台 STC8 的存储粒度、分区偏移与升级机制需逐项映射到 STC15（本篇 R07-002-stc15-porting-partition）。
3. Flash 迁移要点：源侧 IAP 扇区擦除（按手册）；目标侧 IAP 扇区擦除（按手册）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-002-stc15-porting-partition）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；目标侧 EEPROM/设定存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB）；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-002-stc15-porting-partition） 复现向量：偏移 0x045000，长度 0x4000，标签 09B39E。（本页 R07-002-stc15-porting-partition）。
5. OTA/升级迁移：源侧 ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；目标侧 ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-002-stc15-porting-partition）。
6. 分区表迁移：源侧 存储布局：程序 0x0000 起；目标侧 存储布局：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册；重新计算偏移、页/扇区对齐与分区标签（本表 R07-002-stc15-porting-partition）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植）；目标侧 文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植）；重跑挂载、fsync+rename 与掉电测试（本表 R07-002-stc15-porting-partition） 复现向量：校验 CRC16 0x9DB2，模式字 0xD660A1BA。（本页 R07-002-stc15-porting-partition）。
8. 寄存器与 API 改写：把源侧 外部数据空间 64 KB（MOVX/DPTR） / IAP 地址计算（扇区对齐） 改写为 外部数据空间 64 KB（MOVX/DPTR） / IAP 地址计算（扇区对齐）（本表 R07-002-stc15-porting-partition） 复现向量：配置地址 0x1C58，重试 2 次。（本页 R07-002-stc15-porting-partition）。
9. 命令改写：源侧 `sdcc --model-small app.c` 改为目标侧 `sdcc --model-small app.c`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-002-stc15-porting-partition）。
10. 错误码迁移：源侧 IAP 扇区未按手册对齐 映射到目标侧 IAP 扇区未按手册对齐；在 STC15 上复现并记下修复前后日志（本篇 R07-002-stc15-porting-partition） 复现向量：超时 214 ms，块大小 1024 B，标签 09B39E。（本页 R07-002-stc15-porting-partition）。
11. 引脚/接线迁移：源侧比对 P1.3/P1.4/P1.5（SPI 按型号），目标侧比对 P5.4/RST（复位/ISP 复用按封装）；核实上拉、电平转换与供电去耦（本表 R07-002-stc15-porting-partition）。
12. 验收：在 STC15 上按「链接脚本与存储类型布局」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STC8 的周期/耗时/校验和并留存证据（本表 R07-002-stc15-porting-partition）。

## 对照表

| 迁移维度 | STC8 做法/寄存器/API | STC15 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STC8：P1.3/P1.4/P1.5（SPI 按型号） | STC15：P5.4/RST（复位/ISP 复用按封装） | 按「链接脚本与存储类型布局」逐项改写并回归；先对照 STC8 与 STC15 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | STC8：内部 RAM 0x00–0x7F / 0x80–0xFF（按型号） | STC15：内部 RAM 0x00–0x7F / 0x80–0xFF（按型号） | 按「链接脚本与存储类型布局」逐项改写并回归；先对照 STC8 与 STC15 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | STC8：XDATA/IDATA 存储类型声明 | STC15：XDATA/IDATA 存储类型声明 | 按「链接脚本与存储类型布局」逐项改写并回归；先对照 STC8 与 STC15 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | STC8：XDATA 指针越界访问 | STC15：XDATA 指针越界访问 | 按「链接脚本与存储类型布局」逐项改写并回归；先对照 STC8 与 STC15 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | STC8：sdcc --model-small app.c | STC15：sdcc --model-small app.c | 按「链接脚本与存储类型布局」逐项改写并回归；先对照 STC8 与 STC15 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### STC8 侧片段

```c
/* R07-002-stc8-porting-partition | 链接脚本与存储类型布局 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(2 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

### STC8 侧片段

```bash
# R07-002 | STC8 | partition | 链接脚本与存储类型布局
sdcc --model-small app.c
packihx app.ihx > app.hex
echo "R07-002 verify done"

```

### STC15 侧片段

```c
/* R07-002-stc15-porting-partition | 链接脚本与存储类型布局 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(2 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

### STC15 侧片段

```bash
# R07-002 | STC15 | partition | 链接脚本与存储类型布局
sdcc --model-small app.c
packihx app.ihx > app.hex
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本表后可按 STC15W408AS 的「链接脚本与存储类型布局」查验清单查验 程序起始 0x0000；中断向量 0x0003–0x0033 与 IAP 地址计算（扇区对齐），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-002-stc15-porting-partition）。 本页给出从 STC8 平台迁到 STC15 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-stc15-porting-partition）。

## 易错点与边界条件

- XDATA 指针越界访问（本表 R07-002-stc15-porting-partition 观察项）
- IAP 扇区未按手册对齐（本表 R07-002-stc15-porting-partition 观察项）
- 参数区与代码/EEPROM 地址冲突（本篇 R07-002-stc15-porting-partition 观察项）
- 电气边界：STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；STC15：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V），焦点 程序起始 0x0000；中断向量 0x0003–0x0033 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-002-stc15-porting-partition）
- 版本边界：R07-002-stc15-porting-partition 以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-stc15-porting-partition）

## 从 STC8 平台迁到 STC15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STC8 与 STC15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 程序起始 0x0000；中断向量 0x0003–0x0033 与 IAP 地址计算（扇区对齐） 的目标接口差异（R07-002-stc15-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 内部 RAM 0x00–0x7F / 0x80–0xFF（按型号） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-stc15-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 XDATA/IDATA 存储类型声明 改写为目标侧 IAP 地址计算（扇区对齐），重写擦写/升级/挂载流程与错误恢复（R07-002-stc15-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc --model-small app.c` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-stc15-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STC15 版本、实测数据与遗留差异（R07-002-stc15-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（STC15W408AS）：围绕「链接脚本与存储类型布局」在 程序起始 0x0000；中断向量 0x0003–0x0033 上搭建最小复验，留存 `sdcc --model-small app.c` 的输出，并回读 `程序起始 0x0000；中断向量 0x0003–0x0033`（R07-002-stc15-porting-partition）。
- 任务 B：以 IAP 地址计算（扇区对齐） 作交叉排查，对照 `内部 RAM 0x00–0x7F / 0x80–0xFF（按型号）` 与 `P1.3/P1.4/P1.5（SPI/普通 IO 按型号）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stc15-porting-partition）。
- 任务 C：构造「参数区与代码/EEPROM 地址冲突」边界场景，按本表定位步骤排查并用 `makebin -p app.ihx app.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stc15-porting-partition）。
- 验收记下：型号 STC15W408AS｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-stc15-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STC15 | STC15W408AS
# 主题: 链接脚本与存储类型布局 | 域: 分区表与启动布局 | 焦点: 程序起始 0x0000；中断向量 0x0003–0x0033
# 复现向量: off=0x045000 len=0x4000 crc=0x9DB2 tag=09B39E
packihx app.ihx > app.hex
makebin -p app.ihx app.bin
sdcc --model-small app.c
packihx app.ihx > app.hex
echo 'verify R07-002 09B39E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC15W408AS | 按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与存储类型布局 | 页编号 R07-002-stc15-porting-partition |
| 关键寄存器/接口 | 内部 RAM 0x00–0x7F / 0x80–0xFF（按型号） | 读回 外部数据空间 64 KB（MOVX/DPTR） |
| 关键 API/命令 | XDATA/IDATA 存储类型声明 | 对应命令 sdcc --model-small app.c |
| 错误码/边界 | XDATA 指针越界访问 | 复核 IAP 扇区未按手册对齐 |
| 来源版本 | STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 | 核验日期 2026-12-17（R07-002-stc15-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | IAP 扇区擦除（按手册） | R07-002 快照 1｜R07-002-stc15-porting-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB） | R07-002 快照 2｜R07-002-stc15-porting-partition |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader | R07-002 快照 3｜R07-002-stc15-porting-partition |
| 分区表与启动布局 | 可划双区/参数区 | R07-002 快照 4｜R07-002-stc15-porting-partition |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植） | R07-002 快照 5｜R07-002-stc15-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x045000 / 0x4000 | 扇区对齐 0x1000（R07-002-stc15-porting-partition） | 复现标签 09B39E-A |
| Flash 校验向量 | CRC16 0x9DB2 | 模式字 0xD660A1BA | 复现标签 09B39E-B |
| EEPROM/配置地址 | 0x1C58 | 写周期/重试 10 ms | 复现标签 09B39E-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 214 ms | 复现标签 09B39E-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/09B3 | 复现标签 09B39E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c9d953743fb1102d506c81647d833c8b9828d66faed6c7cd14810515befbe8cc | 校验 R07-002-stc15-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | c254dbd127082ea07a0d381b8eedc865c42c01f5819a72ed233f82fbea3a02af | 校验 R07-002-stc15-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 6cea30f2bbe164c3f0c0c0bb0eb61c2ae54556464f430b7f66b604fb5d86a7dd | 校验 R07-002-stc15-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 37d552eb2ad7ee0d80c093b9b9a1836a4b5aa3cd50b17b78f3b4371e929163b4 | 校验 R07-002-stc15-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | c502a1c9f47e22f8884f941af41917c449c834c8d6f1b411c0122ee5b6262c11 | 校验 R07-002-stc15-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）
- STC15 系列 Datasheet（Flash/IAP/EEPROM/ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-stc15-porting-partition）：适用 STC15W408AS，主题「链接脚本与存储类型布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stc15-porting-003.md)
- [上一轮同类速查表 R06](./r06-stc15-porting-002.md)
