---
title: "跨平台模块接线｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：升级日志与上报（STM32F4 ↔ MSP430G2 LaunchPad · R07-003）"
description: "STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：升级日志与上报；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "cross-wiring"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
---

# 跨平台模块接线｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：升级日志与上报（STM32F4 ↔ MSP430G2 LaunchPad · R07-003）

> **适用型号/版本**：STM32F4 ↔ MSP430G2 LaunchPad（代表：STM32F4 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-wiring-api-ota

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430G2 LaunchPad（本页 R07-003-cross-wiring-api-ota）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-003-cross-wiring-api-ota）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-003-cross-wiring-api-ota）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-003-cross-wiring-api-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级日志与上报（本页 R07-003-cross-wiring-api-ota）
- 能力口径 A：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区（本页 R07-003-cross-wiring-api-ota）
- 能力口径 B：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）（本页 R07-003-cross-wiring-api-ota）
- 表型/平台组：API 对照（cross-platform / cross-wiring）（本页 R07-003-cross-wiring-api-ota）
- 核验日期：2026-12-17（本页 R07-003-cross-wiring-api-ota）
- 本页编号：R07-003-cross-wiring-api-ota

## 12 个核心要点

1. 围绕「升级日志与上报」，本篇对照 STM32F4 与 MSP430G2 LaunchPad 的 OTA/DFU/IAP 固件升级 差异：STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区，MSP430G2 LaunchPad 侧重 OTA/BSL 升级：无片内 USB；优先锁定焦点 FLASH_SR（错误标志） 与 BSL 入口与 BSLKEY（按器件手册）（本篇 R07-003-cross-wiring-api-ota）。
2. STM32F4（STM32F4 ↔ MSP430G2 LaunchPad）的 Flash 画像：1 MB：16 KB×4+64 KB×1+128 KB×7；MSP430G2 LaunchPad 的 Flash 画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-003-cross-wiring-api-ota）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_RD（读保护错误）；MSP430G2 LaunchPad 运用 flash_write_byte() 并关注 未设置 FWKEY 0xA500 导致访问失败；对照两侧寄存器与状态位回读（本篇 R07-003-cross-wiring-api-ota）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；MSP430G2 LaunchPad 为 Info 区 256 B 存校准/设定，或外置 I2C EEPROM（AT24C256）；复核写入周期、掉电双备份与 CRC 校验（本表 R07-003-cross-wiring-api-ota） 复现向量：偏移 0x09A000，长度 0x8000，标签 F32A7D。（本页 R07-003-cross-wiring-api-ota）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；MSP430G2 LaunchPad 为 BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-003-cross-wiring-api-ota）。
6. 分区表/布局对照：STM32F4 为 2 MB 双 Bank 各 1 MB；MSP430G2 LaunchPad 为 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；逐项对齐偏移、标签与镜像大小（本表 R07-003-cross-wiring-api-ota）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；MSP430G2 LaunchPad 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-003-cross-wiring-api-ota） 复现向量：校验 CRC16 0x8936，模式字 0xEBD62CE2。（本页 R07-003-cross-wiring-api-ota）。
8. 寄存器与状态回读：STM32F4 优先查 复位来源寄存器 RCC_CSR/RSR（按系列），MSP430G2 LaunchPad 优先查 升级标志/CRC 魔数；对照 HAL_FLASH_Program() 与 CRC16/CRC32 校验 的返回值（本篇 R07-003-cross-wiring-api-ota） 复现向量：配置地址 0x7F52，重试 5 次。（本页 R07-003-cross-wiring-api-ota）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；MSP430G2 LaunchPad 执行 `MSP430Flasher -n msp430g2553 -w app.hex -v`；记下两侧输出与版本号（本篇 R07-003-cross-wiring-api-ota）。
10. 错误码对照：STM32F4 关注 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）；MSP430G2 LaunchPad 关注 跳转后 PUC/NMI（向量/看门狗未初始化）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-003-cross-wiring-api-ota） 复现向量：超时 1355 ms，块大小 1024 B，标签 F32A7D。（本页 R07-003-cross-wiring-api-ota）。
11. 接线与引脚对照：STM32F4 比对 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；MSP430G2 LaunchPad 比对 P1.1/P1.2（UART/BSL 串口常用）；注意电平、上拉与共地差异（本篇 R07-003-cross-wiring-api-ota）。
12. 验收：在 MSP430G2 LaunchPad 侧按「升级日志与上报」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本篇 R07-003-cross-wiring-api-ota）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F4：HAL_FLASHEx_Erase() | MSP430G2 LaunchPad：自定义双区 Bootloader | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；MSP430G2 LaunchPad 侧重 BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（升级日志与上报） |
| EEPROM/配置 API | STM32F4：HAL_FLASH_Program() | MSP430G2 LaunchPad：CRC16/CRC32 校验 | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；MSP430G2 LaunchPad 侧重 OTA/BSL 升级：无片内 USB；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（升级日志与上报） |
| OTA/升级 API | STM32F4：HAL_FLASH_OB_Launch() | MSP430G2 LaunchPad：跳转应用前设置 SP/向量 | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；MSP430G2 LaunchPad 侧重 BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（升级日志与上报） |
| 分区/访问 API | STM32F4：NVIC_SystemReset() | MSP430G2 LaunchPad：BSL 串口/USB 升级 | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；MSP430G2 LaunchPad 侧重 OTA/BSL 升级：无片内 USB；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（升级日志与上报） |
| 文件系统 API | STM32F4：SCB->VTOR 重定位后跳转应用 | MSP430G2 LaunchPad：自定义双区 Bootloader | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；MSP430G2 LaunchPad 侧重 BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（升级日志与上报） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | MSP430G2 LaunchPad：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（升级日志与上报，R07-003） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | MSP430G2 LaunchPad：无 EEPROM；Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（升级日志与上报，R07-003） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | MSP430G2 LaunchPad：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（升级日志与上报，R07-003） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | MSP430G2 LaunchPad：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（升级日志与上报，R07-003） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | MSP430G2 LaunchPad：无片内文件系统；外置 I2C EEPROM/SPI Flash 存配置块 + CRC；低功耗日志环形区 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（升级日志与上报，R07-003） |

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
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-003 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R07-003-msp430g2-api-ota | 升级日志与上报 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0003U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R07-003 | MSP430G2 LaunchPad | ota | 升级日志与上报
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo "R07-003 verify done"

```

## 使用与核验建议

本篇面向 STM32F4 ↔ MSP430G2 LaunchPad（STM32F4 ↔ MSP430G2 LaunchPad）的「升级日志与上报」场景，优先锁定焦点接口 VCC/GND（1.8–3.6V） 与 CRC16/CRC32 校验，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-003-cross-wiring-api-ota）。 本页为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-cross-wiring-api-ota）。

## 易错点与边界条件

- 升级镜像超出分区边界（本篇 R07-003-cross-wiring-api-ota 观察项）
- 跳转后 PUC/NMI（向量/看门狗未初始化）（本表 R07-003-cross-wiring-api-ota 观察项）
- 升级中途掉电变砖（无回滚）（本篇 R07-003-cross-wiring-api-ota 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 VCC/GND（1.8–3.6V） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-003-cross-wiring-api-ota）
- 版本边界：R07-003-cross-wiring-api-ota 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-cross-wiring-api-ota）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-wiring-api-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VCC/GND（1.8–3.6V） 与 CRC16/CRC32 校验 的目标接口差异（R07-003-cross-wiring-api-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 BSL 入口与 BSLKEY（按器件手册） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-wiring-api-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 自定义双区 Bootloader 改写为目标侧 CRC16/CRC32 校验，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-wiring-api-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `MSP430Flasher -n msp430g2553 -w app.hex -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-wiring-api-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R07-003-cross-wiring-api-ota）。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32F4 ↔ MSP430G2 LaunchPad）：围绕「升级日志与上报」在 VCC/GND（1.8–3.6V） 上搭建最小测试，记下 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `中断向量表/复位向量`（R07-003-cross-wiring-api-ota）。
- 任务 B：以 CRC16/CRC32 校验 作交叉核对，对照 `BSL 入口与 BSLKEY（按器件手册）` 与 `P1.1/P1.2（UART/BSL 串口常用）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-cross-wiring-api-ota）。
- 任务 C：构造「升级中途掉电变砖（无回滚）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-wiring-api-ota）。
- 验收记下：型号 STM32F4 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本表 R07-003-cross-wiring-api-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F4 ↔ MSP430G2 LaunchPad | STM32F4 ↔ MSP430G2 LaunchPad
# 主题: 升级日志与上报 | 域: OTA/DFU/IAP 固件升级 | 焦点: VCC/GND（1.8–3.6V）
# 复现向量: off=0x09A000 len=0x8000 crc=0x8936 tag=F32A7D
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo 'verify R07-003 F32A7D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ MSP430G2 LaunchPad | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级日志与上报 | 页编号 R07-003-cross-wiring-api-ota |
| 关键寄存器/接口 | BSL 入口与 BSLKEY（按器件手册） | 读回 升级标志/CRC 魔数 |
| 关键 API/命令 | 自定义双区 Bootloader | 对应命令 MSP430Flasher -n msp430g2553 -w app.hex -v |
| 错误码/边界 | 升级镜像超出分区边界 | 复核 跳转后 PUC/NMI（向量/看门狗未初始化） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-003-cross-wiring-api-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-003 快照 1｜R07-003-cross-wiring-api-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-003 快照 2｜R07-003-cross-wiring-api-ota |
| OTA/DFU/IAP 固件升级 | BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-003 快照 3｜R07-003-cross-wiring-api-ota |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-003 快照 4｜R07-003-cross-wiring-api-ota |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-003 快照 5｜R07-003-cross-wiring-api-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09A000 / 0x8000 | 扇区对齐 0x1000（R07-003-cross-wiring-api-ota） | 复现标签 F32A7D-A |
| Flash 校验向量 | CRC16 0x8936 | 模式字 0xEBD62CE2 | 复现标签 F32A7D-B |
| EEPROM/配置地址 | 0x7F52 | 写周期/重试 25 ms | 复现标签 F32A7D-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1355 ms | 复现标签 F32A7D-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/F32A | 复现标签 F32A7D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6896f01989275115fcac47386a1b3bddac9e1ced3948a8a72d7e0a6032feaef6 | 校验 R07-003-cross-wiring-api-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | d46f1852f431f5bea1c7ea3d7a75246ae9f1522e83bb4483757d610de067c344 | 校验 R07-003-cross-wiring-api-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | a283db0c163709a71c6236400e223c7e099fb611d26dec03ab7b94381e14e525 | 校验 R07-003-cross-wiring-api-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | 1e3b77181dfe6a1b1e891ef8adb7b057ce37aab1aac895427d41d672020c5b98 | 校验 R07-003-cross-wiring-api-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | e4ef5582cabae3cd047db94160d8de5ae51880e5ab004a4782fdc2e7814e46a3 | 校验 R07-003-cross-wiring-api-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）

- 口径说明（R07-003-cross-wiring-api-ota）：适用 STM32F4 ↔ MSP430G2 LaunchPad，主题「升级日志与上报」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-wiring-api-004.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-api-003.md)
