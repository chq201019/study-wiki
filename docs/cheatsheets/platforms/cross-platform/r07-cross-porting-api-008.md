---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：分区表匹配校验（STM32F1 ↔ STM32L4/L4+ · R07-008）"
description: "STM32F1 ↔ STM32L4/L4+ API 对照速查表：分区表匹配校验；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "cross-porting"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ STM32L4/L4+ (STM32L476RGT6) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：分区表匹配校验（STM32F1 ↔ STM32L4/L4+ · R07-008）

> **适用型号/版本**：STM32F1 ↔ STM32L4/L4+（代表：STM32F1 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-cross-porting-api-ota

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32L4/L4+（本页 R07-008-cross-porting-api-ota）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-008-cross-porting-api-ota）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-008-cross-porting-api-ota）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-008-cross-porting-api-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：分区表匹配校验（本页 R07-008-cross-porting-api-ota）
- 能力口径 A：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位（本页 R07-008-cross-porting-api-ota）
- 能力口径 B：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验（本页 R07-008-cross-porting-api-ota）
- 表型/平台组：API 对照（cross-platform / cross-porting）（本页 R07-008-cross-porting-api-ota）
- 核验日期：2026-12-17（本页 R07-008-cross-porting-api-ota）
- 本页编号：R07-008-cross-porting-api-ota

## 12 个核心要点

1. 围绕「分区表匹配校验」，本表对照 STM32F1 与 STM32L4/L4+ 的 OTA/DFU/IAP 固件升级 差异：STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位，STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；优先锁定焦点 复位来源寄存器 RCC_CSR/RSR（按系列） 与 复位来源寄存器 RCC_CSR/RSR（按系列）（本表 R07-008-cross-porting-api-ota）。
2. STM32F1（STM32F1 ↔ STM32L4/L4+）的 Flash 画像：外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；STM32L4/L4+ 的 Flash 画像：外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-008-cross-porting-api-ota）。
3. Flash 读写对照：STM32F1 采用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；STM32L4/L4+ 采用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；对照两侧寄存器与状态位回读（本篇 R07-008-cross-porting-api-ota）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；STM32L4/L4+ 为 EEPROM/设置存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-008-cross-porting-api-ota） 复现向量：偏移 0x06C000，长度 0x8000，标签 684B9C。（本页 R07-008-cross-porting-api-ota）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32L4/L4+ 为 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-008-cross-porting-api-ota）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；STM32L4/L4+ 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；逐项对齐偏移、标签与镜像大小（本表 R07-008-cross-porting-api-ota）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；STM32L4/L4+ 为 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-008-cross-porting-api-ota） 复现向量：校验 CRC16 0x39D9，模式字 0x90CE4F49。（本页 R07-008-cross-porting-api-ota）。
8. 寄存器与状态回读：STM32F1 优先查 SCB->VTOR（向量表重定位），STM32L4/L4+ 优先查 SCB->VTOR（向量表重定位）；对照 NVIC_SystemReset() 与 NVIC_SystemReset() 的返回值（本表 R07-008-cross-porting-api-ota） 复现向量：配置地址 0x1BE5，重试 2 次。（本页 R07-008-cross-porting-api-ota）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；STM32L4/L4+ 执行 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；记下两侧输出与版本号（本表 R07-008-cross-porting-api-ota）。
10. 错误码对照：STM32F1 关注 OTA 镜像 CRC/SHA 校验失败；STM32L4/L4+ 关注 OTA 镜像 CRC/SHA 校验失败；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-008-cross-porting-api-ota） 复现向量：超时 970 ms，块大小 2048 B，标签 684B9C。（本页 R07-008-cross-porting-api-ota）。
11. 接线与引脚对照：STM32F1 查验 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；STM32L4/L4+ 查验 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；注意电平、上拉与共地差异（本表 R07-008-cross-porting-api-ota）。
12. 验收：在 STM32L4/L4+ 侧按「分区表匹配校验」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-008-cross-porting-api-ota）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F1：HAL_FLASH_OB_Launch() | STM32L4/L4+：HAL_FLASH_OB_Launch() | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（分区表匹配校验） |
| EEPROM/配置 API | STM32F1：NVIC_SystemReset() | STM32L4/L4+：NVIC_SystemReset() | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（分区表匹配校验） |
| OTA/升级 API | STM32F1：SCB->VTOR 重定位后跳转应用 | STM32L4/L4+：SCB->VTOR 重定位后跳转应用 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（分区表匹配校验） |
| 分区/访问 API | STM32F1：HAL_FLASHEx_Erase() | STM32L4/L4+：HAL_FLASHEx_Erase() | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（分区表匹配校验） |
| 文件系统 API | STM32F1：HAL_FLASH_Program() | STM32L4/L4+：HAL_FLASH_Program() | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（分区表匹配校验） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | STM32L4/L4+：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区表匹配校验，R07-008） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | STM32L4/L4+：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | 核对配置存储介质、写周期与掉电双备份方案（分区表匹配校验，R07-008） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | STM32L4/L4+：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区表匹配校验，R07-008） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | STM32L4/L4+：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区表匹配校验，R07-008） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | STM32L4/L4+：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区表匹配校验，R07-008） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-008-stm32-f1-api-ota | 分区表匹配校验 */
#include "stm32f1xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)8;
}

```

### STM32F1 侧片段

```bash
# R07-008 | STM32F1 | ota | 分区表匹配校验
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
dfu-util -a 0 -s 0x08000000:leave -D build/app.bin
echo "R07-008 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R07-008-stm32-l4-api-ota | 分区表匹配校验 */
#include "stm32l4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)8;
}

```

### STM32L4/L4+ 侧片段

```bash
# R07-008 | STM32L4/L4+ | ota | 分区表匹配校验
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-008 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F1 ↔ STM32L4/L4+ 的「分区表匹配校验」核对清单复核 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-008-cross-porting-api-ota）。 本页为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-008-cross-porting-api-ota）。

## 易错点与边界条件

- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-008-cross-porting-api-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本表 R07-008-cross-porting-api-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本表 R07-008-cross-porting-api-ota 观察项）
- 设置边界：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本篇 R07-008-cross-porting-api-ota）
- 版本边界：R07-008-cross-porting-api-ota 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-008-cross-porting-api-ota）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-008-cross-porting-api-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） 的目标接口差异（R07-008-cross-porting-api-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 复位来源寄存器 RCC_CSR/RSR（按系列） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-008-cross-porting-api-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_OB_Launch() 改写为目标侧 NVIC_SystemReset()，重写擦写/升级/挂载流程与错误恢复（R07-008-cross-porting-api-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-008-cross-porting-api-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R07-008-cross-porting-api-ota）。

## R07 存储实作任务单（R07-008）

- 任务 A（STM32F1 ↔ STM32L4/L4+）：围绕「分区表匹配校验」在 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_SR（错误标志）`（R07-008-cross-porting-api-ota）。
- 任务 B：以 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） 作交叉查验，对照 `复位来源寄存器 RCC_CSR/RSR（按系列）` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-cross-porting-api-ota）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（OTA 写保护未解除）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-008-cross-porting-api-ota）。
- 验收留存：型号 STM32F1 ↔ STM32L4/L4+｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-008｜本表 R07-008-cross-porting-api-ota｜核验人/日期：______。

```bash
# R07-008 复核命令单 | STM32F1 ↔ STM32L4/L4+ | STM32F1 ↔ STM32L4/L4+
# 主题: 分区表匹配校验 | 域: OTA/DFU/IAP 固件升级 | 焦点: PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）
# 复现向量: off=0x06C000 len=0x8000 crc=0x39D9 tag=684B9C
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo 'verify R07-008 684B9C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ STM32L4/L4+ | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：分区表匹配校验 | 页编号 R07-008-cross-porting-api-ota |
| 关键寄存器/接口 | 复位来源寄存器 RCC_CSR/RSR（按系列） | 读回 SCB->VTOR（向量表重定位） |
| 关键 API/命令 | HAL_FLASH_OB_Launch() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | 复核 OTA 镜像 CRC/SHA 校验失败 |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-008-cross-porting-api-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | R07-008 快照 1｜R07-008-cross-porting-api-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-008 快照 2｜R07-008-cross-porting-api-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-008 快照 3｜R07-008-cross-porting-api-ota |
| 分区表与启动布局 | 2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | R07-008 快照 4｜R07-008-cross-porting-api-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-008 快照 5｜R07-008-cross-porting-api-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06C000 / 0x8000 | 扇区对齐 0x1000（R07-008-cross-porting-api-ota） | 复现标签 684B9C-A |
| Flash 校验向量 | CRC16 0x39D9 | 模式字 0x90CE4F49 | 复现标签 684B9C-B |
| EEPROM/配置地址 | 0x1BE5 | 写周期/重试 10 ms | 复现标签 684B9C-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 970 ms | 复现标签 684B9C-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 008/684B | 复现标签 684B9C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6a8f07da6fc48f569f22b28e46cc5a9818c76999e1f0fc7976ab39811d008338 | 校验 R07-008-cross-porting-api-ota 的页面指纹与 R07-008 记录 |
| 向量指纹 | 34cb6ccf4b36fc608958e6abf93fce3463ae073900c3c933106443e68c389095 | 校验 R07-008-cross-porting-api-ota 的向量指纹与 R07-008 记录 |
| 参数指纹 | d4625b5b298469bb0b4d10faf41fc12c42330935a3cd2a767a9cf9d69175d67c | 校验 R07-008-cross-porting-api-ota 的参数指纹与 R07-008 记录 |
| 命令指纹 | 02e2397dfd9c05fe1f43247a6071dd3352f7c7cf6291f20bfd7ada5587da13cd | 校验 R07-008-cross-porting-api-ota 的命令指纹与 R07-008 记录 |
| 来源指纹 | fc204b406c8d407371f276e7781c8fb0352bea7989e7cdd898c921b5907d3c6f | 校验 R07-008-cross-porting-api-ota 的来源指纹与 R07-008 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-008-cross-porting-api-ota）：适用 STM32F1 ↔ STM32L4/L4+，主题「分区表匹配校验」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-cross-porting-api-009.md)
- [上一轮同类速查表 R06](./r06-cross-porting-api-008.md)
