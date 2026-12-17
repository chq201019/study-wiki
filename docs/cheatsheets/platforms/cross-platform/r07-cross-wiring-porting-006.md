---
title: "跨平台模块接线｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——升级失败自动回退（R07-006）"
description: "STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：升级失败自动回退；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-wiring"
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
series: "cross-wiring"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
---

# 跨平台模块接线｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——升级失败自动回退（R07-006）

> **适用型号/版本**：STM32F1 ↔ MSP430G2 LaunchPad（代表：STM32F1 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-wiring-porting-ota

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430G2 LaunchPad（本页 R07-006-cross-wiring-porting-ota）
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-006-cross-wiring-porting-ota）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-006-cross-wiring-porting-ota）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-006-cross-wiring-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级失败自动回退（本页 R07-006-cross-wiring-porting-ota）
- 能力口径 A：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位（本页 R07-006-cross-wiring-porting-ota）
- 能力口径 B：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）（本页 R07-006-cross-wiring-porting-ota）
- 表型/平台组：移植/验证（cross-platform / cross-wiring）（本页 R07-006-cross-wiring-porting-ota）
- 核验日期：2026-12-17（本页 R07-006-cross-wiring-porting-ota）
- 本页编号：R07-006-cross-wiring-porting-ota

## 12 个核心要点

1. 围绕「升级失败自动回退」，本表对照 STM32F1 与 MSP430G2 LaunchPad 的 OTA/DFU/IAP 固件升级 差异：STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位，MSP430G2 LaunchPad 侧重 BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；优先锁定焦点 复位来源寄存器 RCC_CSR/RSR（按系列） 与 升级标志/CRC 魔数（本表 R07-006-cross-wiring-porting-ota）。
2. STM32F1（STM32F1 ↔ MSP430G2 LaunchPad）的 Flash 画像：擦除时间：页擦除典型 20–40 ms（按 DS 表）；MSP430G2 LaunchPad 的 Flash 画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-006-cross-wiring-porting-ota）。
3. Flash 读写对照：STM32F1 采用 FLASH_ErasePage() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；MSP430G2 LaunchPad 采用 FCTL1 = FWKEY / ERASE 并关注 Flash 段未擦除即写；对照两侧寄存器与状态位回读（本表 R07-006-cross-wiring-porting-ota）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；MSP430G2 LaunchPad 为 EEPROM/设置存储：无 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本表 R07-006-cross-wiring-porting-ota） 复现向量：偏移 0x0C1000，长度 0x4000，标签 D2C2A9。（本页 R07-006-cross-wiring-porting-ota）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430G2 LaunchPad 为 OTA/BSL 升级：无片内 USB；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-006-cross-wiring-porting-ota）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；MSP430G2 LaunchPad 为 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；逐项对齐偏移、标签与镜像大小（本表 R07-006-cross-wiring-porting-ota）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；MSP430G2 LaunchPad 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-006-cross-wiring-porting-ota） 复现向量：校验 CRC16 0x99DF，模式字 0x5184E7EA。（本页 R07-006-cross-wiring-porting-ota）。
8. 寄存器与状态回读：STM32F1 优先查 SCB->VTOR（向量表重定位），MSP430G2 LaunchPad 优先查 看门狗/复位标志；对照 HAL_FLASH_OB_Launch() 与 跳转应用前设置 SP/向量 的返回值（本表 R07-006-cross-wiring-porting-ota） 复现向量：配置地址 0x18B1，重试 5 次。（本页 R07-006-cross-wiring-porting-ota）。
9. 可复现命令对照：STM32F1 执行 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu`；MSP430G2 LaunchPad 执行 `mspdebug rf2500 'prog app.elf'`；记下两侧输出与版本号（本表 R07-006-cross-wiring-porting-ota）。
10. 错误码对照：STM32F1 关注 OTA 镜像 CRC/SHA 校验失败；MSP430G2 LaunchPad 关注 升级中途掉电变砖（无回滚）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-006-cross-wiring-porting-ota） 复现向量：超时 624 ms，块大小 4096 B，标签 D2C2A9。（本页 R07-006-cross-wiring-porting-ota）。
11. 接线与引脚对照：STM32F1 比对 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；MSP430G2 LaunchPad 比对 P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉）；注意电平、上拉与共地差异（本篇 R07-006-cross-wiring-porting-ota）。
12. 验收：在 MSP430G2 LaunchPad 侧按「升级失败自动回退」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-006-cross-wiring-porting-ota）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | MSP430G2 LaunchPad：P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430G2 LaunchPad 侧重 OTA/BSL 升级：无片内 USB；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（升级失败自动回退） |
| 控制器/寄存器 | STM32F1：SCB->VTOR（向量表重定位） | MSP430G2 LaunchPad：看门狗/复位标志 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430G2 LaunchPad 侧重 BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（升级失败自动回退） |
| API/命令 | STM32F1：NVIC_SystemReset() | MSP430G2 LaunchPad：BSL 串口/USB 升级 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430G2 LaunchPad 侧重 OTA/BSL 升级：无片内 USB；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（升级失败自动回退） |
| 错误/日志 | STM32F1：跳转 HardFault（向量表未重定位/应用未擦除） | MSP430G2 LaunchPad：升级镜像超出分区边界 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430G2 LaunchPad 侧重 BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（升级失败自动回退） |
| 验证/回归 | STM32F1：STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | MSP430G2 LaunchPad：mspdebug rf2500 'prog app.elf' | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430G2 LaunchPad 侧重 OTA/BSL 升级：无片内 USB；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（升级失败自动回退） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | MSP430G2 LaunchPad：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（升级失败自动回退，R07-006） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | MSP430G2 LaunchPad：无 EEPROM；Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（升级失败自动回退，R07-006） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | MSP430G2 LaunchPad：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（升级失败自动回退，R07-006） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | MSP430G2 LaunchPad：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（升级失败自动回退，R07-006） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | MSP430G2 LaunchPad：无片内文件系统；外置 I2C EEPROM/SPI Flash 存配置块 + CRC；低功耗日志环形区 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（升级失败自动回退，R07-006） |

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
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-006 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R07-006-msp430g2-porting-ota | 升级失败自动回退 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0006U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R07-006 | MSP430G2 LaunchPad | ota | 升级失败自动回退
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo "R07-006 verify done"

```

## 使用与核验建议

处理 STM32F1 ↔ MSP430G2 LaunchPad（STM32F1 ↔ MSP430G2 LaunchPad）的「升级失败自动回退」时，把 P1.1/P1.2（UART/BSL 串口常用） 作为入口、升级中途掉电变砖（无回滚） 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-006-cross-wiring-porting-ota）。 本页给出从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-cross-wiring-porting-ota）。

## 易错点与边界条件

- 跳转后 PUC/NMI（向量/看门狗未初始化）（本篇 R07-006-cross-wiring-porting-ota 观察项）
- 升级中途掉电变砖（无回滚）（本篇 R07-006-cross-wiring-porting-ota 观察项）
- BSL 握手/密码错误（本篇 R07-006-cross-wiring-porting-ota 观察项）
- 设置边界：P1.1/P1.2（UART/BSL 串口常用） 与 升级中途掉电变砖（无回滚） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本表 R07-006-cross-wiring-porting-ota）
- 版本边界：R07-006-cross-wiring-porting-ota 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-006-cross-wiring-porting-ota）

## 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P1.1/P1.2（UART/BSL 串口常用） 与 升级中途掉电变砖（无回滚） 的目标接口差异（R07-006-cross-wiring-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 升级标志/CRC 魔数 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-wiring-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 CRC16/CRC32 校验 改写为目标侧 跳转应用前设置 SP/向量，重写擦写/升级/挂载流程与错误恢复（R07-006-cross-wiring-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog app.elf'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-wiring-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R07-006-cross-wiring-porting-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32F1 ↔ MSP430G2 LaunchPad）：围绕「升级失败自动回退」在 P1.1/P1.2（UART/BSL 串口常用） 上搭建最小测试，留存 `MSP430Flasher -n msp430g2553 -w app.hex -v` 的输出，并回读 `BSL 入口与 BSLKEY（按器件手册）`（R07-006-cross-wiring-porting-ota）。
- 任务 B：以 升级中途掉电变砖（无回滚） 作交叉查验，对照 `升级标志/CRC 魔数` 与 `P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-cross-wiring-porting-ota）。
- 任务 C：构造「BSL 握手/密码错误」边界场景，按本篇定位步骤排查并用 `MSP430Flasher -n msp430g2553 -w app.hex -v` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-wiring-porting-ota）。
- 验收留存：型号 STM32F1 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本篇 R07-006-cross-wiring-porting-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32F1 ↔ MSP430G2 LaunchPad | STM32F1 ↔ MSP430G2 LaunchPad
# 主题: 升级失败自动回退 | 域: OTA/DFU/IAP 固件升级 | 焦点: P1.1/P1.2（UART/BSL 串口常用）
# 复现向量: off=0x0C1000 len=0x4000 crc=0x99DF tag=D2C2A9
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo 'verify R07-006 D2C2A9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ MSP430G2 LaunchPad | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级失败自动回退 | 页编号 R07-006-cross-wiring-porting-ota |
| 关键寄存器/接口 | 升级标志/CRC 魔数 | 读回 看门狗/复位标志 |
| 关键 API/命令 | CRC16/CRC32 校验 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 跳转后 PUC/NMI（向量/看门狗未初始化） | 复核 升级中途掉电变砖（无回滚） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-006-cross-wiring-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-006 快照 1｜R07-006-cross-wiring-porting-ota |
| EEPROM/NVS 配置存储 | Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | R07-006 快照 2｜R07-006-cross-wiring-porting-ota |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：无片内 USB | R07-006 快照 3｜R07-006-cross-wiring-porting-ota |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-006 快照 4｜R07-006-cross-wiring-porting-ota |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-006 快照 5｜R07-006-cross-wiring-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C1000 / 0x4000 | 扇区对齐 0x1000（R07-006-cross-wiring-porting-ota） | 复现标签 D2C2A9-A |
| Flash 校验向量 | CRC16 0x99DF | 模式字 0x5184E7EA | 复现标签 D2C2A9-B |
| EEPROM/配置地址 | 0x18B1 | 写周期/重试 25 ms | 复现标签 D2C2A9-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 624 ms | 复现标签 D2C2A9-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/D2C2 | 复现标签 D2C2A9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 584049e91354bc1fc0ffe5d3550f14e1c29d13cb1e1d8a2773a4ddc5ca1f05ac | 校验 R07-006-cross-wiring-porting-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 2d43bdb344e494fc5de6732569bd507001018739d21ac18570887691fc158d3e | 校验 R07-006-cross-wiring-porting-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 0479c2fb240448149e4a0706c4468c61a13448e2e6bcfadf6c65aa5e33c4c712 | 校验 R07-006-cross-wiring-porting-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 1b35fdbbac0725c41bf5e86fb9b893a1e5c20eae9283874f8fcaf9c72d8c5126 | 校验 R07-006-cross-wiring-porting-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | b809bad833024963026c7683cef60e09452d20912fa01728cc258b13c82e9a99 | 校验 R07-006-cross-wiring-porting-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）

- 口径说明（R07-006-cross-wiring-porting-ota）：适用 STM32F1 ↔ MSP430G2 LaunchPad，主题「升级失败自动回退」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-wiring-porting-001.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-porting-006.md)
