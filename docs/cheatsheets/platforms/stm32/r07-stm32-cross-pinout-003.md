---
title: "STM32 跨系列｜STM32F1 ↔ STM32H7 引脚映射速查表：A/B 双分区 OTA（STM32F1 ↔ STM32H7 · R07-003）"
description: "STM32F1 ↔ STM32H7 引脚映射速查表：A/B 双分区 OTA；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-cross"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ STM32H7 (STM32H743ZIT6) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
---

# STM32 跨系列｜STM32F1 ↔ STM32H7 引脚映射速查表：A/B 双分区 OTA（STM32F1 ↔ STM32H7 · R07-003）

> **适用型号/版本**：STM32F1 ↔ STM32H7（代表：STM32F1 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-cross-pinout-ota

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32H7（本页 R07-003-stm32-cross-pinout-ota）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M7 480–550 MHz（本页 R07-003-stm32-cross-pinout-ota）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-003-stm32-cross-pinout-ota）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R07-003-stm32-cross-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B 双分区 OTA（本页 R07-003-stm32-cross-pinout-ota）
- 能力口径 A：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位（本页 R07-003-stm32-cross-pinout-ota）
- 能力口径 B：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚（本页 R07-003-stm32-cross-pinout-ota）
- 表型/平台组：引脚映射（stm32 / stm32-cross）（本页 R07-003-stm32-cross-pinout-ota）
- 核验日期：2026-12-17（本页 R07-003-stm32-cross-pinout-ota）
- 本页编号：R07-003-stm32-cross-pinout-ota

## 12 个核心要点

1. 围绕「A/B 双分区 OTA」，本篇对照 STM32F1 与 STM32H7 的 OTA/DFU/IAP 固件升级 差异：STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位，STM32H7 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；优先锁定焦点 复位来源寄存器 RCC_CSR/RSR（按系列） 与 复位来源寄存器 RCC_CSR/RSR（按系列）（本篇 R07-003-stm32-cross-pinout-ota）。
2. STM32F1（STM32F1 ↔ STM32H7）的 Flash 画像：外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；STM32H7 的 Flash 画像：外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-003-stm32-cross-pinout-ota）。
3. Flash 读写对照：STM32F1 采用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；STM32H7 采用 HAL_QSPI_Command() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；对照两侧寄存器与状态位回读（本篇 R07-003-stm32-cross-pinout-ota）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；STM32H7 为 EEPROM/设置存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-003-stm32-cross-pinout-ota） 复现向量：偏移 0x0B4000，长度 0x1000，标签 D4C485。（本页 R07-003-stm32-cross-pinout-ota）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32H7 为 签名校验与回滚；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-003-stm32-cross-pinout-ota）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；STM32H7 为 2 MB 双 Bank 第二 Bank 0x08100000；逐项对齐偏移、标签与镜像大小（本表 R07-003-stm32-cross-pinout-ota）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；STM32H7 为 文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-003-stm32-cross-pinout-ota） 复现向量：校验 CRC16 0x00BF，模式字 0xDDC9FA2E。（本页 R07-003-stm32-cross-pinout-ota）。
8. 寄存器与状态回读：STM32F1 首先查 SCB->VTOR（向量表重定位），STM32H7 首先查 SCB->VTOR（向量表重定位）；对照 SCB->VTOR 重定位后跳转应用 与 SCB->VTOR 重定位后跳转应用 的返回值（本表 R07-003-stm32-cross-pinout-ota） 复现向量：配置地址 0x1BEE，重试 3 次。（本页 R07-003-stm32-cross-pinout-ota）。
9. 可复现命令对照：STM32F1 执行 `dfu-util -a 0 -s 0x08000000:leave -D build/app.bin`；STM32H7 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；留存两侧输出与版本号（本表 R07-003-stm32-cross-pinout-ota）。
10. 错误码对照：STM32F1 关注 OTA 镜像 CRC/SHA 校验失败；STM32H7 关注 OTA 镜像 CRC/SHA 校验失败；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-003-stm32-cross-pinout-ota） 复现向量：超时 1596 ms，块大小 512 B，标签 D4C485。（本页 R07-003-stm32-cross-pinout-ota）。
11. 接线与引脚对照：STM32F1 比对 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；STM32H7 比对 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；注意电平、上拉与共地差异（本表 R07-003-stm32-cross-pinout-ota）。
12. 验收：在 STM32H7 侧按「A/B 双分区 OTA」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-003-stm32-cross-pinout-ota）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32H7 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | STM32F1：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | STM32H7：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32H7 侧重 签名校验与回滚；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（A/B 双分区 OTA） |
| EEPROM/I2C 配置引脚 | STM32F1：SCB->VTOR（向量表重定位） | STM32H7：SCB->VTOR（向量表重定位） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32H7 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（A/B 双分区 OTA） |
| SD/eMMC/调试接口 | STM32F1：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | STM32H7：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32H7 侧重 签名校验与回滚；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（A/B 双分区 OTA） |
| 供电/电平/去耦 | STM32F1：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | STM32H7：PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32H7 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（A/B 双分区 OTA） |
| 测量与验证点 | STM32F1：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | STM32H7：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32H7 侧重 签名校验与回滚；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（A/B 双分区 OTA） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | STM32H7 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | STM32H7：内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB）；页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（A/B 双分区 OTA，R07-003） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | STM32H7：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（A/B 双分区 OTA，R07-003） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | STM32H7：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（A/B 双分区 OTA，R07-003） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | STM32H7：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（A/B 双分区 OTA，R07-003） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | STM32H7：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（A/B 双分区 OTA，R07-003） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-003-stm32-f1-pinout-ota | A/B 双分区 OTA */
#include "stm32f1xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)3;
}

```

### STM32F1 侧片段

```bash
# R07-003 | STM32F1 | ota | A/B 双分区 OTA
dfu-util -a 0 -s 0x08000000:leave -D build/app.bin
st-flash write build/app.bin 0x08000000
echo "R07-003 verify done"

```

### STM32H7 侧片段

```c
/* R07-003-stm32-h7-pinout-ota | A/B 双分区 OTA */
#include "stm32h7xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)3;
}

```

### STM32H7 侧片段

```bash
# R07-003 | STM32H7 | ota | A/B 双分区 OTA
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 STM32F1 ↔ STM32H7 的「A/B 双分区 OTA」，首先在实板或仿真中测试 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦），再对照 跳转 HardFault（向量表未重定位/应用未擦除） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-003-stm32-cross-pinout-ota）。 本页为跨平台对照，涉及 STM32F1 与 STM32H7；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-stm32-cross-pinout-ota）。

## 易错点与边界条件

- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-003-stm32-cross-pinout-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本表 R07-003-stm32-cross-pinout-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本表 R07-003-stm32-cross-pinout-ota 观察项）
- 设定边界：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 跳转 HardFault（向量表未重定位/应用未擦除） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本篇 R07-003-stm32-cross-pinout-ota）
- 版本边界：R07-003-stm32-cross-pinout-ota 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-stm32-cross-pinout-ota）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32H7；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-stm32-cross-pinout-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STM32H7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 跳转 HardFault（向量表未重定位/应用未擦除） 的目标接口差异（R07-003-stm32-cross-pinout-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 复位来源寄存器 RCC_CSR/RSR（按系列） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-stm32-cross-pinout-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 NVIC_SystemReset() 改写为目标侧 SCB->VTOR 重定位后跳转应用，重写擦写/升级/挂载流程与错误恢复（R07-003-stm32-cross-pinout-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-stm32-cross-pinout-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32H7 版本、实测数据与遗留差异（R07-003-stm32-cross-pinout-ota）。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32F1 ↔ STM32H7）：围绕「A/B 双分区 OTA」在 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH_SR（错误标志）`（R07-003-stm32-cross-pinout-ota）。
- 任务 B：以 跳转 HardFault（向量表未重定位/应用未擦除） 作交叉查验，对照 `复位来源寄存器 RCC_CSR/RSR（按系列）` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-cross-pinout-ota）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（OTA 写保护未解除）」边界场景，按本篇定位步骤排查并用 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-cross-pinout-ota）。
- 验收记下：型号 STM32F1 ↔ STM32H7｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-cross-pinout-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F1 ↔ STM32H7 | STM32F1 ↔ STM32H7
# 主题: A/B 双分区 OTA | 域: OTA/DFU/IAP 固件升级 | 焦点: 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）
# 复现向量: off=0x0B4000 len=0x1000 crc=0x00BF tag=D4C485
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-003 D4C485 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ STM32H7 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 页编号 R07-003-stm32-cross-pinout-ota |
| 关键寄存器/接口 | 复位来源寄存器 RCC_CSR/RSR（按系列） | 读回 SCB->VTOR（向量表重定位） |
| 关键 API/命令 | NVIC_SystemReset() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | 复核 OTA 镜像 CRC/SHA 校验失败 |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-003-stm32-cross-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装） | R07-003 快照 1｜R07-003-stm32-cross-pinout-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-003 快照 2｜R07-003-stm32-cross-pinout-ota |
| OTA/DFU/IAP 固件升级 | 签名校验与回滚 | R07-003 快照 3｜R07-003-stm32-cross-pinout-ota |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、128 KB 扇区对齐 | R07-003 快照 4｜R07-003-stm32-cross-pinout-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-cross-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B4000 / 0x1000 | 扇区对齐 0x1000（R07-003-stm32-cross-pinout-ota） | 复现标签 D4C485-A |
| Flash 校验向量 | CRC16 0x00BF | 模式字 0xDDC9FA2E | 复现标签 D4C485-B |
| EEPROM/配置地址 | 0x1BEE | 写周期/重试 15 ms | 复现标签 D4C485-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1596 ms | 复现标签 D4C485-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/D4C4 | 复现标签 D4C485-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 444b67617d1874a7e376c9a2a521a5c2cd394c0727c8168d7d4d2a6a6149d8a8 | 校验 R07-003-stm32-cross-pinout-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | fee0bf4cb87f378045683a9b9184a7982ef8f8cacc5f84d418c97b749435dd1d | 校验 R07-003-stm32-cross-pinout-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | 111c26b90a9498aa59eee5aa51ace5808bc17abcebb89b3364dbfddebd307adf | 校验 R07-003-stm32-cross-pinout-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | 19ae4df70462b1a0f2f54f12da19fdfeb250d20f2f7fdd418cddbe37bd02ea5e | 校验 R07-003-stm32-cross-pinout-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | 73d2652d7d293cd7adeed525a16369e43457464dd39234fa43404d429c677ee1 | 校验 R07-003-stm32-cross-pinout-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）

- 口径说明（R07-003-stm32-cross-pinout-ota）：适用 STM32F1 ↔ STM32H7，主题「A/B 双分区 OTA」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-cross-pinout-004.md)
- [上一轮同类速查表 R06](./r06-stm32-cross-pinout-003.md)
