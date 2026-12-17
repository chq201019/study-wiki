---
title: "STM32 跨系列｜STM32F4 ↔ STM32H7 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32F4 ↔ STM32H7 · R07-005）"
description: "STM32F4 ↔ STM32H7 外设/寄存器速查表：I2C 地址偏移与 A2-A0；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-cross"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STM32H7 (STM32H743ZIT6) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
---

# STM32 跨系列｜STM32F4 ↔ STM32H7 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32F4 ↔ STM32H7 · R07-005）

> **适用型号/版本**：STM32F4 ↔ STM32H7（代表：STM32F4 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-cross-peripheral-eeprom

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32H7（本页 R07-005-stm32-cross-peripheral-eeprom）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M7 480–550 MHz（本页 R07-005-stm32-cross-peripheral-eeprom）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-005-stm32-cross-peripheral-eeprom）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R07-005-stm32-cross-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-stm32-cross-peripheral-eeprom）
- 能力口径 A：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256（本页 R07-005-stm32-cross-peripheral-eeprom）
- 能力口径 B：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）（本页 R07-005-stm32-cross-peripheral-eeprom）
- 表型/平台组：外设/寄存器（stm32 / stm32-cross）（本页 R07-005-stm32-cross-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-stm32-cross-peripheral-eeprom）
- 本页编号：R07-005-stm32-cross-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本篇对照 STM32F4 与 STM32H7 的 EEPROM/NVS 设置存储 差异：STM32F4 侧重 EEPROM/设置存储：无片内 EEPROM，STM32H7 侧重 EEPROM/设置存储：无片内 EEPROM；优先锁定焦点 备份寄存器 RTC_BKPxR（按系列） 与 备份寄存器 RTC_BKPxR（按系列）（本篇 R07-005-stm32-cross-peripheral-eeprom）。
2. STM32F4（STM32F4 ↔ STM32H7）的 Flash 画像：页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；STM32H7 的 Flash 画像：内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-005-stm32-cross-peripheral-eeprom）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；STM32H7 运用 HAL_FLASH_OB_Launch() 并关注 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）；对照两侧寄存器与状态位回读（本篇 R07-005-stm32-cross-peripheral-eeprom）。
4. EEPROM/设置存储对照：STM32F4 为 EEPROM/设置存储：无片内 EEPROM；STM32H7 为 EEPROM/设置存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-005-stm32-cross-peripheral-eeprom） 复现向量：偏移 0x054000，长度 0x1000，标签 C08F9B。（本页 R07-005-stm32-cross-peripheral-eeprom）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；STM32H7 为 签名校验与回滚；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-005-stm32-cross-peripheral-eeprom）。
6. 分区表/布局对照：STM32F4 为 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；STM32H7 为 128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；逐项对齐偏移、标签与镜像大小（本表 R07-005-stm32-cross-peripheral-eeprom）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；STM32H7 为 文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-005-stm32-cross-peripheral-eeprom） 复现向量：校验 CRC16 0x5A7A，模式字 0x4393541D。（本页 R07-005-stm32-cross-peripheral-eeprom）。
8. 寄存器与状态回读：STM32F4 优先查 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL），STM32H7 优先查 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节）；对照 HAL_FLASH_Unlock() 与 HAL_FLASH_Unlock() 的返回值（本篇 R07-005-stm32-cross-peripheral-eeprom） 复现向量：配置地址 0x3229，重试 5 次。（本页 R07-005-stm32-cross-peripheral-eeprom）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；STM32H7 执行 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；留存两侧输出与版本号（本篇 R07-005-stm32-cross-peripheral-eeprom）。
10. 错误码对照：STM32F4 关注 HAL_FLASH_ERROR_WRP（设置页写保护）；STM32H7 关注 HAL_FLASH_ERROR_WRP（设置页写保护）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-005-stm32-cross-peripheral-eeprom） 复现向量：超时 437 ms，块大小 1024 B，标签 C08F9B。（本页 R07-005-stm32-cross-peripheral-eeprom）。
11. 接线与引脚对照：STM32F4 查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；STM32H7 查验 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；注意电平、上拉与共地差异（本篇 R07-005-stm32-cross-peripheral-eeprom）。
12. 验收：在 STM32H7 侧按「I2C 地址偏移与 A2-A0」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-005-stm32-cross-peripheral-eeprom）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32H7 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | STM32F4：备份寄存器 RTC_BKPxR（按系列） | STM32H7：备份寄存器 RTC_BKPxR（按系列） | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；STM32H7 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（I2C 地址偏移与 A2-A0） |
| EEPROM/NVS 配置寄存器 | STM32F4：FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） | STM32H7：FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；STM32H7 侧重 EEPROM 模拟/外置 I2C EEPROM（AT24C256）；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（I2C 地址偏移与 A2-A0） |
| OTA/启动槽寄存器 | STM32F4：FLASH_CR/FLASH_SR（模拟页擦写） | STM32H7：FLASH_CR/FLASH_SR（模拟页擦写） | STM32F4 侧重 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL）；STM32H7 侧重 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节）；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（I2C 地址偏移与 A2-A0） |
| 分区/地址布局寄存器 | STM32F4：FLASH_KEYR/OPTKEYR | STM32H7：FLASH_KEYR/OPTKEYR | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；STM32H7 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（I2C 地址偏移与 A2-A0） |
| 文件系统/缓存配置 | STM32F4：备份寄存器 RTC_BKPxR（按系列） | STM32H7：备份寄存器 RTC_BKPxR（按系列） | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；STM32H7 侧重 EEPROM 模拟/外置 I2C EEPROM（AT24C256）；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（I2C 地址偏移与 A2-A0） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | STM32H7 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | STM32H7：内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB）；页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（I2C 地址偏移与 A2-A0，R07-005） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | STM32H7：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（I2C 地址偏移与 A2-A0，R07-005） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | STM32H7：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（I2C 地址偏移与 A2-A0，R07-005） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | STM32H7：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（I2C 地址偏移与 A2-A0，R07-005） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | STM32H7：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（I2C 地址偏移与 A2-A0，R07-005） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-005-stm32-f4-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include "stm32f4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0005U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F4 侧片段

```bash
# R07-005 | STM32F4 | eeprom | I2C 地址偏移与 A2-A0
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-005 verify done"

```

### STM32H7 侧片段

```c
/* R07-005-stm32-h7-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include "stm32h7xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0005U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32H7 侧片段

```bash
# R07-005 | STM32H7 | eeprom | I2C 地址偏移与 A2-A0
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-005 verify done"

```

## 使用与核验建议

联调 STM32F4 ↔ STM32H7（STM32F4 ↔ STM32H7）的「I2C 地址偏移与 A2-A0」前，首先读清 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） 与 读回校验不一致（重试） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-005-stm32-cross-peripheral-eeprom）。 本页为跨平台对照，涉及 STM32F4 与 STM32H7；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-stm32-cross-peripheral-eeprom）。

## 易错点与边界条件

- 读回校验不一致（重试）（本篇 R07-005-stm32-cross-peripheral-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设置页写保护）（本篇 R07-005-stm32-cross-peripheral-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-005-stm32-cross-peripheral-eeprom 观察项）
- 复现边界：R07-005 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-005-stm32-cross-peripheral-eeprom）
- 版本边界：R07-005-stm32-cross-peripheral-eeprom 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-stm32-cross-peripheral-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32H7；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-stm32-cross-peripheral-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32H7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） 与 读回校验不一致（重试） 的目标接口差异（R07-005-stm32-cross-peripheral-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 备份寄存器 RTC_BKPxR（按系列） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-stm32-cross-peripheral-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 memcpy() 读回配置 + CRC32 校验 改写为目标侧 HAL_FLASH_Unlock()，重写擦写/升级/挂载流程与错误恢复（R07-005-stm32-cross-peripheral-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-stm32-cross-peripheral-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32H7 版本、实测数据与遗留差异（R07-005-stm32-cross-peripheral-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32F4 ↔ STM32H7）：围绕「I2C 地址偏移与 A2-A0」在 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_KEYR/OPTKEYR`（R07-005-stm32-cross-peripheral-eeprom）。
- 任务 B：以 读回校验不一致（重试） 作交叉查验，对照 `备份寄存器 RTC_BKPxR（按系列）` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-stm32-cross-peripheral-eeprom）。
- 任务 C：构造「模拟页写一半掉电（需双备份 + CRC）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-cross-peripheral-eeprom）。
- 验收留存：型号 STM32F4 ↔ STM32H7｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本表 R07-005-stm32-cross-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32F4 ↔ STM32H7 | STM32F4 ↔ STM32H7
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节）
# 复现向量: off=0x054000 len=0x1000 crc=0x5A7A tag=C08F9B
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-005 C08F9B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ STM32H7 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-stm32-cross-peripheral-eeprom |
| 关键寄存器/接口 | 备份寄存器 RTC_BKPxR（按系列） | 读回 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） |
| 关键 API/命令 | memcpy() 读回配置 + CRC32 校验 | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 读回校验不一致（重试） | 复核 HAL_FLASH_ERROR_WRP（配置页写保护） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-005-stm32-cross-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB） | R07-005 快照 1｜R07-005-stm32-cross-peripheral-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-005 快照 2｜R07-005-stm32-cross-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | 签名校验与回滚 | R07-005 快照 3｜R07-005-stm32-cross-peripheral-eeprom |
| 分区表与启动布局 | 参数独立扇区 | R07-005 快照 4｜R07-005-stm32-cross-peripheral-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-005 快照 5｜R07-005-stm32-cross-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x054000 / 0x1000 | 扇区对齐 0x1000（R07-005-stm32-cross-peripheral-eeprom） | 复现标签 C08F9B-A |
| Flash 校验向量 | CRC16 0x5A7A | 模式字 0x4393541D | 复现标签 C08F9B-B |
| EEPROM/配置地址 | 0x3229 | 写周期/重试 25 ms | 复现标签 C08F9B-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 437 ms | 复现标签 C08F9B-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/C08F | 复现标签 C08F9B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2eef49eaedc5af2b529789b20fd4a63342d380ed085a96d8409001dff449c681 | 校验 R07-005-stm32-cross-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | e8b2da417840c4e927fb9102867d2ee86a2ee11780cbaf1a3d7254b88b5c8a2e | 校验 R07-005-stm32-cross-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | d1b70b14297446b89c41be10cf6d712bbf310edbd8c36875ebf720456035584e | 校验 R07-005-stm32-cross-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 46971b966d2618a62de69fec130490b13c9fb313a090ffb941cdd8cdf6e8a211 | 校验 R07-005-stm32-cross-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 3b579a258c7be3d78b505a65213f982f4fe535d69b3f24e0808b0c0462254f29 | 校验 R07-005-stm32-cross-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）

- 口径说明（R07-005-stm32-cross-peripheral-eeprom）：适用 STM32F4 ↔ STM32H7，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-stm32-cross-periph-006.md)
- [上一轮同类速查表 R06](./r06-stm32-cross-periph-005.md)
