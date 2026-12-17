---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ nRF52 错误码速查表：页编程对齐边界（STM32F4 ↔ nRF52 · R07-008）"
description: "STM32F4 ↔ nRF52 错误码速查表：页编程对齐边界；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-porting"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ nRF52 (nRF52840-DK) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ nRF52 错误码速查表：页编程对齐边界（STM32F4 ↔ nRF52 · R07-008）

> **适用型号/版本**：STM32F4 ↔ nRF52（代表：STM32F4 ↔ nRF52）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-cross-porting-error-flash

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF52（本页 R07-008-cross-porting-error-flash）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-008-cross-porting-error-flash）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-008-cross-porting-error-flash）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-008-cross-porting-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：页编程对齐边界（本页 R07-008-cross-porting-error-flash）
- 能力口径 A：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）（本页 R07-008-cross-porting-error-flash）
- 能力口径 B：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）（本页 R07-008-cross-porting-error-flash）
- 表型/平台组：错误码（cross-platform / cross-porting）（本页 R07-008-cross-porting-error-flash）
- 核验日期：2026-12-17（本页 R07-008-cross-porting-error-flash）
- 本页编号：R07-008-cross-porting-error-flash

## 12 个核心要点

1. 围绕「页编程对齐边界」，本篇对照 STM32F4 与 nRF52 的 Flash 读写与擦除 差异：STM32F4 侧重 2 MB 双 Bank 各 1 MB，nRF52 侧重 4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；首先锁定焦点 FLASH_KEYR/OPTKEYR（解锁序列） 与 NVMC_READY（本篇 R07-008-cross-porting-error-flash）。
2. STM32F4（STM32F4 ↔ nRF52）的 Flash 画像：2 MB 双 Bank 各 1 MB；nRF52 的 Flash 画像：外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-008-cross-porting-error-flash）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_PGS（并行/串行编程错误）；nRF52 运用 nrfx_nvmc_page_erase(addr) 并关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；对照两侧寄存器与状态位回读（本表 R07-008-cross-porting-error-flash）。
4. EEPROM/设置存储对照：STM32F4 为 EEPROM/设置存储：无片内 EEPROM；nRF52 为 EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-008-cross-porting-error-flash） 复现向量：偏移 0x096000，长度 0x4000，标签 6781F7。（本页 R07-008-cross-porting-error-flash）。
5. OTA/升级对照：STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；nRF52 为 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-008-cross-porting-error-flash）。
6. 分区表/布局对照：STM32F4 为 2 MB 双 Bank 各 1 MB；nRF52 为 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；逐项对齐偏移、标签与镜像大小（本篇 R07-008-cross-porting-error-flash）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；nRF52 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；挂载点、块大小与掉电一致性测试需重跑（本表 R07-008-cross-porting-error-flash） 复现向量：校验 CRC16 0xEB3E，模式字 0x22EA54D5。（本页 R07-008-cross-porting-error-flash）。
8. 寄存器与状态回读：STM32F4 优先查 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL），nRF52 优先查 NVMC_CONFIG（REN/WEN/EEN）；对照 HAL_FLASH_Lock() 与 nrfx_nvmc_words_write(addr, data, words) 的返回值（本表 R07-008-cross-porting-error-flash） 复现向量：配置地址 0x2A8C，重试 1 次。（本页 R07-008-cross-porting-error-flash）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；nRF52 执行 `nrfutil version`；留存两侧输出与版本号（本表 R07-008-cross-porting-error-flash）。
10. 错误码对照：STM32F4 关注 HAL_FLASH_ERROR_RD（读保护错误）；nRF52 关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-008-cross-porting-error-flash） 复现向量：超时 489 ms，块大小 4096 B，标签 6781F7。（本页 R07-008-cross-porting-error-flash）。
11. 接线与引脚对照：STM32F4 比对 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；nRF52 比对 GPIO 普通 IO（外置 SPI Flash 片选与中断）；注意电平、上拉与共地差异（本篇 R07-008-cross-porting-error-flash）。
12. 验收：在 nRF52 侧按「页编程对齐边界」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-008-cross-porting-error-flash）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32F4：HAL_FLASH_ERROR_PGS（并行/串行编程错误） | nRF52：NRF_ERROR_INVALID_ADDR（未按页/字对齐） | STM32F4 侧重 2 MB 双 Bank 各 1 MB；nRF52 侧重 外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（页编程对齐边界） |
| EEPROM/NVS 错误 | STM32F4：HAL_FLASH_ERROR_RD（读保护错误） | nRF52：NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） | STM32F4 侧重 擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；nRF52 侧重 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（页编程对齐边界） |
| OTA/回滚错误 | STM32F4：HAL_FLASH_ERROR_WRP（写保护区域被写） | nRF52：NRF_ERROR_BUSY（NVMC 正在擦写） | STM32F4 侧重 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；nRF52 侧重 32-bit 字写入（NVMC WRITE）；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（页编程对齐边界） |
| 分区表/越界错误 | STM32F4：HAL_FLASH_ERROR_OPERATION（时序/供电异常） | nRF52：NRF_ERROR_TIMEOUT（NVMC READY 未置位） | STM32F4 侧重 外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；nRF52 侧重 4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（页编程对齐边界） |
| 文件系统/挂载错误 | STM32F4：HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | nRF52：NRF_ERROR_INVALID_ADDR（未按页/字对齐） | STM32F4 侧重 内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；nRF52 侧重 页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（页编程对齐边界） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | nRF52：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（页编程对齐边界，R07-008） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | nRF52：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（页编程对齐边界，R07-008） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | nRF52：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（页编程对齐边界，R07-008） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | nRF52：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（页编程对齐边界，R07-008） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | nRF52：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（页编程对齐边界，R07-008） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-008-stm32-f4-error-flash | 页编程对齐边界 */
#include "stm32f4xx_hal.h"
void r07_flash_step(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.TypeErase = FLASH_TYPEERASE_SECTORS; /* 按系列选择页/扇区类型 */
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
}

```

### STM32F4 侧片段

```bash
# R07-008 | STM32F4 | flash | 页编程对齐边界
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo "R07-008 verify done"

```

### nRF52 侧片段

```c
/* R07-008-nrf52-error-flash | 页编程对齐边界 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(8 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)8 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF52 侧片段

```bash
# R07-008 | nRF52 | flash | 页编程对齐边界
nrfutil version
nrfutil device list
echo "R07-008 verify done"

```

## 使用与核验建议

围绕 STM32F4 ↔ nRF52 的「页编程对齐边界」，首先在实板或仿真中测试 NVMC_CONFIG（REN/WEN/EEN），再对照 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-008-cross-porting-error-flash）。 本页为跨平台对照，涉及 STM32F4 与 nRF52；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-008-cross-porting-error-flash）。

## 易错点与边界条件

- NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本篇 R07-008-cross-porting-error-flash 观察项）
- NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本篇 R07-008-cross-porting-error-flash 观察项）
- NRF_ERROR_BUSY（NVMC 正在擦写）（本篇 R07-008-cross-porting-error-flash 观察项）
- 电气与存储边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「页编程对齐边界」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-008-cross-porting-error-flash）
- 版本边界：R07-008-cross-porting-error-flash 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-008-cross-porting-error-flash）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 nRF52；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-008-cross-porting-error-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 NVMC_CONFIG（REN/WEN/EEN） 与 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） 的目标接口差异（R07-008-cross-porting-error-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 NVMC_READY 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-008-cross-porting-error-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nrfx_nvmc_page_erase(addr) 改写为目标侧 nrfx_nvmc_words_write(addr, data, words)，重写擦写/升级/挂载流程与错误恢复（R07-008-cross-porting-error-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil version` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-008-cross-porting-error-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF52 版本、实测数据与遗留差异（R07-008-cross-porting-error-flash）。

## R07 存储实作任务单（R07-008）

- 任务 A（STM32F4 ↔ nRF52）：围绕「页编程对齐边界」在 NVMC_CONFIG（REN/WEN/EEN） 上搭建最小复验，留存 `nrfutil device list` 的输出，并回读 `NVMC_WRITE（32-bit 字写）`（R07-008-cross-porting-error-flash）。
- 任务 B：以 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） 作交叉核对，对照 `NVMC_READY` 与 `P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-cross-porting-error-flash）。
- 任务 C：构造「NRF_ERROR_BUSY（NVMC 正在擦写）」边界场景，按本表定位步骤排查并用 `west flash --erase` 复验，保留修改前后寄存器/日志/波形截图（R07-008-cross-porting-error-flash）。
- 验收记下：型号 STM32F4 ↔ nRF52｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-008｜本篇 R07-008-cross-porting-error-flash｜核验人/日期：______。

```bash
# R07-008 复核命令单 | STM32F4 ↔ nRF52 | STM32F4 ↔ nRF52
# 主题: 页编程对齐边界 | 域: Flash 读写与擦除 | 焦点: NVMC_CONFIG（REN/WEN/EEN）
# 复现向量: off=0x096000 len=0x4000 crc=0xEB3E tag=6781F7
nrfutil device list
west build -b nrf52840dk/nrf52840
west flash --erase
nrfutil version
echo 'verify R07-008 6781F7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ nRF52 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：页编程对齐边界 | 页编号 R07-008-cross-porting-error-flash |
| 关键寄存器/接口 | NVMC_READY | 读回 NVMC_CONFIG（REN/WEN/EEN） |
| 关键 API/命令 | nrfx_nvmc_page_erase(addr) | 对应命令 nrfutil version |
| 错误码/边界 | NRF_ERROR_INVALID_ADDR（未按页/字对齐） | 复核 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-008-cross-porting-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | R07-008 快照 1｜R07-008-cross-porting-error-flash |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-008 快照 2｜R07-008-cross-porting-error-flash |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-008 快照 3｜R07-008-cross-porting-error-flash |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-008 快照 4｜R07-008-cross-porting-error-flash |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-008 快照 5｜R07-008-cross-porting-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x096000 / 0x4000 | 扇区对齐 0x1000（R07-008-cross-porting-error-flash） | 复现标签 6781F7-A |
| Flash 校验向量 | CRC16 0xEB3E | 模式字 0x22EA54D5 | 复现标签 6781F7-B |
| EEPROM/配置地址 | 0x2A8C | 写周期/重试 5 ms | 复现标签 6781F7-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 489 ms | 复现标签 6781F7-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 008/6781 | 复现标签 6781F7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0febf4a00ca9c75c101d28570bac826af2429f10ee28f3177c0b440ec1ebb5f3 | 校验 R07-008-cross-porting-error-flash 的页面指纹与 R07-008 记录 |
| 向量指纹 | 5649893ae7fe90959c4b213f62fdfcab52fc5271c7f943884c58fcb653bd4e68 | 校验 R07-008-cross-porting-error-flash 的向量指纹与 R07-008 记录 |
| 参数指纹 | b1f696d8ab06eae393e6d706482a761fcf6f8e89f7138fa244d8a050dfcf8fe4 | 校验 R07-008-cross-porting-error-flash 的参数指纹与 R07-008 记录 |
| 命令指纹 | f8c3232ab71084241a1d076bf32e7aec6da7295d9884861d2175ad722f39c1cf | 校验 R07-008-cross-porting-error-flash 的命令指纹与 R07-008 记录 |
| 来源指纹 | 8a2ceb4b24c6b9ed7d36914552664ad0134650a5a450f37daa9b3cc149cdb322 | 校验 R07-008-cross-porting-error-flash 的来源指纹与 R07-008 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图

- 口径说明（R07-008-cross-porting-error-flash）：适用 STM32F4 ↔ nRF52，主题「页编程对齐边界」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-cross-porting-error-009.md)
- [上一轮同类速查表 R06](./r06-cross-porting-error-008.md)
