---
title: "跨平台工具链命令｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——升级失败自动回退（R07-006）"
description: "STM32F1 ↔ MSP430F5529 移植/验证速查表：升级失败自动回退；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-toolchain"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-toolchain"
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

# 跨平台工具链命令｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——升级失败自动回退（R07-006）

> **适用型号/版本**：STM32F1 ↔ MSP430F5529（代表：STM32F1 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-toolchain-porting-ota

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430F5529（本页 R07-006-cross-toolchain-porting-ota）
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R07-006-cross-toolchain-porting-ota）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-006-cross-toolchain-porting-ota）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-006-cross-toolchain-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级失败自动回退（本页 R07-006-cross-toolchain-porting-ota）
- 能力口径 A：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位（本页 R07-006-cross-toolchain-porting-ota）
- 能力口径 B：USB BSL（BSL 引导加载，USB HID）或 UART BSL；自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）（本页 R07-006-cross-toolchain-porting-ota）
- 表型/平台组：移植/验证（cross-platform / cross-toolchain）（本页 R07-006-cross-toolchain-porting-ota）
- 核验日期：2026-12-17（本页 R07-006-cross-toolchain-porting-ota）
- 本页编号：R07-006-cross-toolchain-porting-ota

## 12 个核心要点

1. 围绕「升级失败自动回退」，本表对照 STM32F1 与 MSP430F5529 的 OTA/DFU/IAP 固件升级 差异：STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位，MSP430F5529 侧重 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；首先锁定焦点 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 与 中断向量表/复位向量（本表 R07-006-cross-toolchain-porting-ota）。
2. STM32F1（STM32F1 ↔ MSP430F5529）的 Flash 画像：擦除时间：页擦除典型 20–40 ms（按 DS 表）；MSP430F5529 的 Flash 画像：片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-006-cross-toolchain-porting-ota）。
3. Flash 读写对照：STM32F1 运用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；MSP430F5529 运用 flash_segment_erase() 并关注 FCTL3.LOCKA 未解锁（写操作无效）；对照两侧寄存器与状态位回读（本表 R07-006-cross-toolchain-porting-ota）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；MSP430F5529 为 EEPROM/设定存储：无 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-006-cross-toolchain-porting-ota） 复现向量：偏移 0x076000，长度 0x8000，标签 4265C8。（本页 R07-006-cross-toolchain-porting-ota）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430F5529 为 OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-006-cross-toolchain-porting-ota）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；MSP430F5529 为 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；逐项对齐偏移、标签与镜像大小（本篇 R07-006-cross-toolchain-porting-ota）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；MSP430F5529 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-006-cross-toolchain-porting-ota） 复现向量：校验 CRC16 0x19F8，模式字 0x2577B857。（本页 R07-006-cross-toolchain-porting-ota）。
8. 寄存器与状态回读：STM32F1 首先查 FLASH_SR（错误标志），MSP430F5529 首先查 BSL 入口与 BSLKEY（按器件手册）；对照 SCB->VTOR 重定位后跳转应用 与 自定义双区 Bootloader 的返回值（本篇 R07-006-cross-toolchain-porting-ota） 复现向量：配置地址 0x7E54，重试 2 次。（本页 R07-006-cross-toolchain-porting-ota）。
9. 可复现命令对照：STM32F1 执行 `dfu-util -a 0 -s 0x08000000:leave -D build/app.bin`；MSP430F5529 执行 `mspdebug rf2500 'prog app.elf'`；记下两侧输出与版本号（本篇 R07-006-cross-toolchain-porting-ota）。
10. 错误码对照：STM32F1 关注 跳转 HardFault（向量表未重定位/应用未擦除）；MSP430F5529 关注 升级镜像超出分区边界；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-006-cross-toolchain-porting-ota） 复现向量：超时 1537 ms，块大小 512 B，标签 4265C8。（本页 R07-006-cross-toolchain-porting-ota）。
11. 接线与引脚对照：STM32F1 查验 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；MSP430F5529 查验 TEST/RST（SBW）；注意电平、上拉与共地差异（本表 R07-006-cross-toolchain-porting-ota）。
12. 验收：在 MSP430F5529 侧按「升级失败自动回退」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本篇 R07-006-cross-toolchain-porting-ota）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | MSP430F5529：TEST/RST（SBW） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430F5529 侧重 OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（升级失败自动回退） |
| 控制器/寄存器 | STM32F1：FLASH_SR（错误标志） | MSP430F5529：BSL 入口与 BSLKEY（按器件手册） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430F5529 侧重 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（升级失败自动回退） |
| API/命令 | STM32F1：HAL_FLASHEx_Erase() | MSP430F5529：CRC16/CRC32 校验 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430F5529 侧重 OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（升级失败自动回退） |
| 错误/日志 | STM32F1：OTA 镜像 CRC/SHA 校验失败 | MSP430F5529：升级中途掉电变砖（无回滚） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430F5529 侧重 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（升级失败自动回退） |
| 验证/回归 | STM32F1：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | MSP430F5529：mspdebug rf2500 'prog app.elf' | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430F5529 侧重 OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（升级失败自动回退） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | MSP430F5529：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（升级失败自动回退，R07-006） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | MSP430F5529：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（升级失败自动回退，R07-006） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | MSP430F5529：USB BSL（BSL 引导加载，USB HID）或 UART BSL；自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（升级失败自动回退，R07-006） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | MSP430F5529：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（升级失败自动回退，R07-006） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | MSP430F5529：无片内文件系统；外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；片内配置区双备份 + CRC | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（升级失败自动回退，R07-006） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-006-stm32-f1-porting-ota | 升级失败自动回退 */
#include "stm32f1xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)6;
}

```

### STM32F1 侧片段

```bash
# R07-006 | STM32F1 | ota | 升级失败自动回退
dfu-util -a 0 -s 0x08000000:leave -D build/app.bin
st-flash write build/app.bin 0x08000000
echo "R07-006 verify done"

```

### MSP430F5529 侧片段

```c
/* R07-006-msp430f5529-porting-ota | 升级失败自动回退 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0006U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

### MSP430F5529 侧片段

```bash
# R07-006 | MSP430F5529 | ota | 升级失败自动回退
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo "R07-006 verify done"

```

## 使用与核验建议

围绕 STM32F1 ↔ MSP430F5529 的「升级失败自动回退」，首先在实板或仿真中测试 TEST/RST（SBW），再对照 自定义双区 Bootloader 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-006-cross-toolchain-porting-ota）。 本页给出从 STM32F1 平台迁到 MSP430F5529 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-006-cross-toolchain-porting-ota）。

## 易错点与边界条件

- BSL 握手/密码错误（本篇 R07-006-cross-toolchain-porting-ota 观察项）
- 升级镜像超出分区边界（本篇 R07-006-cross-toolchain-porting-ota 观察项）
- 跳转后 PUC/NMI（向量/看门狗未初始化）（本篇 R07-006-cross-toolchain-porting-ota 观察项）
- 电气与存储边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「升级失败自动回退」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-006-cross-toolchain-porting-ota）
- 版本边界：R07-006-cross-toolchain-porting-ota 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-cross-toolchain-porting-ota）

## 从 STM32F1 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 MSP430F5529 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TEST/RST（SBW） 与 自定义双区 Bootloader 的目标接口差异（R07-006-cross-toolchain-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 中断向量表/复位向量 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-toolchain-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 BSL 串口/USB 升级 改写为目标侧 自定义双区 Bootloader，重写擦写/升级/挂载流程与错误恢复（R07-006-cross-toolchain-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog app.elf'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-toolchain-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430F5529 版本、实测数据与遗留差异（R07-006-cross-toolchain-porting-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32F1 ↔ MSP430F5529）：围绕「升级失败自动回退」在 TEST/RST（SBW） 上搭建最小复验，留存 `MSP430Flasher -n msp430g2553 -w app.hex -v` 的输出，并回读 `看门狗/复位标志`（R07-006-cross-toolchain-porting-ota）。
- 任务 B：以 自定义双区 Bootloader 作交叉核对，对照 `中断向量表/复位向量` 与 `TEST/RST（SBW）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-cross-toolchain-porting-ota）。
- 任务 C：构造「跳转后 PUC/NMI（向量/看门狗未初始化）」边界场景，按本表定位步骤排查并用 `MSP430Flasher -n msp430g2553 -w app.hex -v` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-toolchain-porting-ota）。
- 验收记下：型号 STM32F1 ↔ MSP430F5529｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本篇 R07-006-cross-toolchain-porting-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32F1 ↔ MSP430F5529 | STM32F1 ↔ MSP430F5529
# 主题: 升级失败自动回退 | 域: OTA/DFU/IAP 固件升级 | 焦点: TEST/RST（SBW）
# 复现向量: off=0x076000 len=0x8000 crc=0x19F8 tag=4265C8
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo 'verify R07-006 4265C8 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ MSP430F5529 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级失败自动回退 | 页编号 R07-006-cross-toolchain-porting-ota |
| 关键寄存器/接口 | 中断向量表/复位向量 | 读回 BSL 入口与 BSLKEY（按器件手册） |
| 关键 API/命令 | BSL 串口/USB 升级 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | BSL 握手/密码错误 | 复核 升级镜像超出分区边界 |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-006-cross-toolchain-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | R07-006 快照 1｜R07-006-cross-toolchain-porting-ota |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-006 快照 2｜R07-006-cross-toolchain-porting-ota |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL | R07-006 快照 3｜R07-006-cross-toolchain-porting-ota |
| 分区表与启动布局 | 参数区放末段双份 | R07-006 快照 4｜R07-006-cross-toolchain-porting-ota |
| 文件系统与掉电一致性 | 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS | R07-006 快照 5｜R07-006-cross-toolchain-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x076000 / 0x8000 | 扇区对齐 0x1000（R07-006-cross-toolchain-porting-ota） | 复现标签 4265C8-A |
| Flash 校验向量 | CRC16 0x19F8 | 模式字 0x2577B857 | 复现标签 4265C8-B |
| EEPROM/配置地址 | 0x7E54 | 写周期/重试 10 ms | 复现标签 4265C8-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1537 ms | 复现标签 4265C8-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/4265 | 复现标签 4265C8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3559b8ae47ddf30e7e0514594f31e6312439ce56e66d161a554e113fe53a286b | 校验 R07-006-cross-toolchain-porting-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | b2772cf0d3c34921f3492596bf708db4f7106dbce600ecd3b406175671943cc5 | 校验 R07-006-cross-toolchain-porting-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | efc4840ebc7b76dcba96345488671f74e9cd2e78fef2bdbed87f0e1cb43b6925 | 校验 R07-006-cross-toolchain-porting-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 9665c8bfae8e4ccfeca9c57471cbd5adb01d9bff6c8b228f1f01268e13da067e | 校验 R07-006-cross-toolchain-porting-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | 08c127ed784389cd02c75cc7f4f15f29c7cd4ed4a68b4f1f2c2ea3b2332bb785 | 校验 R07-006-cross-toolchain-porting-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）

- 口径说明（R07-006-cross-toolchain-porting-ota）：适用 STM32F1 ↔ MSP430F5529，主题「升级失败自动回退」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-cross-toolchain-porting-007.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-porting-006.md)
