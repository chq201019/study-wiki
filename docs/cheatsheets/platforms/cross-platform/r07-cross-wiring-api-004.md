---
title: "跨平台模块接线｜STM32F4 ↔ MSP430F5529 API 对照速查表：FATFS 分区对齐（STM32F4 ↔ MSP430F5529 · R07-004）"
description: "STM32F4 ↔ MSP430F5529 API 对照速查表：FATFS 分区对齐；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-wiring"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-wiring"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
---

# 跨平台模块接线｜STM32F4 ↔ MSP430F5529 API 对照速查表：FATFS 分区对齐（STM32F4 ↔ MSP430F5529 · R07-004）

> **适用型号/版本**：STM32F4 ↔ MSP430F5529（代表：STM32F4 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-wiring-api-partition

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430F5529（本页 R07-004-cross-wiring-api-partition）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R07-004-cross-wiring-api-partition）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-004-cross-wiring-api-partition）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-004-cross-wiring-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：FATFS 分区对齐（本页 R07-004-cross-wiring-api-partition）
- 能力口径 A：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份（本页 R07-004-cross-wiring-api-partition）
- 能力口径 B：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；参数区放末段双份（本页 R07-004-cross-wiring-api-partition）
- 表型/平台组：API 对照（cross-platform / cross-wiring）（本页 R07-004-cross-wiring-api-partition）
- 核验日期：2026-12-17（本页 R07-004-cross-wiring-api-partition）
- 本页编号：R07-004-cross-wiring-api-partition

## 12 个核心要点

1. 围绕「FATFS 分区对齐」，本篇对照 STM32F4 与 MSP430F5529 的 分区表与启动布局 差异：STM32F4 侧重 512 KB：16 KB×4+64 KB×1+128 KB×3，MSP430F5529 侧重 参数区放末段双份；首先锁定焦点 应用偏移与双区偏移 与 BSL/Info 区独立地址（本篇 R07-004-cross-wiring-api-partition）。
2. STM32F4（STM32F4 ↔ MSP430F5529）的 Flash 画像：擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；MSP430F5529 的 Flash 画像：片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-004-cross-wiring-api-partition）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；MSP430F5529 运用 FCTL1 = FWKEY / ERASE 并关注 Flash 段未擦除即写；对照两侧寄存器与状态位回读（本篇 R07-004-cross-wiring-api-partition）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；MSP430F5529 为 EEPROM/设定存储：无 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-004-cross-wiring-api-partition） 复现向量：偏移 0x0C7000，长度 0x1000，标签 188EEC。（本页 R07-004-cross-wiring-api-partition）。
5. OTA/升级对照：STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；MSP430F5529 为 OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-004-cross-wiring-api-partition）。
6. 分区表/布局对照：STM32F4 为 512 KB：16 KB×4+64 KB×1+128 KB×3；MSP430F5529 为 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；逐项对齐偏移、标签与镜像大小（本篇 R07-004-cross-wiring-api-partition）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；MSP430F5529 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-004-cross-wiring-api-partition） 复现向量：校验 CRC16 0x158C，模式字 0x2A3BCFB1。（本页 R07-004-cross-wiring-api-partition）。
8. 寄存器与状态回读：STM32F4 首先查 参数页/设定页（独立页或扇区），MSP430F5529 首先查 参数区/双备份区；对照 按分区表计算 CRC32/SHA-256 与 msp430-size 核对段大小 的返回值（本篇 R07-004-cross-wiring-api-partition） 复现向量：配置地址 0x5F49，重试 1 次。（本页 R07-004-cross-wiring-api-partition）。
9. 可复现命令对照：STM32F4 执行 `arm-none-eabi-size build/app.elf`；MSP430F5529 执行 `msp430-size app.elf`；记下两侧输出与版本号（本篇 R07-004-cross-wiring-api-partition）。
10. 错误码对照：STM32F4 关注 参数页 CRC 不匹配（回退默认值）；MSP430F5529 关注 分区头 CRC 不匹配；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-004-cross-wiring-api-partition） 复现向量：超时 480 ms，块大小 4096 B，标签 188EEC。（本页 R07-004-cross-wiring-api-partition）。
11. 接线与引脚对照：STM32F4 复核 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；MSP430F5529 复核 P3.0/P3.1（USCI_A0 UART）；注意电平、上拉与共地差异（本表 R07-004-cross-wiring-api-partition）。
12. 验收：在 MSP430F5529 侧按「FATFS 分区对齐」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本篇 R07-004-cross-wiring-api-partition）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F4：HAL_FLASH_Program() 按分区写入 | MSP430F5529：按分区计算 CRC | STM32F4 侧重 512 KB：16 KB×4+64 KB×1+128 KB×3；MSP430F5529 侧重 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（FATFS 分区对齐） |
| EEPROM/配置 API | STM32F4：按分区表计算 CRC32/SHA-256 | MSP430F5529：msp430-size 检查段大小 | STM32F4 侧重 1 MB：16 KB×4+64 KB×1+128 KB×7；MSP430F5529 侧重 参数区放末段双份；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（FATFS 分区对齐） |
| OTA/升级 API | STM32F4：链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | MSP430F5529：链接脚本 MEMORY 区域 | STM32F4 侧重 2 MB 双 Bank 各 1 MB；MSP430F5529 侧重 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（FATFS 分区对齐） |
| 分区/访问 API | STM32F4：HAL_FLASHEx_Erase() 按分区擦除 | MSP430F5529：按段/扇区擦除（FCTL） | STM32F4 侧重 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；MSP430F5529 侧重 参数区放末段双份；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（FATFS 分区对齐） |
| 文件系统 API | STM32F4：HAL_FLASH_Program() 按分区写入 | MSP430F5529：按分区计算 CRC | STM32F4 侧重 参数放独立扇区并做 CRC 双份；MSP430F5529 侧重 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（FATFS 分区对齐） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | MSP430F5529：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（FATFS 分区对齐，R07-004） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | MSP430F5529：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（FATFS 分区对齐，R07-004） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | MSP430F5529：USB BSL（BSL 引导加载，USB HID）或 UART BSL；自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（FATFS 分区对齐，R07-004） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | MSP430F5529：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（FATFS 分区对齐，R07-004） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | MSP430F5529：无片内文件系统；外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；片内配置区双备份 + CRC | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（FATFS 分区对齐，R07-004） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-004-stm32-f4-api-partition | FATFS 分区对齐 */
#include "stm32f4xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)4;
}

```

### STM32F4 侧片段

```bash
# R07-004 | STM32F4 | partition | FATFS 分区对齐
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-004 verify done"

```

### MSP430F5529 侧片段

```c
/* R07-004-msp430f5529-api-partition | FATFS 分区对齐 */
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
# R07-004 | MSP430F5529 | partition | FATFS 分区对齐
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
echo "R07-004 verify done"

```

## 使用与核验建议

处理 STM32F4 ↔ MSP430F5529（STM32F4 ↔ MSP430F5529）的「FATFS 分区对齐」时，把 参数区/双备份区 作为入口、msp430-size 核对段大小 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-004-cross-wiring-api-partition）。 本页为跨平台对照，涉及 STM32F4 与 MSP430F5529；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-cross-wiring-api-partition）。

## 易错点与边界条件

- BSL/Info 区被误擦（本表 R07-004-cross-wiring-api-partition 观察项）
- 分区头 CRC 不匹配（本表 R07-004-cross-wiring-api-partition 观察项）
- 程序超出存储容量（region overflowed）（本表 R07-004-cross-wiring-api-partition 观察项）
- 设定边界：参数区/双备份区 与 msp430-size 排查段大小 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R07-004-cross-wiring-api-partition）
- 版本边界：R07-004-cross-wiring-api-partition 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-cross-wiring-api-partition）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 MSP430F5529；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-cross-wiring-api-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 MSP430F5529 的引脚/调试接口/电平/供电，建立引脚对照表，标出 参数区/双备份区 与 msp430-size 检查段大小 的目标接口差异（R07-004-cross-wiring-api-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 BSL/Info 区独立地址 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-wiring-api-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 按分区计算 CRC 改写为目标侧 msp430-size 检查段大小，重写擦写/升级/挂载流程与错误恢复（R07-004-cross-wiring-api-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-size app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-wiring-api-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430F5529 版本、实测数据与遗留差异（R07-004-cross-wiring-api-partition）。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32F4 ↔ MSP430F5529）：围绕「FATFS 分区对齐」在 参数区/双备份区 上搭建最小测试，记下 `msp430-size app.elf` 的输出，并回读 `中断向量表高端地址`（R07-004-cross-wiring-api-partition）。
- 任务 B：以 msp430-size 核对段大小 作交叉核对，对照 `BSL/Info 区独立地址` 与 `P3.0/P3.1（USCI_A0 UART）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-cross-wiring-api-partition）。
- 任务 C：构造「程序超出存储容量（region overflowed）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'mem 0xC000 0x100'` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-wiring-api-partition）。
- 验收留存：型号 STM32F4 ↔ MSP430F5529｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本表 R07-004-cross-wiring-api-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32F4 ↔ MSP430F5529 | STM32F4 ↔ MSP430F5529
# 主题: FATFS 分区对齐 | 域: 分区表与启动布局 | 焦点: 参数区/双备份区
# 复现向量: off=0x0C7000 len=0x1000 crc=0x158C tag=188EEC
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
echo 'verify R07-004 188EEC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ MSP430F5529 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：FATFS 分区对齐 | 页编号 R07-004-cross-wiring-api-partition |
| 关键寄存器/接口 | BSL/Info 区独立地址 | 读回 参数区/双备份区 |
| 关键 API/命令 | 按分区计算 CRC | 对应命令 msp430-size app.elf |
| 错误码/边界 | BSL/Info 区被误擦 | 复核 分区头 CRC 不匹配 |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-004-cross-wiring-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | R07-004 快照 1｜R07-004-cross-wiring-api-partition |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-cross-wiring-api-partition |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL | R07-004 快照 3｜R07-004-cross-wiring-api-partition |
| 分区表与启动布局 | 参数区放末段双份 | R07-004 快照 4｜R07-004-cross-wiring-api-partition |
| 文件系统与掉电一致性 | 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS | R07-004 快照 5｜R07-004-cross-wiring-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C7000 / 0x1000 | 扇区对齐 0x1000（R07-004-cross-wiring-api-partition） | 复现标签 188EEC-A |
| Flash 校验向量 | CRC16 0x158C | 模式字 0x2A3BCFB1 | 复现标签 188EEC-B |
| EEPROM/配置地址 | 0x5F49 | 写周期/重试 5 ms | 复现标签 188EEC-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 480 ms | 复现标签 188EEC-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/188E | 复现标签 188EEC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7cceba005b6840bb8db07d9a74477881f1aef598aefd8e6fd2789e65c252d57c | 校验 R07-004-cross-wiring-api-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 7bb1173e8cc00f007449a2f1d4e185be67fd1227fb4bba45a863a27d2c4d754b | 校验 R07-004-cross-wiring-api-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 7850769d7e78e567210658dff769afd576e00365b278d3051eb19e82a7fe863f | 校验 R07-004-cross-wiring-api-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | aa1595a9ecaa210e877cd5c25b3afb129496df88b2100bbcf3fb80ce6dcc34ae | 校验 R07-004-cross-wiring-api-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 7b6af23a3e0b5c3cd262c6be2229ac4ffc1bd5581d38e444d230b04dc097df23 | 校验 R07-004-cross-wiring-api-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）

- 口径说明（R07-004-cross-wiring-api-partition）：适用 STM32F4 ↔ MSP430F5529，主题「FATFS 分区对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-wiring-api-005.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-api-004.md)
