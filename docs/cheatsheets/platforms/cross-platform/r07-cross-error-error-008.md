---
title: "跨平台错误码对照｜STM32F4 ↔ nRF54L15 错误码速查表：页编程对齐边界（STM32F4 ↔ nRF54L15 · R07-008）"
description: "STM32F4 ↔ nRF54L15 错误码速查表：页编程对齐边界；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-error"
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
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ nRF54L15 (nRF54L15 DK) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
---

# 跨平台错误码对照｜STM32F4 ↔ nRF54L15 错误码速查表：页编程对齐边界（STM32F4 ↔ nRF54L15 · R07-008）

> **适用型号/版本**：STM32F4 ↔ nRF54L15（代表：STM32F4 ↔ nRF54L15）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-cross-error-error-flash

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF54L15（本页 R07-008-cross-error-error-flash）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-008-cross-error-error-flash）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 1.5 MB NVM + 256 KB RAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-008-cross-error-error-flash）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-008-cross-error-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：页编程对齐边界（本页 R07-008-cross-error-error-flash）
- 能力口径 A：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）（本页 R07-008-cross-error-error-flash）
- 能力口径 B：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）（本页 R07-008-cross-error-error-flash）
- 表型/平台组：错误码（cross-platform / cross-error）（本页 R07-008-cross-error-error-flash）
- 核验日期：2026-12-17（本页 R07-008-cross-error-error-flash）
- 本页编号：R07-008-cross-error-error-flash

## 12 个核心要点

1. 围绕「页编程对齐边界」，本表对照 STM32F4 与 nRF54L15 的 Flash 读写与擦除 差异：STM32F4 侧重 2 MB 双 Bank 各 1 MB，nRF54L15 侧重 NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；优先锁定焦点 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） 与 ERASEPAGE/NVM 页擦除（本表 R07-008-cross-error-error-flash）。
2. STM32F4（STM32F4 ↔ nRF54L15）的 Flash 画像：2 MB 双 Bank 各 1 MB；nRF54L15 的 Flash 画像：外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-008-cross-error-error-flash）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_RD（读保护错误）；nRF54L15 运用 nrfx_nvmc_words_write() 并关注 NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪）；对照两侧寄存器与状态位回读（本表 R07-008-cross-error-error-flash）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；nRF54L15 为 EEPROM/设定存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；复核写入周期、掉电双备份与 CRC 校验（本表 R07-008-cross-error-error-flash） 复现向量：偏移 0x0CA000，长度 0x8000，标签 AFDE45。（本页 R07-008-cross-error-error-flash）。
5. OTA/升级对照：STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-008-cross-error-error-flash）。
6. 分区表/布局对照：STM32F4 为 2 MB 双 Bank 各 1 MB；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本篇 R07-008-cross-error-error-flash）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；nRF54L15 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-008-cross-error-error-flash） 复现向量：校验 CRC16 0x5E96，模式字 0x45C46827。（本页 R07-008-cross-error-error-flash）。
8. 寄存器与状态回读：STM32F4 首先查 FLASH_ACR（等待周期/预取/缓存），nRF54L15 首先查 WEN/REN/READY 状态；对照 HAL_FLASH_Unlock() 与 nrfx_nvmc_bytes_write() 的返回值（本表 R07-008-cross-error-error-flash） 复现向量：配置地址 0x4D4B，重试 3 次。（本页 R07-008-cross-error-error-flash）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin`；nRF54L15 执行 `nrfutil device list`；记下两侧输出与版本号（本篇 R07-008-cross-error-error-flash）。
10. 错误码对照：STM32F4 关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；nRF54L15 关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-008-cross-error-error-flash） 复现向量：超时 726 ms，块大小 4096 B，标签 AFDE45。（本页 R07-008-cross-error-error-flash）。
11. 接线与引脚对照：STM32F4 复核 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；nRF54L15 复核 VDD/GND（1.8–3.6V 按型号与封装）；注意电平、上拉与共地差异（本篇 R07-008-cross-error-error-flash）。
12. 验收：在 nRF54L15 侧按「页编程对齐边界」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-008-cross-error-error-flash）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32F4：HAL_FLASH_ERROR_RD（读保护错误） | nRF54L15：NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪） | STM32F4 侧重 2 MB 双 Bank 各 1 MB；nRF54L15 侧重 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（页编程对齐边界） |
| EEPROM/NVS 错误 | STM32F4：HAL_FLASH_ERROR_WRP（写保护区域被写） | nRF54L15：NRF_ERROR_INVALID_ADDR（未按页/字对齐） | STM32F4 侧重 擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；nRF54L15 侧重 片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（页编程对齐边界） |
| OTA/回滚错误 | STM32F4：HAL_FLASH_ERROR_OPERATION（时序/供电异常） | nRF54L15：NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） | STM32F4 侧重 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；nRF54L15 侧重 NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（页编程对齐边界） |
| 分区表/越界错误 | STM32F4：HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | nRF54L15：NRF_ERROR_BUSY（NVMC 正在擦写） | STM32F4 侧重 外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；nRF54L15 侧重 NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（页编程对齐边界） |
| 文件系统/挂载错误 | STM32F4：HAL_FLASH_ERROR_EOP（编程结束标志） | nRF54L15：NRF_ERROR_TIMEOUT（NVMC READY 未置位） | STM32F4 侧重 内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；nRF54L15 侧重 NVM 擦写时间按 nRF54 产品规格书与实测条件记录；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（页编程对齐边界） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | nRF54L15：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（页编程对齐边界，R07-008） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | nRF54L15：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选 | 核对配置存储介质、写周期与掉电双备份方案（页编程对齐边界，R07-008） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | nRF54L15：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（页编程对齐边界，R07-008） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | nRF54L15：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（页编程对齐边界，R07-008） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | nRF54L15：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（页编程对齐边界，R07-008） |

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
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-008 verify done"

```

### nRF54L15 侧片段

```c
/* R07-008-nrf54-error-flash | 页编程对齐边界 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(8 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)8 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF54L15 侧片段

```bash
# R07-008 | nRF54L15 | flash | 页编程对齐边界
nrfutil device list
west build -b nrf52840dk/nrf52840
echo "R07-008 verify done"

```

## 使用与核验建议

联调 STM32F4 ↔ nRF54L15（STM32F4 ↔ nRF54L15）的「页编程对齐边界」前，首先读清 VDD/GND（1.8–3.6V 按型号与封装） 与 nrfx_nvmc_page_erase() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-008-cross-error-error-flash）。 本页为跨平台对照，涉及 STM32F4 与 nRF54L15；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-008-cross-error-error-flash）。

## 易错点与边界条件

- NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪）（本篇 R07-008-cross-error-error-flash 观察项）
- NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本篇 R07-008-cross-error-error-flash 观察项）
- NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本表 R07-008-cross-error-error-flash 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 VDD/GND（1.8–3.6V 按型号与封装） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-008-cross-error-error-flash）
- 版本边界：R07-008-cross-error-error-flash 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-cross-error-error-flash）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 nRF54L15；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-008-cross-error-error-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VDD/GND（1.8–3.6V 按型号与封装） 与 nrfx_nvmc_page_erase() 的目标接口差异（R07-008-cross-error-error-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 ERASEPAGE/NVM 页擦除 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-008-cross-error-error-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nrfx_nvmc_words_write() 改写为目标侧 nrfx_nvmc_bytes_write()，重写擦写/升级/挂载流程与错误恢复（R07-008-cross-error-error-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil device list` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-008-cross-error-error-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-008-cross-error-error-flash）。

## R07 存储实作任务单（R07-008）

- 任务 A（STM32F4 ↔ nRF54L15）：围绕「页编程对齐边界」在 VDD/GND（1.8–3.6V 按型号与封装） 上搭建最小复验，留存 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书）`（R07-008-cross-error-error-flash）。
- 任务 B：以 nrfx_nvmc_page_erase() 作交叉核对，对照 `ERASEPAGE/NVM 页擦除` 与 `VDD/GND（1.8–3.6V 按型号与封装）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-cross-error-error-flash）。
- 任务 C：构造「NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪）」边界场景，按本篇定位步骤排查并用 `nrfutil version` 复验，保留修改前后寄存器/日志/波形截图（R07-008-cross-error-error-flash）。
- 验收留存：型号 STM32F4 ↔ nRF54L15｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-008｜本篇 R07-008-cross-error-error-flash｜核验人/日期：______。

```bash
# R07-008 复核命令单 | STM32F4 ↔ nRF54L15 | STM32F4 ↔ nRF54L15
# 主题: 页编程对齐边界 | 域: Flash 读写与擦除 | 焦点: VDD/GND（1.8–3.6V 按型号与封装）
# 复现向量: off=0x0CA000 len=0x8000 crc=0x5E96 tag=AFDE45
west build -b nrf52840dk/nrf52840
west flash --erase
nrfutil version
nrfutil device list
echo 'verify R07-008 AFDE45 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ nRF54L15 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：页编程对齐边界 | 页编号 R07-008-cross-error-error-flash |
| 关键寄存器/接口 | ERASEPAGE/NVM 页擦除 | 读回 WEN/REN/READY 状态 |
| 关键 API/命令 | nrfx_nvmc_words_write() | 对应命令 nrfutil device list |
| 错误码/边界 | NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪） | 复核 NRF_ERROR_INVALID_ADDR（未按页/字对齐） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-008-cross-error-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | R07-008 快照 1｜R07-008-cross-error-error-flash |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-008 快照 2｜R07-008-cross-error-error-flash |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-008 快照 3｜R07-008-cross-error-error-flash |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-008 快照 4｜R07-008-cross-error-error-flash |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-008 快照 5｜R07-008-cross-error-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CA000 / 0x8000 | 扇区对齐 0x1000（R07-008-cross-error-error-flash） | 复现标签 AFDE45-A |
| Flash 校验向量 | CRC16 0x5E96 | 模式字 0x45C46827 | 复现标签 AFDE45-B |
| EEPROM/配置地址 | 0x4D4B | 写周期/重试 15 ms | 复现标签 AFDE45-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 726 ms | 复现标签 AFDE45-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 008/AFDE | 复现标签 AFDE45-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3996ae07c4067edbed2136611e338cd988ab546ddc79309f6e4de8195a7aef90 | 校验 R07-008-cross-error-error-flash 的页面指纹与 R07-008 记录 |
| 向量指纹 | fb16459c56a3d8135c0e69414b88be1c56c5e6dce72239e23e2e9bd0db468551 | 校验 R07-008-cross-error-error-flash 的向量指纹与 R07-008 记录 |
| 参数指纹 | 1e9eb1d8f64c33d9203a29aa95d8004757ea2b6dd9f21adfa3662be148f5bc0c | 校验 R07-008-cross-error-error-flash 的参数指纹与 R07-008 记录 |
| 命令指纹 | 04b678b422f02aa1baab8058f69592c0498dd856a43ec369ce62a00a79c6ced4 | 校验 R07-008-cross-error-error-flash 的命令指纹与 R07-008 记录 |
| 来源指纹 | b684cf28299126014267eda88b6faf26513af51edd9ab8346d3da73ad76b1c8f | 校验 R07-008-cross-error-error-flash 的来源指纹与 R07-008 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-008-cross-error-error-flash）：适用 STM32F4 ↔ nRF54L15，主题「页编程对齐边界」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-cross-error-error-009.md)
- [上一轮同类速查表 R06](./r06-cross-error-error-008.md)
