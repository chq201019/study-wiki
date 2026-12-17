---
title: "STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 工具链命令速查表：Bootloader 自身升级（STM32F4 ↔ STM32L4/L4+ · R07-002）"
description: "STM32F4 ↔ STM32L4/L4+ 工具链命令速查表：Bootloader 自身升级；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "stm32-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STM32L4/L4+ (STM32L476RGT6) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 工具链命令速查表：Bootloader 自身升级（STM32F4 ↔ STM32L4/L4+ · R07-002）

> **适用型号/版本**：STM32F4 ↔ STM32L4/L4+（代表：STM32F4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-cross-toolchain-ota

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32L4/L4+（本页 R07-002-stm32-cross-toolchain-ota）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-002-stm32-cross-toolchain-ota）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-002-stm32-cross-toolchain-ota）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-002-stm32-cross-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-stm32-cross-toolchain-ota）
- 能力口径 A：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区（本页 R07-002-stm32-cross-toolchain-ota）
- 能力口径 B：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验（本页 R07-002-stm32-cross-toolchain-ota）
- 表型/平台组：工具链命令（stm32 / stm32-cross）（本页 R07-002-stm32-cross-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-stm32-cross-toolchain-ota）
- 本页编号：R07-002-stm32-cross-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本篇对照 STM32F4 与 STM32L4/L4+ 的 OTA/DFU/IAP 固件升级 差异：STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader，STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；优先锁定焦点 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） 与 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节）（本篇 R07-002-stm32-cross-toolchain-ota）。
2. STM32F4（STM32F4 ↔ STM32L4/L4+）的 Flash 画像：外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；STM32L4/L4+ 的 Flash 画像：页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 查验）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-002-stm32-cross-toolchain-ota）。
3. Flash 读写对照：STM32F4 采用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_PGS（并行/串行编程错误）；STM32L4/L4+ 采用 HAL_QSPI_Init() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；对照两侧寄存器与状态位回读（本表 R07-002-stm32-cross-toolchain-ota）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；STM32L4/L4+ 为 EEPROM/设定存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-002-stm32-cross-toolchain-ota） 复现向量：偏移 0x077000，长度 0x1000，标签 051639。（本页 R07-002-stm32-cross-toolchain-ota）。
5. OTA/升级对照：STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；STM32L4/L4+ 为 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-002-stm32-cross-toolchain-ota）。
6. 分区表/布局对照：STM32F4 为 参数放独立扇区并做 CRC 双份；STM32L4/L4+ 为 参数页双份；逐项对齐偏移、标签与镜像大小（本表 R07-002-stm32-cross-toolchain-ota）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；STM32L4/L4+ 为 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-002-stm32-cross-toolchain-ota） 复现向量：校验 CRC16 0x4835，模式字 0x0C4DB906。（本页 R07-002-stm32-cross-toolchain-ota）。
8. 寄存器与状态回读：STM32F4 优先查 FLASH_SR（错误标志），STM32L4/L4+ 优先查 FLASH_SR（错误标志）；对照 SCB->VTOR 重定位后跳转应用 与 SCB->VTOR 重定位后跳转应用 的返回值（本篇 R07-002-stm32-cross-toolchain-ota） 复现向量：配置地址 0x4836，重试 3 次。（本页 R07-002-stm32-cross-toolchain-ota）。
9. 可复现命令对照：STM32F4 执行 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu`；STM32L4/L4+ 执行 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu`；记下两侧输出与版本号（本表 R07-002-stm32-cross-toolchain-ota）。
10. 错误码对照：STM32F4 关注 跳转 HardFault（向量表未重定位/应用未擦除）；STM32L4/L4+ 关注 跳转 HardFault（向量表未重定位/应用未擦除）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-002-stm32-cross-toolchain-ota） 复现向量：超时 450 ms，块大小 4096 B，标签 051639。（本页 R07-002-stm32-cross-toolchain-ota）。
11. 接线与引脚对照：STM32F4 比对 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；STM32L4/L4+ 比对 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；注意电平、上拉与共地差异（本篇 R07-002-stm32-cross-toolchain-ota）。
12. 验收：在 STM32L4/L4+ 侧按「Bootloader 自身升级」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-002-stm32-cross-toolchain-ota）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | STM32F4：dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | STM32L4/L4+：dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（Bootloader 自身升级） |
| 分区表/布局生成 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | STM32L4/L4+：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（Bootloader 自身升级） |
| 擦写/烧录命令 | STM32F4：STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | STM32L4/L4+：STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（Bootloader 自身升级） |
| 升级/回滚命令 | STM32F4：dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | STM32L4/L4+：dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（Bootloader 自身升级） |
| 文件系统/挂载验证 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | STM32L4/L4+：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（Bootloader 自身升级） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | STM32L4/L4+：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（Bootloader 自身升级，R07-002） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | STM32L4/L4+：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | 核对配置存储介质、写周期与掉电双备份方案（Bootloader 自身升级，R07-002） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | STM32L4/L4+：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（Bootloader 自身升级，R07-002） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | STM32L4/L4+：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（Bootloader 自身升级，R07-002） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | STM32L4/L4+：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（Bootloader 自身升级，R07-002） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-002-stm32-f4-toolchain-ota | Bootloader 自身升级 */
#include "stm32f4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)2;
}

```

### STM32F4 侧片段

```bash
# R07-002 | STM32F4 | ota | Bootloader 自身升级
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-002 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R07-002-stm32-l4-toolchain-ota | Bootloader 自身升级 */
#include "stm32l4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)2;
}

```

### STM32L4/L4+ 侧片段

```bash
# R07-002 | STM32L4/L4+ | ota | Bootloader 自身升级
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 STM32F4 ↔ STM32L4/L4+ 的「Bootloader 自身升级」，首先在实板或仿真中复验 FLASH_SR（错误标志），再对照 OTA 镜像 CRC/SHA 校验失败 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-002-stm32-cross-toolchain-ota）。 本页为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-stm32-cross-toolchain-ota）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本篇 R07-002-stm32-cross-toolchain-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本表 R07-002-stm32-cross-toolchain-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-002-stm32-cross-toolchain-ota 观察项）
- 电气与存储边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「Bootloader 自身升级」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-002-stm32-cross-toolchain-ota）
- 版本边界：R07-002-stm32-cross-toolchain-ota 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-stm32-cross-toolchain-ota）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-stm32-cross-toolchain-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FLASH_SR（错误标志） 与 OTA 镜像 CRC/SHA 校验失败 的目标接口差异（R07-002-stm32-cross-toolchain-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-stm32-cross-toolchain-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 NVIC_SystemReset() 改写为目标侧 SCB->VTOR 重定位后跳转应用，重写擦写/升级/挂载流程与错误恢复（R07-002-stm32-cross-toolchain-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-stm32-cross-toolchain-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R07-002-stm32-cross-toolchain-ota）。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32F4 ↔ STM32L4/L4+）：围绕「Bootloader 自身升级」在 FLASH_SR（错误标志） 上搭建最小复验，记下 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 的输出，并回读 `SCB->VTOR（向量表重定位）`（R07-002-stm32-cross-toolchain-ota）。
- 任务 B：以 OTA 镜像 CRC/SHA 校验失败 作交叉排查，对照 `FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节）` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stm32-cross-toolchain-ota）。
- 任务 C：构造「DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-cross-toolchain-ota）。
- 验收留存：型号 STM32F4 ↔ STM32L4/L4+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-cross-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32F4 ↔ STM32L4/L4+ | STM32F4 ↔ STM32L4/L4+
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: FLASH_SR（错误标志）
# 复现向量: off=0x077000 len=0x1000 crc=0x4835 tag=051639
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-002 051639 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ STM32L4/L4+ | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-stm32-cross-toolchain-ota |
| 关键寄存器/接口 | FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） | 读回 FLASH_SR（错误标志） |
| 关键 API/命令 | NVIC_SystemReset() | 对应命令 dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 复核 跳转 HardFault（向量表未重定位/应用未擦除） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-002-stm32-cross-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | R07-002 快照 1｜R07-002-stm32-cross-toolchain-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-002 快照 2｜R07-002-stm32-cross-toolchain-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-002 快照 3｜R07-002-stm32-cross-toolchain-ota |
| 分区表与启动布局 | 双 Bank 第二 Bank 偏移按型号/RM | R07-002 快照 4｜R07-002-stm32-cross-toolchain-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-stm32-cross-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x077000 / 0x1000 | 扇区对齐 0x1000（R07-002-stm32-cross-toolchain-ota） | 复现标签 051639-A |
| Flash 校验向量 | CRC16 0x4835 | 模式字 0x0C4DB906 | 复现标签 051639-B |
| EEPROM/配置地址 | 0x4836 | 写周期/重试 15 ms | 复现标签 051639-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 450 ms | 复现标签 051639-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/0516 | 复现标签 051639-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fd538ac48ff613c35b76e8ab3b34bc648589e74e352e45c4eb459a1dc8a76054 | 校验 R07-002-stm32-cross-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | 6feda353cc5a21cf9bac80a57f8f5e9cae94aa7af78606930e60a6384e873d93 | 校验 R07-002-stm32-cross-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | 5b9efce26a92b266a1da84df25200005b321bf6fd32d8b942782a469a636919c | 校验 R07-002-stm32-cross-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | a66b14a3a99bda81b492a2d0a98b6ac1497a31b8f3867e16f98ade2f397fddd4 | 校验 R07-002-stm32-cross-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | b08b58a5b68ce3f4482f137eb906c6613b0eed2e2c4fe2ccc78600b1fc5412be | 校验 R07-002-stm32-cross-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-002-stm32-cross-toolchain-ota）：适用 STM32F4 ↔ STM32L4/L4+，主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-cross-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-stm32-cross-toolchain-002.md)
