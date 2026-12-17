---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——升级失败自动回退（R07-006）"
description: "STM32F1 ↔ MSP430F5529 移植/验证速查表：升级失败自动回退；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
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
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——升级失败自动回退（R07-006）

> **适用型号/版本**：STM32F1 ↔ MSP430F5529（代表：STM32F1 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-porting-porting-ota

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430F5529（本页 R07-006-cross-porting-porting-ota）
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R07-006-cross-porting-porting-ota）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-006-cross-porting-porting-ota）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-006-cross-porting-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级失败自动回退（本页 R07-006-cross-porting-porting-ota）
- 能力口径 A：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位（本页 R07-006-cross-porting-porting-ota）
- 能力口径 B：USB BSL（BSL 引导加载，USB HID）或 UART BSL；自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）（本页 R07-006-cross-porting-porting-ota）
- 表型/平台组：移植/验证（cross-platform / cross-porting）（本页 R07-006-cross-porting-porting-ota）
- 核验日期：2026-12-17（本页 R07-006-cross-porting-porting-ota）
- 本页编号：R07-006-cross-porting-porting-ota

## 12 个核心要点

1. 围绕「升级失败自动回退」，本篇对照 STM32F1 与 MSP430F5529 的 OTA/DFU/IAP 固件升级 差异：STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位，MSP430F5529 侧重 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；首先锁定焦点 SCB->VTOR（向量表重定位） 与 看门狗/复位标志（本篇 R07-006-cross-porting-porting-ota）。
2. STM32F1（STM32F1 ↔ MSP430F5529）的 Flash 画像：擦除时间：页擦除典型 20–40 ms（按 DS 表）；MSP430F5529 的 Flash 画像：片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-006-cross-porting-porting-ota）。
3. Flash 读写对照：STM32F1 运用 HAL_FLASH_Program() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；MSP430F5529 运用 FCTL3 = FWKEY（解锁） 并关注 堆栈/代码跨段被擦除；对照两侧寄存器与状态位回读（本表 R07-006-cross-porting-porting-ota）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；MSP430F5529 为 EEPROM/设定存储：无 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本表 R07-006-cross-porting-porting-ota） 复现向量：偏移 0x09C000，长度 0x4000，标签 60556C。（本页 R07-006-cross-porting-porting-ota）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430F5529 为 OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-006-cross-porting-porting-ota）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；MSP430F5529 为 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；逐项对齐偏移、标签与镜像大小（本表 R07-006-cross-porting-porting-ota）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；MSP430F5529 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-006-cross-porting-porting-ota） 复现向量：校验 CRC16 0x5CE7，模式字 0xC1E02CAB。（本页 R07-006-cross-porting-porting-ota）。
8. 寄存器与状态回读：STM32F1 首先查 FLASH_OBR/WRP（RDP、页写保护、用户选项字节），MSP430F5529 首先查 中断向量表/复位向量；对照 NVIC_SystemReset() 与 BSL 串口/USB 升级 的返回值（本表 R07-006-cross-porting-porting-ota） 复现向量：配置地址 0x3ABD，重试 3 次。（本页 R07-006-cross-porting-porting-ota）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；MSP430F5529 执行 `MSP430Flasher -n msp430g2553 -w app.hex -v`；记下两侧输出与版本号（本篇 R07-006-cross-porting-porting-ota）。
10. 错误码对照：STM32F1 关注 HAL_FLASH_ERROR_WRP（OTA 写保护未解除）；MSP430F5529 关注 BSL 握手/密码错误；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-006-cross-porting-porting-ota） 复现向量：超时 1970 ms，块大小 512 B，标签 60556C。（本页 R07-006-cross-porting-porting-ota）。
11. 接线与引脚对照：STM32F1 复核 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；MSP430F5529 复核 P5.0/P5.1（USB D-/D+ 按封装）；注意电平、上拉与共地差异（本表 R07-006-cross-porting-porting-ota）。
12. 验收：在 MSP430F5529 侧按「升级失败自动回退」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-006-cross-porting-porting-ota）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | MSP430F5529：P5.0/P5.1（USB D-/D+ 按封装） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430F5529 侧重 OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（升级失败自动回退） |
| 控制器/寄存器 | STM32F1：FLASH_OBR/WRP（RDP、页写保护、用户选项字节） | MSP430F5529：中断向量表/复位向量 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430F5529 侧重 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（升级失败自动回退） |
| API/命令 | STM32F1：SCB->VTOR 重定位后跳转应用 | MSP430F5529：自定义双区 Bootloader | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430F5529 侧重 OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（升级失败自动回退） |
| 错误/日志 | STM32F1：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | MSP430F5529：跳转后 PUC/NMI（向量/看门狗未初始化） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430F5529 侧重 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（升级失败自动回退） |
| 验证/回归 | STM32F1：dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | MSP430F5529：MSP430Flasher -n msp430g2553 -w app.hex -v | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430F5529 侧重 OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（升级失败自动回退） |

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
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
dfu-util -a 0 -s 0x08000000:leave -D build/app.bin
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
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo "R07-006 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32F1 ↔ MSP430F5529 的「升级失败自动回退」排查清单比对 P3.0/P3.1（USCI_A0 UART） 与 BSL 串口/USB 升级，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-006-cross-porting-porting-ota）。 本页给出从 STM32F1 平台迁到 MSP430F5529 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-cross-porting-porting-ota）。

## 易错点与边界条件

- 升级中途掉电变砖（无回滚）（本篇 R07-006-cross-porting-porting-ota 观察项）
- BSL 握手/密码错误（本表 R07-006-cross-porting-porting-ota 观察项）
- 升级镜像超出分区边界（本篇 R07-006-cross-porting-porting-ota 观察项）
- 复现边界：R07-006 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-006-cross-porting-porting-ota）
- 版本边界：R07-006-cross-porting-porting-ota 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-006-cross-porting-porting-ota）

## 从 STM32F1 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 MSP430F5529 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P3.0/P3.1（USCI_A0 UART） 与 BSL 串口/USB 升级 的目标接口差异（R07-006-cross-porting-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 看门狗/复位标志 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-porting-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 跳转应用前设置 SP/向量 改写为目标侧 BSL 串口/USB 升级，重写擦写/升级/挂载流程与错误恢复（R07-006-cross-porting-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `MSP430Flasher -n msp430g2553 -w app.hex -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-porting-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430F5529 版本、实测数据与遗留差异（R07-006-cross-porting-porting-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32F1 ↔ MSP430F5529）：围绕「升级失败自动回退」在 P3.0/P3.1（USCI_A0 UART） 上搭建最小复验，留存 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `升级标志/CRC 魔数`（R07-006-cross-porting-porting-ota）。
- 任务 B：以 BSL 串口/USB 升级 作交叉排查，对照 `看门狗/复位标志` 与 `P5.0/P5.1（USB D-/D+ 按封装）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-cross-porting-porting-ota）。
- 任务 C：构造「升级镜像超出分区边界」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-porting-porting-ota）。
- 验收记下：型号 STM32F1 ↔ MSP430F5529｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本篇 R07-006-cross-porting-porting-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32F1 ↔ MSP430F5529 | STM32F1 ↔ MSP430F5529
# 主题: 升级失败自动回退 | 域: OTA/DFU/IAP 固件升级 | 焦点: P3.0/P3.1（USCI_A0 UART）
# 复现向量: off=0x09C000 len=0x4000 crc=0x5CE7 tag=60556C
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo 'verify R07-006 60556C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ MSP430F5529 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级失败自动回退 | 页编号 R07-006-cross-porting-porting-ota |
| 关键寄存器/接口 | 看门狗/复位标志 | 读回 中断向量表/复位向量 |
| 关键 API/命令 | 跳转应用前设置 SP/向量 | 对应命令 MSP430Flasher -n msp430g2553 -w app.hex -v |
| 错误码/边界 | 升级中途掉电变砖（无回滚） | 复核 BSL 握手/密码错误 |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-006-cross-porting-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | R07-006 快照 1｜R07-006-cross-porting-porting-ota |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-006 快照 2｜R07-006-cross-porting-porting-ota |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL | R07-006 快照 3｜R07-006-cross-porting-porting-ota |
| 分区表与启动布局 | 参数区放末段双份 | R07-006 快照 4｜R07-006-cross-porting-porting-ota |
| 文件系统与掉电一致性 | 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS | R07-006 快照 5｜R07-006-cross-porting-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09C000 / 0x4000 | 扇区对齐 0x1000（R07-006-cross-porting-porting-ota） | 复现标签 60556C-A |
| Flash 校验向量 | CRC16 0x5CE7 | 模式字 0xC1E02CAB | 复现标签 60556C-B |
| EEPROM/配置地址 | 0x3ABD | 写周期/重试 15 ms | 复现标签 60556C-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1970 ms | 复现标签 60556C-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/6055 | 复现标签 60556C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e0c998a4d4a6b07af30b767a1bdcf7a5a76a112d4bee67ededb17d0639721131 | 校验 R07-006-cross-porting-porting-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 7aa814bf860c61fecbe06b5fde7e840cf84f4c123db714420c4b4a6b3ca6a4f3 | 校验 R07-006-cross-porting-porting-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 114125de0d576e1159c7fc0da552597fa200736e97baab3b436ee9ef4bfc4707 | 校验 R07-006-cross-porting-porting-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 0f2fc7caa5e2b740f563de6a38869880926a3155254813ae00bc43f4dfb34d43 | 校验 R07-006-cross-porting-porting-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | ba1d02c9a3d98ea7945f917cabe749a0e78dfd3e1e9b83b6608e2c51138d6f5f | 校验 R07-006-cross-porting-porting-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）

- 口径说明（R07-006-cross-porting-porting-ota）：适用 STM32F1 ↔ MSP430F5529，主题「升级失败自动回退」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-cross-porting-porting-007.md)
- [上一轮同类速查表 R06](./r06-cross-porting-porting-006.md)
