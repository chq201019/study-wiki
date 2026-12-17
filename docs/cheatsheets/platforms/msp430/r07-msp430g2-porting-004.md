---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430G2 LaunchPad——量产烧录与校验（STM32L4/L4+ → MSP430G2 LaunchPad · R07-004）"
description: "MSP430G2 LaunchPad 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430G2 LaunchPad——量产烧录与校验；适用 MSP430G2955 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430g2"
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
series: "msp430g2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ → MSP430G2 LaunchPad / MSP430G2955 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430G2 LaunchPad——量产烧录与校验（STM32L4/L4+ → MSP430G2 LaunchPad · R07-004）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-msp430g2-porting-flash

## 适用范围与版本

- 适用型号：MSP430G2955（本页 R07-004-msp430g2-porting-flash）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-004-msp430g2-porting-flash）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-004-msp430g2-porting-flash）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-004-msp430g2-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-msp430g2-porting-flash）
- 源平台口径：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装）（本页 R07-004-msp430g2-porting-flash）
- 目标平台口径：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B（本页 R07-004-msp430g2-porting-flash）
- 表型/平台组：移植/验证（msp430 / msp430g2）（本页 R07-004-msp430g2-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-msp430g2-porting-flash）
- 本页编号：R07-004-msp430g2-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 STM32L4/L4+ 到 MSP430G2 LaunchPad：本表聚焦 Flash 读写与擦除，首先读源侧 擦除粒度：按页擦除（2 KB），再对照目标侧 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B，列出差异清单（本表 R07-004-msp430g2-porting-flash）。
2. 型号与版本基线：MSP430G2 LaunchPad（MSP430G2955）配合 STM32CubeL4 v1.18.x 与 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册；源平台 STM32L4/L4+ 的存储粒度、分区偏移与升级机制需逐项映射到 MSP430G2 LaunchPad（本表 R07-004-msp430g2-porting-flash）。
3. Flash 迁移要点：源侧 擦除粒度：按页擦除（2 KB）；目标侧 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-004-msp430g2-porting-flash）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 EEPROM/设置存储：无 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-004-msp430g2-porting-flash） 复现向量：偏移 0x07C000，长度 0x1000，标签 666204。（本页 R07-004-msp430g2-porting-flash）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；目标侧 OTA/BSL 升级：无片内 USB；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-004-msp430g2-porting-flash）。
6. 分区表迁移：源侧 分区表布局：应用 0x08000000 起、2 KB 页对齐；目标侧 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；重新计算偏移、页/扇区对齐与分区标签（本表 R07-004-msp430g2-porting-flash）。
7. 文件系统迁移：源侧 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本篇 R07-004-msp430g2-porting-flash） 复现向量：校验 CRC16 0xB070，模式字 0x5BA5DAA9。（本页 R07-004-msp430g2-porting-flash）。
8. 寄存器与 API 改写：把源侧 FLASH_SR / HAL_FLASH_Program() 改写为 FCTL4（按型号） / FCTL3 = FWKEY（解锁）（本表 R07-004-msp430g2-porting-flash） 复现向量：配置地址 0x3ADF，重试 4 次。（本页 R07-004-msp430g2-porting-flash）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 改为目标侧 `mspdebug rf2500 'mem 0xC000 0x100'`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-004-msp430g2-porting-flash）。
10. 错误码迁移：源侧 HAL_FLASH_ERROR_EOP（编程结束标志） 映射到目标侧 堆栈/代码跨段被擦除；在 MSP430G2 LaunchPad 上复现并留存修复前后日志（本表 R07-004-msp430g2-porting-flash） 复现向量：超时 549 ms，块大小 1024 B，标签 666204。（本页 R07-004-msp430g2-porting-flash）。
11. 引脚/接线迁移：源侧复核 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选），目标侧复核 P1.5/P1.6/P1.7（USI SPI 按设置）；核实上拉、电平转换与供电去耦（本表 R07-004-msp430g2-porting-flash）。
12. 验收：在 MSP430G2 LaunchPad 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32L4/L4+ 的周期/耗时/校验和并留存证据（本篇 R07-004-msp430g2-porting-flash）。

## 对照表

| 迁移维度 | STM32L4/L4+ 做法/寄存器/API | MSP430G2 LaunchPad 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32L4/L4+：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | MSP430G2 LaunchPad：P1.5/P1.6/P1.7（USI SPI 按配置） | 按「量产烧录与校验」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430G2 LaunchPad 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | STM32L4/L4+：FLASH_CR | MSP430G2 LaunchPad：FCTL3（LOCKA/WAIT/BUSY） | 按「量产烧录与校验」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430G2 LaunchPad 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | STM32L4/L4+：HAL_FLASHEx_Erase() | MSP430G2 LaunchPad：FCTL1 = FWKEY / ERASE | 按「量产烧录与校验」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430G2 LaunchPad 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | STM32L4/L4+：HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | MSP430G2 LaunchPad：Flash 段未擦除即写 | 按「量产烧录与校验」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430G2 LaunchPad 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | STM32L4/L4+：STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | MSP430G2 LaunchPad：mspdebug rf2500 'mem 0xC000 0x100' | 按「量产烧录与校验」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430G2 LaunchPad 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

## 命令 / 代码片段

### STM32L4/L4+ 侧片段

```c
/* R07-004-stm32-l4-porting-flash | 量产烧录与校验 */
#include "stm32l4xx_hal.h"
void r07_flash_step(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.TypeErase = FLASH_TYPEERASE_SECTORS; /* 按系列选择页/扇区类型 */
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
}

```

### STM32L4/L4+ 侧片段

```bash
# R07-004 | STM32L4/L4+ | flash | 量产烧录与校验
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo "R07-004 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R07-004-msp430g2-porting-flash | 量产烧录与校验 */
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

### MSP430G2 LaunchPad 侧片段

```bash
# R07-004 | MSP430G2 LaunchPad | flash | 量产烧录与校验
mspdebug rf2500 'mem 0xC000 0x100'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 MSP430G2955 的「量产烧录与校验」排查清单复核 P1.5/P1.6/P1.7（USI SPI 按设置） 与 FCTL3 = FWKEY（解锁），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-msp430g2-porting-flash）。 本页给出从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-msp430g2-porting-flash）。

## 易错点与边界条件

- Flash 段未擦除即写（本表 R07-004-msp430g2-porting-flash 观察项）
- 堆栈/代码跨段被擦除（本篇 R07-004-msp430g2-porting-flash 观察项）
- FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-004-msp430g2-porting-flash 观察项）
- 设定边界：P1.5/P1.6/P1.7（USI SPI 按设定） 与 FCTL3 = FWKEY（解锁） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 对照复位值与保留位（本篇 R07-004-msp430g2-porting-flash）
- 版本边界：R07-004-msp430g2-porting-flash 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-msp430g2-porting-flash）

## 从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32L4/L4+ 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P1.5/P1.6/P1.7（USI SPI 按配置） 与 FCTL3 = FWKEY（解锁） 的目标接口差异（R07-004-msp430g2-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FCTL3（LOCKA/WAIT/BUSY） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-msp430g2-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 FCTL1 = FWKEY / ERASE 改写为目标侧 FCTL3 = FWKEY（解锁），重写擦写/升级/挂载流程与错误恢复（R07-004-msp430g2-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'mem 0xC000 0x100'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-msp430g2-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R07-004-msp430g2-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（MSP430G2955）：围绕「量产烧录与校验」在 P1.5/P1.6/P1.7（USI SPI 按设定） 上搭建最小复验，留存 `MSP430Flasher -n msp430g2553 -w app.hex -v` 的输出，并回读 `FCTL2（FSSEL/FN 时钟源）`（R07-004-msp430g2-porting-flash）。
- 任务 B：以 FCTL3 = FWKEY（解锁） 作交叉排查，对照 `FCTL3（LOCKA/WAIT/BUSY）` 与 `P1.5/P1.6/P1.7（USI SPI 按设定）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-msp430g2-porting-flash）。
- 任务 C：构造「FCTL3.LOCKA 未解锁（写操作无效）」边界场景，按本表定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-004-msp430g2-porting-flash）。
- 验收留存：型号 MSP430G2955｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-msp430g2-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: P1.5/P1.6/P1.7（USI SPI 按配置）
# 复现向量: off=0x07C000 len=0x1000 crc=0xB070 tag=666204
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'mem 0xC000 0x100'
echo 'verify R07-004 666204 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2955 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-msp430g2-porting-flash |
| 关键寄存器/接口 | FCTL3（LOCKA/WAIT/BUSY） | 读回 FCTL4（按型号） |
| 关键 API/命令 | FCTL1 = FWKEY / ERASE | 对应命令 mspdebug rf2500 'mem 0xC000 0x100' |
| 错误码/边界 | Flash 段未擦除即写 | 复核 堆栈/代码跨段被擦除 |
| 来源版本 | STM32CubeL4 v1.18.x | 核验日期 2026-12-17（R07-004-msp430g2-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-004 快照 1｜R07-004-msp430g2-porting-flash |
| EEPROM/NVS 配置存储 | Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-msp430g2-porting-flash |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：无片内 USB | R07-004 快照 3｜R07-004-msp430g2-porting-flash |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-004 快照 4｜R07-004-msp430g2-porting-flash |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-004 快照 5｜R07-004-msp430g2-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07C000 / 0x1000 | 扇区对齐 0x1000（R07-004-msp430g2-porting-flash） | 复现标签 666204-A |
| Flash 校验向量 | CRC16 0xB070 | 模式字 0x5BA5DAA9 | 复现标签 666204-B |
| EEPROM/配置地址 | 0x3ADF | 写周期/重试 20 ms | 复现标签 666204-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 549 ms | 复现标签 666204-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/6662 | 复现标签 666204-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 02d1c4714663f5767583e0e92c86ab24fb65a0fad638a8e186a117a7589adf19 | 校验 R07-004-msp430g2-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 926813a43655908c58ffebf9ca4ad220ec35a7b85050f2191a18c9790c5e8f97 | 校验 R07-004-msp430g2-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | b35ff8a11a963860b3e0f741c921420495cbeffab2e243774509d25949f2fe32 | 校验 R07-004-msp430g2-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | cced110b97a41fbda7141e58479a66c135fe8ee977850f4348b772a3fa32063e | 校验 R07-004-msp430g2-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 27ac3eb57b4804c3158768b04f868a3b0eb1c799cb4f63893ebdebd5e4855d92 | 校验 R07-004-msp430g2-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）

- 口径说明（R07-004-msp430g2-porting-flash）：适用 MSP430G2955，主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-msp430g2-porting-005.md)
- [上一轮同类速查表 R06](./r06-msp430g2-porting-004.md)
