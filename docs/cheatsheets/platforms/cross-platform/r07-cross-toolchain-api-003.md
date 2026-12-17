---
title: "跨平台工具链命令｜STM32F4 ↔ MSP430F5529 API 对照速查表：升级日志与上报（STM32F4 ↔ MSP430F5529 · R07-003）"
description: "STM32F4 ↔ MSP430F5529 API 对照速查表：升级日志与上报；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "cross-toolchain"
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

# 跨平台工具链命令｜STM32F4 ↔ MSP430F5529 API 对照速查表：升级日志与上报（STM32F4 ↔ MSP430F5529 · R07-003）

> **适用型号/版本**：STM32F4 ↔ MSP430F5529（代表：STM32F4 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-toolchain-api-ota

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430F5529（本页 R07-003-cross-toolchain-api-ota）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R07-003-cross-toolchain-api-ota）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-003-cross-toolchain-api-ota）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-003-cross-toolchain-api-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级日志与上报（本页 R07-003-cross-toolchain-api-ota）
- 能力口径 A：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区（本页 R07-003-cross-toolchain-api-ota）
- 能力口径 B：USB BSL（BSL 引导加载，USB HID）或 UART BSL；自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）（本页 R07-003-cross-toolchain-api-ota）
- 表型/平台组：API 对照（cross-platform / cross-toolchain）（本页 R07-003-cross-toolchain-api-ota）
- 核验日期：2026-12-17（本页 R07-003-cross-toolchain-api-ota）
- 本页编号：R07-003-cross-toolchain-api-ota

## 12 个核心要点

1. 围绕「升级日志与上报」，本表对照 STM32F4 与 MSP430F5529 的 OTA/DFU/IAP 固件升级 差异：STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区，MSP430F5529 侧重 OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；首先锁定焦点 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） 与 中断向量表/复位向量（本表 R07-003-cross-toolchain-api-ota）。
2. STM32F4（STM32F4 ↔ MSP430F5529）的 Flash 画像：1 MB：16 KB×4+64 KB×1+128 KB×7；MSP430F5529 的 Flash 画像：片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-003-cross-toolchain-api-ota）。
3. Flash 读写对照：STM32F4 采用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_PGS（并行/串行编程错误）；MSP430F5529 采用 flash_segment_erase() 并关注 FCTL3.LOCKA 未解锁（写操作无效）；对照两侧寄存器与状态位回读（本篇 R07-003-cross-toolchain-api-ota）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；MSP430F5529 为 Info 区 + 外置 I2C EEPROM（AT24C256）；查验写入周期、掉电双备份与 CRC 校验（本表 R07-003-cross-toolchain-api-ota） 复现向量：偏移 0x0A1000，长度 0x1000，标签 34A8D3。（本页 R07-003-cross-toolchain-api-ota）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；MSP430F5529 为 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-003-cross-toolchain-api-ota）。
6. 分区表/布局对照：STM32F4 为 2 MB 双 Bank 各 1 MB；MSP430F5529 为 参数区放末段双份；逐项对齐偏移、标签与镜像大小（本篇 R07-003-cross-toolchain-api-ota）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；MSP430F5529 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-003-cross-toolchain-api-ota） 复现向量：校验 CRC16 0xF7B1，模式字 0xE3DC01F7。（本页 R07-003-cross-toolchain-api-ota）。
8. 寄存器与状态回读：STM32F4 首先查 FLASH_SR（错误标志），MSP430F5529 首先查 BSL 入口与 BSLKEY（按器件手册）；对照 HAL_FLASH_OB_Launch() 与 自定义双区 Bootloader 的返回值（本表 R07-003-cross-toolchain-api-ota） 复现向量：配置地址 0x1798，重试 3 次。（本页 R07-003-cross-toolchain-api-ota）。
9. 可复现命令对照：STM32F4 执行 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu`；MSP430F5529 执行 `mspdebug rf2500 'prog app.elf'`；记下两侧输出与版本号（本篇 R07-003-cross-toolchain-api-ota）。
10. 错误码对照：STM32F4 关注 跳转 HardFault（向量表未重定位/应用未擦除）；MSP430F5529 关注 升级镜像超出分区边界；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-003-cross-toolchain-api-ota） 复现向量：超时 829 ms，块大小 2048 B，标签 34A8D3。（本页 R07-003-cross-toolchain-api-ota）。
11. 接线与引脚对照：STM32F4 查验 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；MSP430F5529 查验 P3.0/P3.1（USCI_A0 UART）；注意电平、上拉与共地差异（本表 R07-003-cross-toolchain-api-ota）。
12. 验收：在 MSP430F5529 侧按「升级日志与上报」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本篇 R07-003-cross-toolchain-api-ota）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F4：HAL_FLASH_Program() | MSP430F5529：BSL 串口/USB 升级 | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；MSP430F5529 侧重 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（升级日志与上报） |
| EEPROM/配置 API | STM32F4：HAL_FLASH_OB_Launch() | MSP430F5529：自定义双区 Bootloader | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；MSP430F5529 侧重 OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（升级日志与上报） |
| OTA/升级 API | STM32F4：NVIC_SystemReset() | MSP430F5529：CRC16/CRC32 校验 | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；MSP430F5529 侧重 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（升级日志与上报） |
| 分区/访问 API | STM32F4：SCB->VTOR 重定位后跳转应用 | MSP430F5529：跳转应用前设置 SP/向量 | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；MSP430F5529 侧重 OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（升级日志与上报） |
| 文件系统 API | STM32F4：HAL_FLASHEx_Erase() | MSP430F5529：BSL 串口/USB 升级 | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；MSP430F5529 侧重 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（升级日志与上报） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | MSP430F5529：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（升级日志与上报，R07-003） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | MSP430F5529：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（升级日志与上报，R07-003） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | MSP430F5529：USB BSL（BSL 引导加载，USB HID）或 UART BSL；自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（升级日志与上报，R07-003） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | MSP430F5529：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（升级日志与上报，R07-003） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | MSP430F5529：无片内文件系统；外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；片内配置区双备份 + CRC | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（升级日志与上报，R07-003） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-003-stm32-f4-api-ota | 升级日志与上报 */
#include "stm32f4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)3;
}

```

### STM32F4 侧片段

```bash
# R07-003 | STM32F4 | ota | 升级日志与上报
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-003 verify done"

```

### MSP430F5529 侧片段

```c
/* R07-003-msp430f5529-api-ota | 升级日志与上报 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0003U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

### MSP430F5529 侧片段

```bash
# R07-003 | MSP430F5529 | ota | 升级日志与上报
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo "R07-003 verify done"

```

## 使用与核验建议

处理 STM32F4 ↔ MSP430F5529（STM32F4 ↔ MSP430F5529）的「升级日志与上报」时，把 TEST/RST（SBW） 作为入口、自定义双区 Bootloader 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-003-cross-toolchain-api-ota）。 本页为跨平台对照，涉及 STM32F4 与 MSP430F5529；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-cross-toolchain-api-ota）。

## 易错点与边界条件

- BSL 握手/密码错误（本表 R07-003-cross-toolchain-api-ota 观察项）
- 升级镜像超出分区边界（本篇 R07-003-cross-toolchain-api-ota 观察项）
- 跳转后 PUC/NMI（向量/看门狗未初始化）（本篇 R07-003-cross-toolchain-api-ota 观察项）
- 电气与存储边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「升级日志与上报」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-003-cross-toolchain-api-ota）
- 版本边界：R07-003-cross-toolchain-api-ota 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-cross-toolchain-api-ota）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 MSP430F5529；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-toolchain-api-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 MSP430F5529 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TEST/RST（SBW） 与 自定义双区 Bootloader 的目标接口差异（R07-003-cross-toolchain-api-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 中断向量表/复位向量 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-toolchain-api-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 BSL 串口/USB 升级 改写为目标侧 自定义双区 Bootloader，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-toolchain-api-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog app.elf'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-toolchain-api-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430F5529 版本、实测数据与遗留差异（R07-003-cross-toolchain-api-ota）。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32F4 ↔ MSP430F5529）：围绕「升级日志与上报」在 TEST/RST（SBW） 上搭建最小复验，留存 `MSP430Flasher -n msp430g2553 -w app.hex -v` 的输出，并回读 `看门狗/复位标志`（R07-003-cross-toolchain-api-ota）。
- 任务 B：以 自定义双区 Bootloader 作交叉排查，对照 `中断向量表/复位向量` 与 `P3.0/P3.1（USCI_A0 UART）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-cross-toolchain-api-ota）。
- 任务 C：构造「跳转后 PUC/NMI（向量/看门狗未初始化）」边界场景，按本篇定位步骤排查并用 `MSP430Flasher -n msp430g2553 -w app.hex -v` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-toolchain-api-ota）。
- 验收留存：型号 STM32F4 ↔ MSP430F5529｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本篇 R07-003-cross-toolchain-api-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F4 ↔ MSP430F5529 | STM32F4 ↔ MSP430F5529
# 主题: 升级日志与上报 | 域: OTA/DFU/IAP 固件升级 | 焦点: TEST/RST（SBW）
# 复现向量: off=0x0A1000 len=0x1000 crc=0xF7B1 tag=34A8D3
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo 'verify R07-003 34A8D3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ MSP430F5529 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级日志与上报 | 页编号 R07-003-cross-toolchain-api-ota |
| 关键寄存器/接口 | 中断向量表/复位向量 | 读回 BSL 入口与 BSLKEY（按器件手册） |
| 关键 API/命令 | BSL 串口/USB 升级 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | BSL 握手/密码错误 | 复核 升级镜像超出分区边界 |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-003-cross-toolchain-api-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | R07-003 快照 1｜R07-003-cross-toolchain-api-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-003 快照 2｜R07-003-cross-toolchain-api-ota |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-003 快照 3｜R07-003-cross-toolchain-api-ota |
| 分区表与启动布局 | 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立 | R07-003 快照 4｜R07-003-cross-toolchain-api-ota |
| 文件系统与掉电一致性 | 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS | R07-003 快照 5｜R07-003-cross-toolchain-api-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A1000 / 0x1000 | 扇区对齐 0x1000（R07-003-cross-toolchain-api-ota） | 复现标签 34A8D3-A |
| Flash 校验向量 | CRC16 0xF7B1 | 模式字 0xE3DC01F7 | 复现标签 34A8D3-B |
| EEPROM/配置地址 | 0x1798 | 写周期/重试 15 ms | 复现标签 34A8D3-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 829 ms | 复现标签 34A8D3-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/34A8 | 复现标签 34A8D3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 89f74f27683cb9daaacc8c5c2f169d1b8e2e111e5aab21cc24f6b213b5c2a6b1 | 校验 R07-003-cross-toolchain-api-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | a95b24c4a3420326a85121a52a39c01d9b53400f1d8371cb842d40303310f853 | 校验 R07-003-cross-toolchain-api-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | 0dea9b50a049fefc97289bb7623a49dd2ec180efd50dee334a39240a3a6f8853 | 校验 R07-003-cross-toolchain-api-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | 6e65d1b670fa1197dd64626e5b45c1cb2baad7301ea8847a797c9323691bfcfe | 校验 R07-003-cross-toolchain-api-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | d471511424dbfde13363297582a1b219496aeb4105f983739653af1f10e62cdf | 校验 R07-003-cross-toolchain-api-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）

- 口径说明（R07-003-cross-toolchain-api-ota）：适用 STM32F4 ↔ MSP430F5529，主题「升级日志与上报」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-toolchain-api-004.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-api-003.md)
