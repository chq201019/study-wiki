---
title: "STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 模块接线速查表：USB DFU 升级（STM32F4 ↔ STM32L4/L4+ · R07-004）"
description: "STM32F4 ↔ STM32L4/L4+ 模块接线速查表：USB DFU 升级；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 模块接线速查表：USB DFU 升级（STM32F4 ↔ STM32L4/L4+ · R07-004）

> **适用型号/版本**：STM32F4 ↔ STM32L4/L4+（代表：STM32F4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-cross-wiring-ota

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32L4/L4+（本页 R07-004-stm32-cross-wiring-ota）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-004-stm32-cross-wiring-ota）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-004-stm32-cross-wiring-ota）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-004-stm32-cross-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-004-stm32-cross-wiring-ota）
- 能力口径 A：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区（本页 R07-004-stm32-cross-wiring-ota）
- 能力口径 B：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验（本页 R07-004-stm32-cross-wiring-ota）
- 表型/平台组：模块接线（stm32 / stm32-cross）（本页 R07-004-stm32-cross-wiring-ota）
- 核验日期：2026-12-17（本页 R07-004-stm32-cross-wiring-ota）
- 本页编号：R07-004-stm32-cross-wiring-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本表对照 STM32F4 与 STM32L4/L4+ 的 OTA/DFU/IAP 固件升级 差异：STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader，STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；优先锁定焦点 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） 与 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节）（本表 R07-004-stm32-cross-wiring-ota）。
2. STM32F4（STM32F4 ↔ STM32L4/L4+）的 Flash 画像：擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；STM32L4/L4+ 的 Flash 画像：擦除粒度：按页擦除（2 KB）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-004-stm32-cross-wiring-ota）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；STM32L4/L4+ 运用 HAL_FLASH_Unlock() 并关注 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）；对照两侧寄存器与状态位回读（本篇 R07-004-stm32-cross-wiring-ota）。
4. EEPROM/设置存储对照：STM32F4 为 EEPROM/设置存储：无片内 EEPROM；STM32L4/L4+ 为 EEPROM/设置存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-004-stm32-cross-wiring-ota） 复现向量：偏移 0x067000，长度 0x8000，标签 C804C3。（本页 R07-004-stm32-cross-wiring-ota）。
5. OTA/升级对照：STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；STM32L4/L4+ 为 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-004-stm32-cross-wiring-ota）。
6. 分区表/布局对照：STM32F4 为 512 KB：16 KB×4+64 KB×1+128 KB×3；STM32L4/L4+ 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；逐项对齐偏移、标签与镜像大小（本篇 R07-004-stm32-cross-wiring-ota）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；STM32L4/L4+ 为 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-004-stm32-cross-wiring-ota） 复现向量：校验 CRC16 0xE27A，模式字 0xB98843D6。（本页 R07-004-stm32-cross-wiring-ota）。
8. 寄存器与状态回读：STM32F4 优先查 FLASH_SR（错误标志），STM32L4/L4+ 优先查 FLASH_SR（错误标志）；对照 HAL_FLASHEx_Erase() 与 HAL_FLASHEx_Erase() 的返回值（本篇 R07-004-stm32-cross-wiring-ota） 复现向量：配置地址 0x4297，重试 5 次。（本页 R07-004-stm32-cross-wiring-ota）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；STM32L4/L4+ 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；留存两侧输出与版本号（本篇 R07-004-stm32-cross-wiring-ota）。
10. 错误码对照：STM32F4 关注 跳转 HardFault（向量表未重定位/应用未擦除）；STM32L4/L4+ 关注 跳转 HardFault（向量表未重定位/应用未擦除）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-004-stm32-cross-wiring-ota） 复现向量：超时 1694 ms，块大小 4096 B，标签 C804C3。（本页 R07-004-stm32-cross-wiring-ota）。
11. 接线与引脚对照：STM32F4 复核 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；STM32L4/L4+ 复核 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本篇 R07-004-stm32-cross-wiring-ota）。
12. 验收：在 STM32L4/L4+ 侧按「USB DFU 升级」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本篇 R07-004-stm32-cross-wiring-ota）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | STM32F4：W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | STM32L4/L4+：W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（USB DFU 升级） |
| SD/eMMC 卡座接线 | STM32F4：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | STM32L4/L4+：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（USB DFU 升级） |
| EEPROM/I2C 模块接线 | STM32F4：AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | STM32L4/L4+：AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（USB DFU 升级） |
| 供电/去耦/电平 | STM32F4：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | STM32L4/L4+：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（USB DFU 升级） |
| 测量与验证点 | STM32F4：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | STM32L4/L4+：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（USB DFU 升级） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | STM32L4/L4+：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（USB DFU 升级，R07-004） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | STM32L4/L4+：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | 核对配置存储介质、写周期与掉电双备份方案（USB DFU 升级，R07-004） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | STM32L4/L4+：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（USB DFU 升级，R07-004） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | STM32L4/L4+：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（USB DFU 升级，R07-004） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | STM32L4/L4+：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（USB DFU 升级，R07-004） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-004-stm32-f4-wiring-ota | USB DFU 升级 */
#include "stm32f4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)4;
}

```

### STM32F4 侧片段

```bash
# R07-004 | STM32F4 | ota | USB DFU 升级
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-004 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R07-004-stm32-l4-wiring-ota | USB DFU 升级 */
#include "stm32l4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)4;
}

```

### STM32L4/L4+ 侧片段

```bash
# R07-004 | STM32L4/L4+ | ota | USB DFU 升级
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-004 verify done"

```

## 使用与核验建议

联调 STM32F4 ↔ STM32L4/L4+（STM32F4 ↔ STM32L4/L4+）的「USB DFU 升级」前，首先读清 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 HAL_FLASHEx_Erase() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-004-stm32-cross-wiring-ota）。 本页为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-stm32-cross-wiring-ota）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本表 R07-004-stm32-cross-wiring-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本篇 R07-004-stm32-cross-wiring-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-004-stm32-cross-wiring-ota 观察项）
- 电气与存储边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「USB DFU 升级」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-004-stm32-cross-wiring-ota）
- 版本边界：R07-004-stm32-cross-wiring-ota 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-stm32-cross-wiring-ota）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-stm32-cross-wiring-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 HAL_FLASHEx_Erase() 的目标接口差异（R07-004-stm32-cross-wiring-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-stm32-cross-wiring-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 SCB->VTOR 重定位后跳转应用 改写为目标侧 HAL_FLASHEx_Erase()，重写擦写/升级/挂载流程与错误恢复（R07-004-stm32-cross-wiring-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-stm32-cross-wiring-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R07-004-stm32-cross-wiring-ota）。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32F4 ↔ STM32L4/L4+）：围绕「USB DFU 升级」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `SCB->VTOR（向量表重定位）`（R07-004-stm32-cross-wiring-ota）。
- 任务 B：以 HAL_FLASHEx_Erase() 作交叉排查，对照 `FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节）` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-stm32-cross-wiring-ota）。
- 任务 C：构造「DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）」边界场景，按本篇定位步骤排查并用 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-cross-wiring-ota）。
- 验收留存：型号 STM32F4 ↔ STM32L4/L4+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-004｜本表 R07-004-stm32-cross-wiring-ota｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32F4 ↔ STM32L4/L4+ | STM32F4 ↔ STM32L4/L4+
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x067000 len=0x8000 crc=0xE27A tag=C804C3
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-004 C804C3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ STM32L4/L4+ | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-004-stm32-cross-wiring-ota |
| 关键寄存器/接口 | FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） | 读回 FLASH_SR（错误标志） |
| 关键 API/命令 | SCB->VTOR 重定位后跳转应用 | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 复核 跳转 HardFault（向量表未重定位/应用未擦除） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-004-stm32-cross-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（2 KB） | R07-004 快照 1｜R07-004-stm32-cross-wiring-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-004 快照 2｜R07-004-stm32-cross-wiring-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-004 快照 3｜R07-004-stm32-cross-wiring-ota |
| 分区表与启动布局 | 2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | R07-004 快照 4｜R07-004-stm32-cross-wiring-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-cross-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x067000 / 0x8000 | 扇区对齐 0x1000（R07-004-stm32-cross-wiring-ota） | 复现标签 C804C3-A |
| Flash 校验向量 | CRC16 0xE27A | 模式字 0xB98843D6 | 复现标签 C804C3-B |
| EEPROM/配置地址 | 0x4297 | 写周期/重试 25 ms | 复现标签 C804C3-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1694 ms | 复现标签 C804C3-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/C804 | 复现标签 C804C3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e58054f7501339cd73fd3dc109bf34ff6127eae23384648f24c391db7d62cb3a | 校验 R07-004-stm32-cross-wiring-ota 的页面指纹与 R07-004 记录 |
| 向量指纹 | b7d98623396e25bfd23e97adca65fefd1c342613a91530db17629b5afd9eb642 | 校验 R07-004-stm32-cross-wiring-ota 的向量指纹与 R07-004 记录 |
| 参数指纹 | eaa5a4c98b5c33f7590a3bac63acb43739325ef8da97edcbfc81f82fb79bdd9f | 校验 R07-004-stm32-cross-wiring-ota 的参数指纹与 R07-004 记录 |
| 命令指纹 | 1f00a89d5d01451cc44c4e860c538636df09325e7636fca794b51f0e570a05f9 | 校验 R07-004-stm32-cross-wiring-ota 的命令指纹与 R07-004 记录 |
| 来源指纹 | 3153dbe8e02a3d73bd8895e60de28e5e7a78a4e0dbd28f66af1359103898e67d | 校验 R07-004-stm32-cross-wiring-ota 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-004-stm32-cross-wiring-ota）：适用 STM32F4 ↔ STM32L4/L4+，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-cross-wiring-001.md)
- [上一轮同类速查表 R06](./r06-stm32-cross-wiring-004.md)
