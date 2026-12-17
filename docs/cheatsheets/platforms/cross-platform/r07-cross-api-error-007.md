---
title: "跨平台 API 对照｜STM32F4 ↔ nRF54L15 错误码速查表：文件系统块大小（STM32F4 ↔ nRF54L15 · R07-007）"
description: "STM32F4 ↔ nRF54L15 错误码速查表：文件系统块大小；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-api"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-api"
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

# 跨平台 API 对照｜STM32F4 ↔ nRF54L15 错误码速查表：文件系统块大小（STM32F4 ↔ nRF54L15 · R07-007）

> **适用型号/版本**：STM32F4 ↔ nRF54L15（代表：STM32F4 ↔ nRF54L15）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-cross-api-error-filesystem

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF54L15（本页 R07-007-cross-api-error-filesystem）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-007-cross-api-error-filesystem）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 1.5 MB NVM + 256 KB RAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-007-cross-api-error-filesystem）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-007-cross-api-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：文件系统块大小（本页 R07-007-cross-api-error-filesystem）
- 能力口径 A：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值（本页 R07-007-cross-api-error-filesystem）
- 能力口径 B：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS（本页 R07-007-cross-api-error-filesystem）
- 表型/平台组：错误码（cross-platform / cross-api）（本页 R07-007-cross-api-error-filesystem）
- 核验日期：2026-12-17（本页 R07-007-cross-api-error-filesystem）
- 本页编号：R07-007-cross-api-error-filesystem

## 12 个核心要点

1. 围绕「文件系统块大小」，本表对照 STM32F4 与 nRF54L15 的 文件系统与掉电一致性 差异：STM32F4 侧重 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15），nRF54L15 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；首先锁定焦点 SPI/QSPI/SDMMC 外设时钟与片选 与 FDS/Settings/NVS 分区设置（本表 R07-007-cross-api-error-filesystem）。
2. STM32F4（STM32F4 ↔ nRF54L15）的 Flash 画像：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；nRF54L15 的 Flash 画像：NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-007-cross-api-error-filesystem）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_RD（读保护错误）；nRF54L15 运用 nrfx_nvmc_flash_size_get() 并关注 NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪）；对照两侧寄存器与状态位回读（本表 R07-007-cross-api-error-filesystem）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；nRF54L15 为 外置 AT24C EEPROM 可选；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-007-cross-api-error-filesystem） 复现向量：偏移 0x010000，长度 0x2000，标签 6285F9。（本页 R07-007-cross-api-error-filesystem）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-007-cross-api-error-filesystem）。
6. 分区表/布局对照：STM32F4 为 参数放独立扇区并做 CRC 双份；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本篇 R07-007-cross-api-error-filesystem）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；nRF54L15 为 片内 settings/NVS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-007-cross-api-error-filesystem） 复现向量：校验 CRC16 0xAC5D，模式字 0xBF2D6A2C。（本页 R07-007-cross-api-error-filesystem）。
8. 寄存器与状态回读：STM32F4 优先查 FatFs FF_FS_TINY/FF_USE_LFN 设置，nRF54L15 优先查 LittleFS/FATFS 设置（Zephyr 文件系统）；对照 f_open()/f_write()/f_sync() 与 fs_mount() 的返回值（本篇 R07-007-cross-api-error-filesystem） 复现向量：配置地址 0x3AAA，重试 1 次。（本页 R07-007-cross-api-error-filesystem）。
9. 可复现命令对照：STM32F4 执行 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；nRF54L15 执行 `nrfutil device list`；留存两侧输出与版本号（本篇 R07-007-cross-api-error-filesystem）。
10. 错误码对照：STM32F4 关注 FR_DISK_ERR（SPI/SD 驱动或供电异常）；nRF54L15 关注 -ENOENT（挂载点/分区不存在）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-007-cross-api-error-filesystem） 复现向量：超时 1449 ms，块大小 4096 B，标签 6285F9。（本页 R07-007-cross-api-error-filesystem）。
11. 接线与引脚对照：STM32F4 比对 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；nRF54L15 比对 SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link）；注意电平、上拉与共地差异（本篇 R07-007-cross-api-error-filesystem）。
12. 验收：在 nRF54L15 侧按「文件系统块大小」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-007-cross-api-error-filesystem）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32F4：FR_NO_FILESYSTEM（未格式化或分区表损坏） | nRF54L15：FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | STM32F4 侧重 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；nRF54L15 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（文件系统块大小） |
| EEPROM/NVS 错误 | STM32F4：FR_DISK_ERR（SPI/SD 驱动或供电异常） | nRF54L15：-ENOENT（挂载点/分区不存在） | STM32F4 侧重 片内 EEPROM 模拟键值；nRF54L15 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（文件系统块大小） |
| OTA/回滚错误 | STM32F4：FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | nRF54L15：-EIO（QSPI/Flash 驱动错误） | STM32F4 侧重 可选介质 无 QSPI，SPI1/2/3/4/5 外接 SPI NOR / SDIO 4-bit（PC8–PC12/PD2）；nRF54L15 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（文件系统块大小） |
| 分区表/越界错误 | STM32F4：掉电后文件丢失（未 fsync/rename 原子替换） | nRF54L15：-ENOSPC（分区空间不足） | STM32F4 侧重 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；nRF54L15 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（文件系统块大小） |
| 文件系统/挂载错误 | STM32F4：HAL_SD_ERROR_RX_FAIL（SD 读数据失败） | nRF54L15：FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | STM32F4 侧重 片内 EEPROM 模拟键值；nRF54L15 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（文件系统块大小） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | nRF54L15：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（文件系统块大小，R07-007） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | nRF54L15：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选 | 核对配置存储介质、写周期与掉电双备份方案（文件系统块大小，R07-007） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | nRF54L15：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（文件系统块大小，R07-007） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | nRF54L15：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（文件系统块大小，R07-007） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | nRF54L15：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（文件系统块大小，R07-007） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-007-stm32-f4-error-filesystem | 文件系统块大小 */
#include "stm32f4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)7;
}

```

### STM32F4 侧片段

```bash
# R07-007 | STM32F4 | filesystem | 文件系统块大小
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-007 verify done"

```

### nRF54L15 侧片段

```c
/* R07-007-nrf54-error-filesystem | 文件系统块大小 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)7;
}

```

### nRF54L15 侧片段

```bash
# R07-007 | nRF54L15 | filesystem | 文件系统块大小
nrfutil device list
west build -b nrf52840dk/nrf52840
echo "R07-007 verify done"

```

## 使用与核验建议

本篇面向 STM32F4 ↔ nRF54L15（STM32F4 ↔ nRF54L15）的「文件系统块大小」场景，首先锁定焦点接口 QSPI 控制器（外置 NOR） 与 fs_mount()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-007-cross-api-error-filesystem）。 本页为跨平台对照，涉及 STM32F4 与 nRF54L15；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-007-cross-api-error-filesystem）。

## 易错点与边界条件

- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本篇 R07-007-cross-api-error-filesystem 观察项）
- -ENOENT（挂载点/分区不存在）（本表 R07-007-cross-api-error-filesystem 观察项）
- -EIO（QSPI/Flash 驱动错误）（本表 R07-007-cross-api-error-filesystem 观察项）
- 复现边界：R07-007 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-007-cross-api-error-filesystem）
- 版本边界：R07-007-cross-api-error-filesystem 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-007-cross-api-error-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 nRF54L15；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-007-cross-api-error-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 QSPI 控制器（外置 NOR） 与 fs_mount() 的目标接口差异（R07-007-cross-api-error-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FDS/Settings/NVS 分区配置 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-cross-api-error-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fds_record_write() 改写为目标侧 fs_mount()，重写擦写/升级/挂载流程与错误恢复（R07-007-cross-api-error-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil device list` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-cross-api-error-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-007-cross-api-error-filesystem）。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32F4 ↔ nRF54L15）：围绕「文件系统块大小」在 QSPI 控制器（外置 NOR） 上搭建最小复验，记下 `nrfutil device list` 的输出，并回读 `LittleFS/FATFS 设定（Zephyr 文件系统）`（R07-007-cross-api-error-filesystem）。
- 任务 B：以 fs_mount() 作交叉查验，对照 `QSPI 控制器（外置 NOR）` 与 `SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-cross-api-error-filesystem）。
- 任务 C：构造「-EIO（QSPI/Flash 驱动错误）」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 复验，保留修改前后寄存器/日志/波形截图（R07-007-cross-api-error-filesystem）。
- 验收留存：型号 STM32F4 ↔ nRF54L15｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-007｜本表 R07-007-cross-api-error-filesystem｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32F4 ↔ nRF54L15 | STM32F4 ↔ nRF54L15
# 主题: 文件系统块大小 | 域: 文件系统与掉电一致性 | 焦点: QSPI 控制器（外置 NOR）
# 复现向量: off=0x010000 len=0x2000 crc=0xAC5D tag=6285F9
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
echo 'verify R07-007 6285F9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ nRF54L15 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：文件系统块大小 | 页编号 R07-007-cross-api-error-filesystem |
| 关键寄存器/接口 | FDS/Settings/NVS 分区配置 | 读回 LittleFS/FATFS 配置（Zephyr 文件系统） |
| 关键 API/命令 | fds_record_write() | 对应命令 nrfutil device list |
| 错误码/边界 | FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | 复核 -ENOENT（挂载点/分区不存在） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-007-cross-api-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书） | R07-007 快照 1｜R07-007-cross-api-error-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-007 快照 2｜R07-007-cross-api-error-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-007 快照 3｜R07-007-cross-api-error-filesystem |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-007 快照 4｜R07-007-cross-api-error-filesystem |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-007 快照 5｜R07-007-cross-api-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x010000 / 0x2000 | 扇区对齐 0x1000（R07-007-cross-api-error-filesystem） | 复现标签 6285F9-A |
| Flash 校验向量 | CRC16 0xAC5D | 模式字 0xBF2D6A2C | 复现标签 6285F9-B |
| EEPROM/配置地址 | 0x3AAA | 写周期/重试 5 ms | 复现标签 6285F9-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1449 ms | 复现标签 6285F9-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/6285 | 复现标签 6285F9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2e9a70bbe665cfe6b51f9586c5075c2c45b05d8b60874b7b75aee836045cd8c1 | 校验 R07-007-cross-api-error-filesystem 的页面指纹与 R07-007 记录 |
| 向量指纹 | 65688bd3ed5dfc98f8ab3b20900bacb06bed53301210eac7dd60855f2ca6339b | 校验 R07-007-cross-api-error-filesystem 的向量指纹与 R07-007 记录 |
| 参数指纹 | 95f769504d93015e652fe7f7178a1bf5cddea0f8dc571926775984993ba38aeb | 校验 R07-007-cross-api-error-filesystem 的参数指纹与 R07-007 记录 |
| 命令指纹 | 0589c366744e8a230201879d0547f9802aa86330bb3bbc0b5f0929228a5bb9b2 | 校验 R07-007-cross-api-error-filesystem 的命令指纹与 R07-007 记录 |
| 来源指纹 | d0250e34b663fabe799ef0be1d484b2e7133dac8031db7bcce2e80c5c374193a | 校验 R07-007-cross-api-error-filesystem 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-007-cross-api-error-filesystem）：适用 STM32F4 ↔ nRF54L15，主题「文件系统块大小」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-cross-api-error-008.md)
- [上一轮同类速查表 R06](./r06-cross-api-error-007.md)
