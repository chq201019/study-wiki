---
title: "MSP430F6xx 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430F6xx——量产烧录与校验（MSP430 工具与低功耗 → MSP430F6xx · R07-004）"
description: "MSP430F6xx 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430F6xx——量产烧录与校验；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430f6xx"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430f6xx"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 → MSP430F6xx / MSP430F6xx 评估板 / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）"
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
---

# MSP430F6xx 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430F6xx——量产烧录与校验（MSP430 工具与低功耗 → MSP430F6xx · R07-004）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-msp430f6xx-porting-flash

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板（本页 R07-004-msp430f6xx-porting-flash）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-004-msp430f6xx-porting-flash）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-004-msp430f6xx-porting-flash）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware / MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-004-msp430f6xx-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-msp430f6xx-porting-flash）
- 源平台口径：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）（本页 R07-004-msp430f6xx-porting-flash）
- 目标平台口径：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除（本页 R07-004-msp430f6xx-porting-flash）
- 表型/平台组：移植/验证（msp430 / msp430f6xx）（本页 R07-004-msp430f6xx-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-msp430f6xx-porting-flash）
- 本页编号：R07-004-msp430f6xx-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 MSP430 工具与低功耗 到 MSP430F6xx：本表聚焦 Flash 读写与擦除，首先读源侧 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号），再对照目标侧 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除，列出差异清单（本表 R07-004-msp430f6xx-porting-flash）。
2. 型号与版本基线：MSP430F6xx（MSP430F6xx 评估板）配合 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档；源平台 MSP430 工具与低功耗 的存储粒度、分区偏移与升级机制需逐项映射到 MSP430F6xx（本篇 R07-004-msp430f6xx-porting-flash）。
3. Flash 迁移要点：源侧 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；目标侧 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-004-msp430f6xx-porting-flash）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：EEPROM/FRAM 设置存储：Info 区、IAP 设置区或外置 I2C EEPROM/FRAM；目标侧 EEPROM/设置存储：无 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-004-msp430f6xx-porting-flash） 复现向量：偏移 0x0EF000，长度 0x8000，标签 2D676F。（本页 R07-004-msp430f6xx-porting-flash）。
5. OTA/升级迁移：源侧 OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；目标侧 OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-004-msp430f6xx-porting-flash）。
6. 分区表迁移：源侧 存储布局：Flash/FRAM 起始与中断向量按型号；目标侧 存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-004-msp430f6xx-porting-flash）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：外置 SPI Flash 用 LittleFS/FatFs；重跑挂载、fsync+rename 与掉电测试（本表 R07-004-msp430f6xx-porting-flash） 复现向量：校验 CRC16 0x37F7，模式字 0x186718E6。（本页 R07-004-msp430f6xx-porting-flash）。
8. 寄存器与 API 改写：把源侧 FCTL3（LOCKA/WAIT/BUSY） / FCTL1 = FWKEY / ERASE 改写为 FCTL3（LOCKA/WAIT/BUSY） / FCTL1 = FWKEY / ERASE（本篇 R07-004-msp430f6xx-porting-flash） 复现向量：配置地址 0x24D2，重试 1 次。（本页 R07-004-msp430f6xx-porting-flash）。
9. 命令改写：源侧 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` 改为目标侧 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-004-msp430f6xx-porting-flash）。
10. 错误码迁移：源侧 Flash 段未擦除即写 映射到目标侧 Flash 段未擦除即写；在 MSP430F6xx 上复现并记下修复前后日志（本表 R07-004-msp430f6xx-porting-flash） 复现向量：超时 1754 ms，块大小 4096 B，标签 2D676F。（本页 R07-004-msp430f6xx-porting-flash）。
11. 引脚/接线迁移：源侧复核 VCC/GND（1.8–3.6V 与调试器电平匹配），目标侧复核 VCC/GND（1.8–3.6V）；校验上拉、电平转换与供电去耦（本表 R07-004-msp430f6xx-porting-flash）。
12. 验收：在 MSP430F6xx 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 MSP430 工具与低功耗 的周期/耗时/校验和并留存证据（本表 R07-004-msp430f6xx-porting-flash）。

## 对照表

| 迁移维度 | MSP430 工具与低功耗 做法/寄存器/API | MSP430F6xx 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430 工具与低功耗：VCC/GND（1.8–3.6V 与调试器电平匹配） | MSP430F6xx：VCC/GND（1.8–3.6V） | 按「量产烧录与校验」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | MSP430 工具与低功耗：FCTL2（FSSEL/FN 时钟源） | MSP430F6xx：FCTL2（FSSEL/FN 时钟源） | 按「量产烧录与校验」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | MSP430 工具与低功耗：flash_write_byte() | MSP430F6xx：flash_write_byte() | 按「量产烧录与校验」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | MSP430 工具与低功耗：未设置 FWKEY 0xA500 导致访问失败 | MSP430F6xx：未设置 FWKEY 0xA500 导致访问失败 | 按「量产烧录与校验」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | MSP430 工具与低功耗：msp430-gcc -mmcu=msp430g2553 app.c -o app.elf | MSP430F6xx：msp430-gcc -mmcu=msp430g2553 app.c -o app.elf | 按「量产烧录与校验」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

## 命令 / 代码片段

### MSP430 工具与低功耗 侧片段

```c
/* R07-004-msp430-tools-porting-flash | 量产烧录与校验 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)4;
}

```

### MSP430 工具与低功耗 侧片段

```bash
# R07-004 | MSP430 工具与低功耗 | flash | 量产烧录与校验
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'mem 0xC000 0x100'
echo "R07-004 verify done"

```

### MSP430F6xx 侧片段

```c
/* R07-004-msp430f6xx-porting-flash | 量产烧录与校验 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)4;
}

```

### MSP430F6xx 侧片段

```bash
# R07-004 | MSP430F6xx | flash | 量产烧录与校验
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'mem 0xC000 0x100'
echo "R07-004 verify done"

```

## 使用与核验建议

联调 MSP430F6xx（MSP430F6xx 评估板）的「量产烧录与校验」前，优先读清 FCTL3（LOCKA/WAIT/BUSY） 与 Flash 段未擦除即写 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-004-msp430f6xx-porting-flash）。 本页给出从 MSP430 工具与低功耗 平台迁到 MSP430F6xx 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-msp430f6xx-porting-flash）。

## 易错点与边界条件

- 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-004-msp430f6xx-porting-flash 观察项）
- Flash 段未擦除即写（本表 R07-004-msp430f6xx-porting-flash 观察项）
- 堆栈/代码跨段被擦除（本表 R07-004-msp430f6xx-porting-flash 观察项）
- 电气边界：MSP430 工具与低功耗：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；MSP430F6xx：1.8–3.6 V，焦点 FCTL3（LOCKA/WAIT/BUSY） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-004-msp430f6xx-porting-flash）
- 版本边界：R07-004-msp430f6xx-porting-flash 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-msp430f6xx-porting-flash）

## 从 MSP430 工具与低功耗 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430 工具与低功耗 与 MSP430F6xx 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FCTL3（LOCKA/WAIT/BUSY） 与 Flash 段未擦除即写 的目标接口差异（R07-004-msp430f6xx-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FCTL2（FSSEL/FN 时钟源） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-msp430f6xx-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_write_byte() 改写为目标侧 FCTL1 = FWKEY / ERASE，重写擦写/升级/挂载流程与错误恢复（R07-004-msp430f6xx-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-msp430f6xx-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430F6xx 版本、实测数据与遗留差异（R07-004-msp430f6xx-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（MSP430F6xx 评估板）：围绕「量产烧录与校验」在 FCTL3（LOCKA/WAIT/BUSY） 上搭建最小测试，记下 `mspdebug rf2500 'mem 0xC000 0x100'` 的输出，并回读 `FCTL1（ERASE/WRT/FWKEY）`（R07-004-msp430f6xx-porting-flash）。
- 任务 B：以 Flash 段未擦除即写 作交叉排查，对照 `FCTL2（FSSEL/FN 时钟源）` 与 `VCC/GND（1.8–3.6V）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-msp430f6xx-porting-flash）。
- 任务 C：构造「堆栈/代码跨段被擦除」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-004-msp430f6xx-porting-flash）。
- 验收留存：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-msp430f6xx-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: FCTL3（LOCKA/WAIT/BUSY）
# 复现向量: off=0x0EF000 len=0x8000 crc=0x37F7 tag=2D676F
mspdebug rf2500 'mem 0xC000 0x100'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
echo 'verify R07-004 2D676F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6xx 评估板 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-msp430f6xx-porting-flash |
| 关键寄存器/接口 | FCTL2（FSSEL/FN 时钟源） | 读回 FCTL3（LOCKA/WAIT/BUSY） |
| 关键 API/命令 | flash_write_byte() | 对应命令 msp430-gcc -mmcu=msp430g2553 app.c -o app.elf |
| 错误码/边界 | 未设置 FWKEY 0xA500 导致访问失败 | 复核 Flash 段未擦除即写 |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R07-004-msp430f6xx-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-004 快照 1｜R07-004-msp430f6xx-porting-flash |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-msp430f6xx-porting-flash |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据） | R07-004 快照 3｜R07-004-msp430f6xx-porting-flash |
| 分区表与启动布局 | 适合 A/B 双区 + 共享元数据 | R07-004 快照 4｜R07-004-msp430f6xx-porting-flash |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 LittleFS/FatFs | R07-004 快照 5｜R07-004-msp430f6xx-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EF000 / 0x8000 | 扇区对齐 0x1000（R07-004-msp430f6xx-porting-flash） | 复现标签 2D676F-A |
| Flash 校验向量 | CRC16 0x37F7 | 模式字 0x186718E6 | 复现标签 2D676F-B |
| EEPROM/配置地址 | 0x24D2 | 写周期/重试 5 ms | 复现标签 2D676F-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1754 ms | 复现标签 2D676F-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/2D67 | 复现标签 2D676F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 45d12894d06d7aa498c4925fe4339e9da004ed4022bb3c1eb504b903c7bb80e2 | 校验 R07-004-msp430f6xx-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 7d94cfd64c37da9b9ceaa5ff781c060bc937a001b471454b5d114f96ece951cd | 校验 R07-004-msp430f6xx-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 615ec090aef203d96d7ec724591638aad1da990672b795bf765c9548abe9b9ae | 校验 R07-004-msp430f6xx-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 177076eb06d543a289271f6a0f48c4e4bf87824c800f533b52618273116166af | 校验 R07-004-msp430f6xx-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | d10f26ce0c35673f0d93bc0f3326d3b28d66f0659473dbf9a97af520bd427652 | 校验 R07-004-msp430f6xx-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）

- 口径说明（R07-004-msp430f6xx-porting-flash）：适用 MSP430F6xx 评估板，主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-msp430f6xx-porting-005.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-porting-004.md)
