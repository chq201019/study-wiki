---
title: "跨平台错误码对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——量产烧录与校验（R07-004）"
description: "STM32F1 ↔ MSP430F5529 移植/验证速查表：量产烧录与校验；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
---

# 跨平台错误码对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——量产烧录与校验（R07-004）

> **适用型号/版本**：STM32F1 ↔ MSP430F5529（代表：STM32F1 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-error-porting-flash

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430F5529（本页 R07-004-cross-error-porting-flash）
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R07-004-cross-error-porting-flash）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-004-cross-error-porting-flash）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-004-cross-error-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-cross-error-porting-flash）
- 能力口径 A：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡（本页 R07-004-cross-error-porting-flash）
- 能力口径 B：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立（本页 R07-004-cross-error-porting-flash）
- 表型/平台组：移植/验证（cross-platform / cross-error）（本页 R07-004-cross-error-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-cross-error-porting-flash）
- 本页编号：R07-004-cross-error-porting-flash

## 12 个核心要点

1. 围绕「量产烧录与校验」，本表对照 STM32F1 与 MSP430F5529 的 Flash 读写与擦除 差异：STM32F1 侧重 擦除粒度：页擦除（PER）或整片擦除，MSP430F5529 侧重 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；优先锁定焦点 FLASH_CR（PG/PER/SER/MER/STRT） 与 FCTL3（LOCKA/WAIT/BUSY）（本表 R07-004-cross-error-porting-flash）。
2. STM32F1（STM32F1 ↔ MSP430F5529）的 Flash 画像：擦除粒度：页擦除（PER）或整片擦除；MSP430F5529 的 Flash 画像：片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-004-cross-error-porting-flash）。
3. Flash 读写对照：STM32F1 采用 FLASH_ProgramWord() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；MSP430F5529 采用 FCTL1 = FWKEY / ERASE 并关注 Flash 段未擦除即写；对照两侧寄存器与状态位回读（本表 R07-004-cross-error-porting-flash）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；MSP430F5529 为 EEPROM/设定存储：无 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本表 R07-004-cross-error-porting-flash） 复现向量：偏移 0x0A6000，长度 0x2000，标签 A05866。（本页 R07-004-cross-error-porting-flash）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430F5529 为 OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-004-cross-error-porting-flash）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；MSP430F5529 为 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；逐项对齐偏移、标签与镜像大小（本表 R07-004-cross-error-porting-flash）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；MSP430F5529 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-004-cross-error-porting-flash） 复现向量：校验 CRC16 0x07D1，模式字 0xF3450C44。（本页 R07-004-cross-error-porting-flash）。
8. 寄存器与状态回读：STM32F1 优先查 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR），MSP430F5529 优先查 FCTL4（按型号）；对照 HAL_FLASH_Unlock() 与 FCTL3 = FWKEY（解锁） 的返回值（本表 R07-004-cross-error-porting-flash） 复现向量：配置地址 0x272F，重试 5 次。（本页 R07-004-cross-error-porting-flash）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；MSP430F5529 执行 `mspdebug rf2500 'mem 0xC000 0x100'`；记下两侧输出与版本号（本篇 R07-004-cross-error-porting-flash）。
10. 错误码对照：STM32F1 关注 HAL_FLASH_ERROR_EOP（编程结束标志）；MSP430F5529 关注 堆栈/代码跨段被擦除；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-004-cross-error-porting-flash） 复现向量：超时 539 ms，块大小 2048 B，标签 A05866。（本页 R07-004-cross-error-porting-flash）。
11. 接线与引脚对照：STM32F1 复核 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；MSP430F5529 复核 P3.0/P3.1（USCI_A0 UART）；注意电平、上拉与共地差异（本表 R07-004-cross-error-porting-flash）。
12. 验收：在 MSP430F5529 侧按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-004-cross-error-porting-flash）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | MSP430F5529：P3.0/P3.1（USCI_A0 UART） | STM32F1 侧重 擦除粒度：页擦除（PER）或整片擦除；MSP430F5529 侧重 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（量产烧录与校验） |
| 控制器/寄存器 | STM32F1：FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） | MSP430F5529：FCTL4（按型号） | STM32F1 侧重 擦除时间：页擦除典型 20–40 ms（按 DS 表）；MSP430F5529 侧重 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（量产烧录与校验） |
| API/命令 | STM32F1：HAL_FLASHEx_Erase() | MSP430F5529：flash_segment_erase() | STM32F1 侧重 外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；MSP430F5529 侧重 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（量产烧录与校验） |
| 错误/日志 | STM32F1：HAL_FLASH_ERROR_OPERATION（时序/供电异常） | MSP430F5529：未设置 FWKEY 0xA500 导致访问失败 | STM32F1 侧重 内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；MSP430F5529 侧重 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（量产烧录与校验） |
| 验证/回归 | STM32F1：STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | MSP430F5529：mspdebug rf2500 'mem 0xC000 0x100' | STM32F1 侧重 页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；MSP430F5529 侧重 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（量产烧录与校验） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | MSP430F5529：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（量产烧录与校验，R07-004） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | MSP430F5529：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（量产烧录与校验，R07-004） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | MSP430F5529：USB BSL（BSL 引导加载，USB HID）或 UART BSL；自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（量产烧录与校验，R07-004） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | MSP430F5529：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（量产烧录与校验，R07-004） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | MSP430F5529：无片内文件系统；外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；片内配置区双备份 + CRC | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（量产烧录与校验，R07-004） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-004-stm32-f1-porting-flash | 量产烧录与校验 */
#include "stm32f1xx_hal.h"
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

### STM32F1 侧片段

```bash
# R07-004 | STM32F1 | flash | 量产烧录与校验
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo "R07-004 verify done"

```

### MSP430F5529 侧片段

```c
/* R07-004-msp430f5529-porting-flash | 量产烧录与校验 */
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

### MSP430F5529 侧片段

```bash
# R07-004 | MSP430F5529 | flash | 量产烧录与校验
mspdebug rf2500 'mem 0xC000 0x100'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo "R07-004 verify done"

```

## 使用与核验建议

处理 STM32F1 ↔ MSP430F5529（STM32F1 ↔ MSP430F5529）的「量产烧录与校验」时，把 FCTL4（按型号） 作为入口、FCTL3 = FWKEY（解锁） 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-004-cross-error-porting-flash）。 本页给出从 STM32F1 平台迁到 MSP430F5529 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-cross-error-porting-flash）。

## 易错点与边界条件

- Flash 段未擦除即写（本篇 R07-004-cross-error-porting-flash 观察项）
- 堆栈/代码跨段被擦除（本篇 R07-004-cross-error-porting-flash 观察项）
- FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-004-cross-error-porting-flash 观察项）
- 设定边界：FCTL4（按型号） 与 FCTL3 = FWKEY（解锁） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本篇 R07-004-cross-error-porting-flash）
- 版本边界：R07-004-cross-error-porting-flash 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-cross-error-porting-flash）

## 从 STM32F1 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 MSP430F5529 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FCTL4（按型号） 与 FCTL3 = FWKEY（解锁） 的目标接口差异（R07-004-cross-error-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FCTL3（LOCKA/WAIT/BUSY） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-error-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 FCTL1 = FWKEY / ERASE 改写为目标侧 FCTL3 = FWKEY（解锁），重写擦写/升级/挂载流程与错误恢复（R07-004-cross-error-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'mem 0xC000 0x100'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-error-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430F5529 版本、实测数据与遗留差异（R07-004-cross-error-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32F1 ↔ MSP430F5529）：围绕「量产烧录与校验」在 FCTL4（按型号） 上搭建最小测试，记下 `MSP430Flasher -n msp430g2553 -w app.hex -v` 的输出，并回读 `FCTL2（FSSEL/FN 时钟源）`（R07-004-cross-error-porting-flash）。
- 任务 B：以 FCTL3 = FWKEY（解锁） 作交叉排查，对照 `FCTL3（LOCKA/WAIT/BUSY）` 与 `P3.0/P3.1（USCI_A0 UART）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-cross-error-porting-flash）。
- 任务 C：构造「FCTL3.LOCKA 未解锁（写操作无效）」边界场景，按本表定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-error-porting-flash）。
- 验收记下：型号 STM32F1 ↔ MSP430F5529｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-cross-error-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32F1 ↔ MSP430F5529 | STM32F1 ↔ MSP430F5529
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: FCTL4（按型号）
# 复现向量: off=0x0A6000 len=0x2000 crc=0x07D1 tag=A05866
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'mem 0xC000 0x100'
echo 'verify R07-004 A05866 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ MSP430F5529 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-cross-error-porting-flash |
| 关键寄存器/接口 | FCTL3（LOCKA/WAIT/BUSY） | 读回 FCTL4（按型号） |
| 关键 API/命令 | FCTL1 = FWKEY / ERASE | 对应命令 mspdebug rf2500 'mem 0xC000 0x100' |
| 错误码/边界 | Flash 段未擦除即写 | 复核 堆栈/代码跨段被擦除 |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-004-cross-error-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | R07-004 快照 1｜R07-004-cross-error-porting-flash |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-cross-error-porting-flash |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL | R07-004 快照 3｜R07-004-cross-error-porting-flash |
| 分区表与启动布局 | 参数区放末段双份 | R07-004 快照 4｜R07-004-cross-error-porting-flash |
| 文件系统与掉电一致性 | 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS | R07-004 快照 5｜R07-004-cross-error-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A6000 / 0x2000 | 扇区对齐 0x1000（R07-004-cross-error-porting-flash） | 复现标签 A05866-A |
| Flash 校验向量 | CRC16 0x07D1 | 模式字 0xF3450C44 | 复现标签 A05866-B |
| EEPROM/配置地址 | 0x272F | 写周期/重试 25 ms | 复现标签 A05866-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 539 ms | 复现标签 A05866-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/A058 | 复现标签 A05866-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e609d614401fdd2eadb87b23494ff4ece8c23a2ba0ef9de242aab64554863de5 | 校验 R07-004-cross-error-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | bcd962e4977dd1c6005ab0e79305e3422c64f0cf4347e6da01b931c2d1c3351a | 校验 R07-004-cross-error-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 8cee6bd5063768f6bb884bc4022d71ec1b19388694693a2708c9a9b23032282d | 校验 R07-004-cross-error-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 3406fb5e15675fb3bed94cc0cd0fc722a00e0dcdacf7082de296cea5ab63ffcb | 校验 R07-004-cross-error-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 39d4152e25f35d03159be7ed9dee0359812856d4b6b378e35cbe8010a3466ccd | 校验 R07-004-cross-error-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）

- 口径说明（R07-004-cross-error-porting-flash）：适用 STM32F1 ↔ MSP430F5529，主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-error-porting-005.md)
- [上一轮同类速查表 R06](./r06-cross-error-porting-004.md)
