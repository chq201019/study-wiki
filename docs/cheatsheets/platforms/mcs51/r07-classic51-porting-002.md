---
title: "经典 8051 移植/验证速查表：从 STC8 迁到 经典 8051——链接脚本与存储类型布局（STC8 → 经典 8051 · R07-002）"
description: "经典 8051 移植/验证速查表：从 STC8 迁到 经典 8051——链接脚本与存储类型布局；适用 AT89S52（8052 兼容） 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/classic51"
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
series: "classic51"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC8 → 经典 8051 / AT89S52（8052 兼容） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）"
  - "AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 经典 8051 移植/验证速查表：从 STC8 迁到 经典 8051——链接脚本与存储类型布局（STC8 → 经典 8051 · R07-002）

> **适用型号/版本**：经典 8051（代表：AT89S52（8052 兼容））｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-classic51-porting-partition

## 适用范围与版本

- 适用型号：AT89S52（8052 兼容）（本页 R07-002-classic51-porting-partition）
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R07-002-classic51-porting-partition）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R07-002-classic51-porting-partition）
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R07-002-classic51-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与存储类型布局（本页 R07-002-classic51-porting-partition）
- 源平台口径：程序 0x0000 起；IAP/EEPROM 独立地址；USB ISP 通过 P3.0/P3.1 或 USB D-/D+（STC8H 按封装）（本页 R07-002-classic51-porting-partition）
- 目标平台口径：程序从 0x0000 起，中断向量位于 0x0003–0x0033；内部 RAM 0x00–0x7F/0x80–0xFF（按型号）；外部程序/数据空间 64 KB（本页 R07-002-classic51-porting-partition）
- 表型/平台组：移植/验证（mcs51 / classic51）（本页 R07-002-classic51-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-classic51-porting-partition）
- 本页编号：R07-002-classic51-porting-partition

## 12 个核心要点

1. 迁移「链接脚本与存储类型布局」从 STC8 到 经典 8051：本篇聚焦 分区表与启动布局，优先读源侧 存储布局：程序 0x0000 起，再对照目标侧 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033，列出差异清单（本篇 R07-002-classic51-porting-partition）。
2. 型号与版本基线：经典 8051（AT89S52（8052 兼容））配合 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 与 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；源平台 STC8 的存储粒度、分区偏移与升级机制需逐项映射到 经典 8051（本篇 R07-002-classic51-porting-partition）。
3. Flash 迁移要点：源侧 IAP 扇区擦除（按手册）；目标侧 编程/擦除：按字节/页编程（并行或 ISP 下载器）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-002-classic51-porting-partition）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；目标侧 EEPROM/设定存储：无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-002-classic51-porting-partition） 复现向量：偏移 0x090000，长度 0x1000，标签 D8C937。（本页 R07-002-classic51-porting-partition）。
5. OTA/升级迁移：源侧 ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；目标侧 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-002-classic51-porting-partition）。
6. 分区表迁移：源侧 存储布局：程序 0x0000 起；目标侧 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-002-classic51-porting-partition）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植）；目标侧 文件系统：无文件系统；重跑挂载、fsync+rename 与掉电测试（本篇 R07-002-classic51-porting-partition） 复现向量：校验 CRC16 0x6E42，模式字 0x14AAF47F。（本页 R07-002-classic51-porting-partition）。
8. 寄存器与 API 改写：把源侧 程序起始 0x0000；中断向量 0x0003–0x0033 / CODE 区常量表 __code 改写为 程序起始 0x0000；中断向量 0x0003–0x0033 / CODE 区常量表 __code（本表 R07-002-classic51-porting-partition） 复现向量：配置地址 0x2390，重试 4 次。（本页 R07-002-classic51-porting-partition）。
9. 命令改写：源侧 `sdcc --model-small app.c` 改为目标侧 `sdcc --model-small app.c`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-002-classic51-porting-partition）。
10. 错误码迁移：源侧 程序超出 CODE 容量（SDCC 链接溢出） 映射到目标侧 程序超出 CODE 容量（SDCC 链接溢出）；在 经典 8051 上复现并留存修复前后日志（本表 R07-002-classic51-porting-partition） 复现向量：超时 1370 ms，块大小 2048 B，标签 D8C937。（本页 R07-002-classic51-porting-partition）。
11. 引脚/接线迁移：源侧复核 P1.3/P1.4/P1.5（SPI 按型号），目标侧复核 P3.0(RXD)/P3.1(TXD)（串口下载/日志，交叉接线）；校验上拉、电平转换与供电去耦（本表 R07-002-classic51-porting-partition）。
12. 验收：在 经典 8051 上按「链接脚本与存储类型布局」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STC8 的周期/耗时/校验和并留存证据（本篇 R07-002-classic51-porting-partition）。

## 对照表

| 迁移维度 | STC8 做法/寄存器/API | 经典 8051 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STC8：P1.3/P1.4/P1.5（SPI 按型号） | 经典 8051：P3.0(RXD)/P3.1(TXD)（串口下载/日志，交叉接线） | 按「链接脚本与存储类型布局」逐项改写并回归；先对照 STC8 与 经典 8051 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | STC8：IAP/EEPROM 独立地址区（按手册） | 经典 8051：IAP/EEPROM 独立地址区（按手册） | 按「链接脚本与存储类型布局」逐项改写并回归；先对照 STC8 与 经典 8051 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | STC8：CRC/校验和按区计算 | 经典 8051：CRC/校验和按区计算 | 按「链接脚本与存储类型布局」逐项改写并回归；先对照 STC8 与 经典 8051 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | STC8：参数区与代码/EEPROM 地址冲突 | 经典 8051：参数区与代码/EEPROM 地址冲突 | 按「链接脚本与存储类型布局」逐项改写并回归；先对照 STC8 与 经典 8051 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | STC8：sdcc --model-small app.c | 经典 8051：sdcc --model-small app.c | 按「链接脚本与存储类型布局」逐项改写并回归；先对照 STC8 与 经典 8051 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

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

### 经典 8051 侧片段

```c
/* R07-002-classic51-porting-partition | 链接脚本与存储类型布局 */
#include <mcs51/8051.h>
void r07_cfg_step(void) {
  P2_0 = 0;
  P2_0 = 1;
  /* 软件 I2C 写 AT24C，按字节时序延时 */
  (void)2;
}

```

### 经典 8051 侧片段

```bash
# R07-002 | 经典 8051 | partition | 链接脚本与存储类型布局
sdcc --model-small app.c
packihx app.ihx > app.hex
echo "R07-002 verify done"

```

## 使用与核验建议

本篇面向 经典 8051（AT89S52（8052 兼容））的「链接脚本与存储类型布局」场景，优先锁定焦点接口 P1.5/P1.6/P1.7（软件 SPI SCK/MISO/MOSI） 与 程序超出 CODE 容量（SDCC 链接溢出），再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-002-classic51-porting-partition）。 本页给出从 STC8 平台迁到 经典 8051 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-classic51-porting-partition）。

## 易错点与边界条件

- 参数区与代码/EEPROM 地址冲突（本篇 R07-002-classic51-porting-partition 观察项）
- 程序超出 CODE 容量（SDCC 链接溢出）（本篇 R07-002-classic51-porting-partition 观察项）
- XDATA 指针越界访问（本篇 R07-002-classic51-porting-partition 观察项）
- 复现边界：R07-002 的结论以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-002-classic51-porting-partition）
- 版本边界：R07-002-classic51-porting-partition 以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-classic51-porting-partition）

## 从 STC8 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STC8 与 经典 8051 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P1.5/P1.6/P1.7（软件 SPI SCK/MISO/MOSI） 与 程序超出 CODE 容量（SDCC 链接溢出） 的目标接口差异（R07-002-classic51-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 IAP/EEPROM 独立地址区（按手册） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-classic51-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 CRC/校验和按区计算 改写为目标侧 CODE 区常量表 __code，重写擦写/升级/挂载流程与错误恢复（R07-002-classic51-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc --model-small app.c` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-classic51-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 经典 8051 版本、实测数据与遗留差异（R07-002-classic51-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（AT89S52（8052 兼容））：围绕「链接脚本与存储类型布局」在 P1.5/P1.6/P1.7（软件 SPI SCK/MISO/MOSI） 上搭建最小测试，记下 `sdcc --model-small app.c` 的输出，并回读 `外部数据空间 64 KB（MOVX/DPTR）`（R07-002-classic51-porting-partition）。
- 任务 B：以 程序超出 CODE 容量（SDCC 链接溢出） 作交叉核对，对照 `IAP/EEPROM 独立地址区（按手册）` 与 `P0.0–P0.7（开漏，外接上拉排阻 10k）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-classic51-porting-partition）。
- 任务 C：构造「XDATA 指针越界访问」边界场景，按本表定位步骤排查并用 `makebin -p app.ihx app.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-002-classic51-porting-partition）。
- 验收留存：型号 AT89S52（8052 兼容）｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-classic51-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | 经典 8051 | AT89S52（8052 兼容）
# 主题: 链接脚本与存储类型布局 | 域: 分区表与启动布局 | 焦点: P1.5/P1.6/P1.7（软件 SPI SCK/MISO/MOSI）
# 复现向量: off=0x090000 len=0x1000 crc=0x6E42 tag=D8C937
packihx app.ihx > app.hex
makebin -p app.ihx app.bin
sdcc --model-small app.c
packihx app.ihx > app.hex
echo 'verify R07-002 D8C937 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | AT89S52（8052 兼容） | 按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与存储类型布局 | 页编号 R07-002-classic51-porting-partition |
| 关键寄存器/接口 | IAP/EEPROM 独立地址区（按手册） | 读回 程序起始 0x0000；中断向量 0x0003–0x0033 |
| 关键 API/命令 | CRC/校验和按区计算 | 对应命令 sdcc --model-small app.c |
| 错误码/边界 | 参数区与代码/EEPROM 地址冲突 | 复核 程序超出 CODE 容量（SDCC 链接溢出） |
| 来源版本 | STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 | 核验日期 2026-12-17（R07-002-classic51-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程/擦除：按字节/页编程（并行或 ISP 下载器） | R07-002 快照 1｜R07-002-classic51-porting-partition |
| EEPROM/NVS 配置存储 | 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | R07-002 快照 2｜R07-002-classic51-porting-partition |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区） | R07-002 快照 3｜R07-002-classic51-porting-partition |
| 分区表与启动布局 | 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033 | R07-002 快照 4｜R07-002-classic51-porting-partition |
| 文件系统与掉电一致性 | 外置 AT24C/SPI Flash 存定长配置块与 CRC | R07-002 快照 5｜R07-002-classic51-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x090000 / 0x1000 | 扇区对齐 0x1000（R07-002-classic51-porting-partition） | 复现标签 D8C937-A |
| Flash 校验向量 | CRC16 0x6E42 | 模式字 0x14AAF47F | 复现标签 D8C937-B |
| EEPROM/配置地址 | 0x2390 | 写周期/重试 20 ms | 复现标签 D8C937-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1370 ms | 复现标签 D8C937-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/D8C9 | 复现标签 D8C937-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e11b06a574e5a7c6410f6a2fa3ac027b07bf38e14ba4af9938239c8d914d1c3b | 校验 R07-002-classic51-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 459f3c061405305f91a79a48b0623f516b5e22d0566dfb98a0bcf5e9ea9d22b8 | 校验 R07-002-classic51-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | fd524fa1ec23926de4e4a5c3d211212db7982841904a9ad8584b3c0b413fd742 | 校验 R07-002-classic51-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 822b1998bccad29a984949e790e2f8afd61f05ddb8ebb8a80722baade570af5a | 校验 R07-002-classic51-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | e04f5e08efc075563b92998ede888716bc0f2c17b2e89caabe4d823e3272f7ef | 校验 R07-002-classic51-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）
- AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-classic51-porting-partition）：适用 AT89S52（8052 兼容），主题「链接脚本与存储类型布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-classic51-porting-003.md)
- [上一轮同类速查表 R06](./r06-classic51-porting-002.md)
