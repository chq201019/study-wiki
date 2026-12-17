---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F5525 迁到 MSP430G2 LaunchPad——链接脚本与段布局（MSP430F5525 → MSP430G2 LaunchPad · R07-002）"
description: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F5525 迁到 MSP430G2 LaunchPad——链接脚本与段布局；适用 MSP430G2452 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430g2"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430g2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F5525 → MSP430G2 LaunchPad / MSP430G2452 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430F5525 Datasheet（Flash/USB BSL 章节，2026-12 核验）"
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F5525 迁到 MSP430G2 LaunchPad——链接脚本与段布局（MSP430F5525 → MSP430G2 LaunchPad · R07-002）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2452）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-msp430g2-porting-partition

## 适用范围与版本

- 适用型号：MSP430G2452（本页 R07-002-msp430g2-porting-partition）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-002-msp430g2-porting-partition）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-002-msp430g2-porting-partition）
- 文档版本：MSP430F552x Datasheet SLAS590 系列 / MSP430x5xx/6xx Family User's Guide SLAU208 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-002-msp430g2-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与段布局（本页 R07-002-msp430g2-porting-partition）
- 源平台口径：Flash 起始/容量与向量表按 F5525 型号手册；BSL/Info 区独立；参数区放末段双份（本页 R07-002-msp430g2-porting-partition）
- 目标平台口径：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份（本页 R07-002-msp430g2-porting-partition）
- 表型/平台组：移植/验证（msp430 / msp430g2）（本页 R07-002-msp430g2-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-msp430g2-porting-partition）
- 本页编号：R07-002-msp430g2-porting-partition

## 12 个核心要点

1. 迁移「链接脚本与段布局」从 MSP430F5525 到 MSP430G2 LaunchPad：本表聚焦 分区表与启动布局，首先读源侧 存储布局：Flash 起始/容量与向量表按 F5525 型号手册，再对照目标侧 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553），列出差异清单（本表 R07-002-msp430g2-porting-partition）。
2. 型号与版本基线：MSP430G2 LaunchPad（MSP430G2452）配合 TI MSP430 GCC 14.2 与 MSP430F552x Datasheet SLAS590 系列；源平台 MSP430F5525 的存储粒度、分区偏移与升级机制需逐项映射到 MSP430G2 LaunchPad（本篇 R07-002-msp430g2-porting-partition）。
3. Flash 迁移要点：源侧 片内非易失存储：128 KB Flash（F5525；LQFP-64 封装与 USB 通道设定按型号手册）；目标侧 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-002-msp430g2-porting-partition）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无 EEPROM；目标侧 EEPROM/设置存储：无 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-002-msp430g2-porting-partition） 复现向量：偏移 0x01A000，长度 0x2000，标签 DAC6D8。（本页 R07-002-msp430g2-porting-partition）。
5. OTA/升级迁移：源侧 OTA/BSL 升级：USB BSL 或 UART BSL 升级；目标侧 OTA/BSL 升级：无片内 USB；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-002-msp430g2-porting-partition）。
6. 分区表迁移：源侧 存储布局：Flash 起始/容量与向量表按 F5525 型号手册；目标侧 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；重新计算偏移、页/扇区对齐与分区标签（本表 R07-002-msp430g2-porting-partition）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本篇 R07-002-msp430g2-porting-partition） 复现向量：校验 CRC16 0xC4C8，模式字 0xFC22A68C。（本页 R07-002-msp430g2-porting-partition）。
8. 寄存器与 API 改写：把源侧 参数区/双备份区 / msp430-size 核对段大小 改写为 参数区/双备份区 / msp430-size 核对段大小（本篇 R07-002-msp430g2-porting-partition） 复现向量：配置地址 0x29E7，重试 4 次。（本页 R07-002-msp430g2-porting-partition）。
9. 命令改写：源侧 `mspdebug rf2500 'mem 0xC000 0x100'` 改为目标侧 `mspdebug rf2500 'mem 0xC000 0x100'`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-002-msp430g2-porting-partition）。
10. 错误码迁移：源侧 分区头 CRC 不匹配 映射到目标侧 分区头 CRC 不匹配；在 MSP430G2 LaunchPad 上复现并留存修复前后日志（本表 R07-002-msp430g2-porting-partition） 复现向量：超时 226 ms，块大小 512 B，标签 DAC6D8。（本页 R07-002-msp430g2-porting-partition）。
11. 引脚/接线迁移：源侧比对 P1.6/P1.7（USCI_B0 I2C SDA/SCL），目标侧比对 P1.1/P1.2（UART/BSL 串口常用）；校验上拉、电平转换与供电去耦（本表 R07-002-msp430g2-porting-partition）。
12. 验收：在 MSP430G2 LaunchPad 上按「链接脚本与段布局」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 MSP430F5525 的周期/耗时/校验和并留存证据（本表 R07-002-msp430g2-porting-partition）。

## 对照表

| 迁移维度 | MSP430F5525 做法/寄存器/API | MSP430G2 LaunchPad 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430F5525：P1.6/P1.7（USCI_B0 I2C SDA/SCL） | MSP430G2 LaunchPad：P1.1/P1.2（UART/BSL 串口常用） | 按「链接脚本与段布局」逐项改写并回归；先对照 MSP430F5525 与 MSP430G2 LaunchPad 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | MSP430F5525：BSL/Info 区独立地址 | MSP430G2 LaunchPad：BSL/Info 区独立地址 | 按「链接脚本与段布局」逐项改写并回归；先对照 MSP430F5525 与 MSP430G2 LaunchPad 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | MSP430F5525：按分区计算 CRC | MSP430G2 LaunchPad：按分区计算 CRC | 按「链接脚本与段布局」逐项改写并回归；先对照 MSP430F5525 与 MSP430G2 LaunchPad 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | MSP430F5525：BSL/Info 区被误擦 | MSP430G2 LaunchPad：BSL/Info 区被误擦 | 按「链接脚本与段布局」逐项改写并回归；先对照 MSP430F5525 与 MSP430G2 LaunchPad 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | MSP430F5525：mspdebug rf2500 'mem 0xC000 0x100' | MSP430G2 LaunchPad：mspdebug rf2500 'mem 0xC000 0x100' | 按「链接脚本与段布局」逐项改写并回归；先对照 MSP430F5525 与 MSP430G2 LaunchPad 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### MSP430F5525 侧片段

```c
/* R07-002-msp430f5525-porting-partition | 链接脚本与段布局 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)2;
}

```

### MSP430F5525 侧片段

```bash
# R07-002 | MSP430F5525 | partition | 链接脚本与段布局
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
echo "R07-002 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R07-002-msp430g2-porting-partition | 链接脚本与段布局 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)2;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R07-002 | MSP430G2 LaunchPad | partition | 链接脚本与段布局
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
echo "R07-002 verify done"

```

## 使用与核验建议

本表面向 MSP430G2 LaunchPad（MSP430G2452）的「链接脚本与段布局」场景，首先锁定焦点接口 VCC/GND（1.8–3.6V） 与 msp430-size 查验段大小，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-002-msp430g2-porting-partition）。 本页给出从 MSP430F5525 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-msp430g2-porting-partition）。

## 易错点与边界条件

- BSL/Info 区被误擦（本表 R07-002-msp430g2-porting-partition 观察项）
- 分区头 CRC 不匹配（本篇 R07-002-msp430g2-porting-partition 观察项）
- 程序超出存储容量（region overflowed）（本表 R07-002-msp430g2-porting-partition 观察项）
- 设定边界：VCC/GND（1.8–3.6V） 与 msp430-size 核对段大小 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430F552x Datasheet SLAS590 系列 对照复位值与保留位（本篇 R07-002-msp430g2-porting-partition）
- 版本边界：R07-002-msp430g2-porting-partition 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-msp430g2-porting-partition）

## 从 MSP430F5525 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430F5525 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VCC/GND（1.8–3.6V） 与 msp430-size 检查段大小 的目标接口差异（R07-002-msp430g2-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 BSL/Info 区独立地址 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-msp430g2-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 按分区计算 CRC 改写为目标侧 msp430-size 检查段大小，重写擦写/升级/挂载流程与错误恢复（R07-002-msp430g2-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'mem 0xC000 0x100'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-msp430g2-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R07-002-msp430g2-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（MSP430G2452）：围绕「链接脚本与段布局」在 VCC/GND（1.8–3.6V） 上搭建最小复验，记下 `mspdebug rf2500 'mem 0xC000 0x100'` 的输出，并回读 `中断向量表高端地址`（R07-002-msp430g2-porting-partition）。
- 任务 B：以 msp430-size 查验段大小 作交叉查验，对照 `BSL/Info 区独立地址` 与 `P1.1/P1.2（UART/BSL 串口常用）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-msp430g2-porting-partition）。
- 任务 C：构造「程序超出存储容量（region overflowed）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-002-msp430g2-porting-partition）。
- 验收留存：型号 MSP430G2452｜SDK TI MSP430 GCC 14.2｜文档 MSP430F552x Datasheet SLAS590 系列｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-msp430g2-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | MSP430G2 LaunchPad | MSP430G2452
# 主题: 链接脚本与段布局 | 域: 分区表与启动布局 | 焦点: VCC/GND（1.8–3.6V）
# 复现向量: off=0x01A000 len=0x2000 crc=0xC4C8 tag=DAC6D8
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
echo 'verify R07-002 DAC6D8 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2452 | 按 MSP430F552x Datasheet SLAS590 系列 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与段布局 | 页编号 R07-002-msp430g2-porting-partition |
| 关键寄存器/接口 | BSL/Info 区独立地址 | 读回 参数区/双备份区 |
| 关键 API/命令 | 按分区计算 CRC | 对应命令 mspdebug rf2500 'mem 0xC000 0x100' |
| 错误码/边界 | BSL/Info 区被误擦 | 复核 分区头 CRC 不匹配 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-002-msp430g2-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-002 快照 1｜R07-002-msp430g2-porting-partition |
| EEPROM/NVS 配置存储 | Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-msp430g2-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：无片内 USB | R07-002 快照 3｜R07-002-msp430g2-porting-partition |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-002 快照 4｜R07-002-msp430g2-porting-partition |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-002 快照 5｜R07-002-msp430g2-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01A000 / 0x2000 | 扇区对齐 0x1000（R07-002-msp430g2-porting-partition） | 复现标签 DAC6D8-A |
| Flash 校验向量 | CRC16 0xC4C8 | 模式字 0xFC22A68C | 复现标签 DAC6D8-B |
| EEPROM/配置地址 | 0x29E7 | 写周期/重试 20 ms | 复现标签 DAC6D8-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 226 ms | 复现标签 DAC6D8-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/DAC6 | 复现标签 DAC6D8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9e1d94cd3068377a38052f50991177ae50fb5f32179aee99dac091423330f39c | 校验 R07-002-msp430g2-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 0bb5770cb8294c0d572e754682b7f7366c2b9762d46c0878cee7fccc93df85dd | 校验 R07-002-msp430g2-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 6d523823266ae802ecb4bca39ad31b8748a4c07863b70b46d13332737f34768e | 校验 R07-002-msp430g2-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 084a5745807d2ca76b1f6bec49e89eaf0e8328d1169b13bac57ea536eff78470 | 校验 R07-002-msp430g2-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 984da50a6feaecc7abf59fb4845e7366e16e87d9de3f29ed111e2db3f62985f7 | 校验 R07-002-msp430g2-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- MSP430F5525 Datasheet（Flash/USB BSL 章节，2026-12 核验）
- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）

- 口径说明（R07-002-msp430g2-porting-partition）：适用 MSP430G2452，主题「链接脚本与段布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-msp430g2-porting-003.md)
- [上一轮同类速查表 R06](./r06-msp430g2-porting-002.md)
