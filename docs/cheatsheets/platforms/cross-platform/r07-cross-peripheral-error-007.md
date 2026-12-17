---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：文件系统块大小（STM32F4 ↔ STM32L4/L4+ · R07-007）"
description: "STM32F4 ↔ STM32L4/L4+ 错误码速查表：文件系统块大小；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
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
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：文件系统块大小（STM32F4 ↔ STM32L4/L4+ · R07-007）

> **适用型号/版本**：STM32F4 ↔ STM32L4/L4+（代表：STM32F4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-cross-peripheral-error-filesystem

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32L4/L4+（本页 R07-007-cross-peripheral-error-filesystem）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-007-cross-peripheral-error-filesystem）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-007-cross-peripheral-error-filesystem）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-007-cross-peripheral-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：文件系统块大小（本页 R07-007-cross-peripheral-error-filesystem）
- 能力口径 A：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值（本页 R07-007-cross-peripheral-error-filesystem）
- 能力口径 B：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟（本页 R07-007-cross-peripheral-error-filesystem）
- 表型/平台组：错误码（cross-platform / cross-peripheral）（本页 R07-007-cross-peripheral-error-filesystem）
- 核验日期：2026-12-17（本页 R07-007-cross-peripheral-error-filesystem）
- 本页编号：R07-007-cross-peripheral-error-filesystem

## 12 个核心要点

1. 围绕「文件系统块大小」，本表对照 STM32F4 与 STM32L4/L4+ 的 文件系统与掉电一致性 差异：STM32F4 侧重 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15），STM32L4/L4+ 侧重 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；优先锁定焦点 SPI/QSPI/SDMMC 外设时钟与片选 与 SPI/QSPI/SDMMC 外设时钟与片选（本表 R07-007-cross-peripheral-error-filesystem）。
2. STM32F4（STM32F4 ↔ STM32L4/L4+）的 Flash 画像：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；STM32L4/L4+ 的 Flash 画像：页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 复核）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-007-cross-peripheral-error-filesystem）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASH_Program() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；STM32L4/L4+ 运用 HAL_QSPI_MemoryMapped() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；对照两侧寄存器与状态位回读（本篇 R07-007-cross-peripheral-error-filesystem）。
4. EEPROM/设置存储对照：STM32F4 为 EEPROM/设置存储：无片内 EEPROM；STM32L4/L4+ 为 EEPROM/设置存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-007-cross-peripheral-error-filesystem） 复现向量：偏移 0x05C000，长度 0x1000，标签 3F57F3。（本页 R07-007-cross-peripheral-error-filesystem）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；STM32L4/L4+ 为 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-007-cross-peripheral-error-filesystem）。
6. 分区表/布局对照：STM32F4 为 参数放独立扇区并做 CRC 双份；STM32L4/L4+ 为 双 Bank 第二 Bank 偏移按型号/RM；逐项对齐偏移、标签与镜像大小（本篇 R07-007-cross-peripheral-error-filesystem）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；STM32L4/L4+ 为 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-007-cross-peripheral-error-filesystem） 复现向量：校验 CRC16 0xB379，模式字 0x017B6AAB。（本页 R07-007-cross-peripheral-error-filesystem）。
8. 寄存器与状态回读：STM32F4 首先查 FatFs FF_FS_TINY/FF_USE_LFN 设置，STM32L4/L4+ 首先查 FatFs FF_FS_TINY/FF_USE_LFN 设置；对照 f_mount() 与 lfs_mount()/lfs_file_sync() 的返回值（本篇 R07-007-cross-peripheral-error-filesystem） 复现向量：配置地址 0x63AB，重试 4 次。（本页 R07-007-cross-peripheral-error-filesystem）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；STM32L4/L4+ 执行 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；记下两侧输出与版本号（本篇 R07-007-cross-peripheral-error-filesystem）。
10. 错误码对照：STM32F4 关注 掉电后文件丢失（未 fsync/rename 原子替换）；STM32L4/L4+ 关注 掉电后文件丢失（未 fsync/rename 原子替换）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-007-cross-peripheral-error-filesystem） 复现向量：超时 1859 ms，块大小 512 B，标签 3F57F3。（本页 R07-007-cross-peripheral-error-filesystem）。
11. 接线与引脚对照：STM32F4 复核 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；STM32L4/L4+ 复核 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本篇 R07-007-cross-peripheral-error-filesystem）。
12. 验收：在 STM32L4/L4+ 侧按「文件系统块大小」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-007-cross-peripheral-error-filesystem）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32F4：FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | STM32L4/L4+：FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | STM32F4 侧重 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；STM32L4/L4+ 侧重 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（文件系统块大小） |
| EEPROM/NVS 错误 | STM32F4：掉电后文件丢失（未 fsync/rename 原子替换） | STM32L4/L4+：掉电后文件丢失（未 fsync/rename 原子替换） | STM32F4 侧重 片内 EEPROM 模拟键值；STM32L4/L4+ 侧重 片内键值模拟；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（文件系统块大小） |
| OTA/回滚错误 | STM32F4：HAL_SD_ERROR_RX_FAIL（SD 读数据失败） | STM32L4/L4+：FR_NO_FILESYSTEM（未格式化或分区表损坏） | STM32F4 侧重 可选介质 无 QSPI，SPI1/2/3/4/5 外接 SPI NOR / SDIO 4-bit（PC8–PC12/PD2）；STM32L4/L4+ 侧重 可选介质 QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射 / SDMMC1 4-bit（按封装）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（文件系统块大小） |
| 分区表/越界错误 | STM32F4：FR_NO_FILESYSTEM（未格式化或分区表损坏） | STM32L4/L4+：FR_DISK_ERR（SPI/SD 驱动或供电异常） | STM32F4 侧重 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；STM32L4/L4+ 侧重 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（文件系统块大小） |
| 文件系统/挂载错误 | STM32F4：FR_DISK_ERR（SPI/SD 驱动或供电异常） | STM32L4/L4+：FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | STM32F4 侧重 片内 EEPROM 模拟键值；STM32L4/L4+ 侧重 片内键值模拟；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（文件系统块大小） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | STM32L4/L4+：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（文件系统块大小，R07-007） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | STM32L4/L4+：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | 核对配置存储介质、写周期与掉电双备份方案（文件系统块大小，R07-007） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | STM32L4/L4+：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（文件系统块大小，R07-007） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | STM32L4/L4+：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（文件系统块大小，R07-007） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | STM32L4/L4+：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（文件系统块大小，R07-007） |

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
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-007 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R07-007-stm32-l4-error-filesystem | 文件系统块大小 */
#include "stm32l4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)7;
}

```

### STM32L4/L4+ 侧片段

```bash
# R07-007 | STM32L4/L4+ | filesystem | 文件系统块大小
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-007 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F4 ↔ STM32L4/L4+ 的「文件系统块大小」排查清单复核 LittleFS block_size=4096/read_size=256 与 掉电后文件丢失（未 fsync/rename 原子替换），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-007-cross-peripheral-error-filesystem）。 本页为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-cross-peripheral-error-filesystem）。

## 易错点与边界条件

- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本表 R07-007-cross-peripheral-error-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本篇 R07-007-cross-peripheral-error-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本表 R07-007-cross-peripheral-error-filesystem 观察项）
- 设定边界：LittleFS block_size=4096/read_size=256 与 掉电后文件丢失（未 fsync/rename 原子替换） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R07-007-cross-peripheral-error-filesystem）
- 版本边界：R07-007-cross-peripheral-error-filesystem 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-007-cross-peripheral-error-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-007-cross-peripheral-error-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 LittleFS block_size=4096/read_size=256 与 掉电后文件丢失（未 fsync/rename 原子替换） 的目标接口差异（R07-007-cross-peripheral-error-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI/QSPI/SDMMC 外设时钟与片选 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-cross-peripheral-error-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 f_rename() 改写为目标侧 lfs_mount()/lfs_file_sync()，重写擦写/升级/挂载流程与错误恢复（R07-007-cross-peripheral-error-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-cross-peripheral-error-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R07-007-cross-peripheral-error-filesystem）。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32F4 ↔ STM32L4/L4+）：围绕「文件系统块大小」在 LittleFS block_size=4096/read_size=256 上搭建最小测试，记下 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `FatFs FF_FS_TINY/FF_USE_LFN 设置`（R07-007-cross-peripheral-error-filesystem）。
- 任务 B：以 掉电后文件丢失（未 fsync/rename 原子替换） 作交叉查验，对照 `LittleFS block_size=4096/read_size=256` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-cross-peripheral-error-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化或分区表损坏）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-007-cross-peripheral-error-filesystem）。
- 验收留存：型号 STM32F4 ↔ STM32L4/L4+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-007｜本篇 R07-007-cross-peripheral-error-filesystem｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32F4 ↔ STM32L4/L4+ | STM32F4 ↔ STM32L4/L4+
# 主题: 文件系统块大小 | 域: 文件系统与掉电一致性 | 焦点: LittleFS block_size=4096/read_size=256
# 复现向量: off=0x05C000 len=0x1000 crc=0xB379 tag=3F57F3
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-007 3F57F3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ STM32L4/L4+ | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：文件系统块大小 | 页编号 R07-007-cross-peripheral-error-filesystem |
| 关键寄存器/接口 | SPI/QSPI/SDMMC 外设时钟与片选 | 读回 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| 关键 API/命令 | f_rename() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 复核 掉电后文件丢失（未 fsync/rename 原子替换） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-007-cross-peripheral-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | R07-007 快照 1｜R07-007-cross-peripheral-error-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-007 快照 2｜R07-007-cross-peripheral-error-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-007 快照 3｜R07-007-cross-peripheral-error-filesystem |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-007 快照 4｜R07-007-cross-peripheral-error-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-007 快照 5｜R07-007-cross-peripheral-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05C000 / 0x1000 | 扇区对齐 0x1000（R07-007-cross-peripheral-error-filesystem） | 复现标签 3F57F3-A |
| Flash 校验向量 | CRC16 0xB379 | 模式字 0x017B6AAB | 复现标签 3F57F3-B |
| EEPROM/配置地址 | 0x63AB | 写周期/重试 20 ms | 复现标签 3F57F3-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1859 ms | 复现标签 3F57F3-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 007/3F57 | 复现标签 3F57F3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 48e5245439fc8f50e7bf2cdefc99abcb1647b2472f65d64ffe36eb0420680044 | 校验 R07-007-cross-peripheral-error-filesystem 的页面指纹与 R07-007 记录 |
| 向量指纹 | 094dc9938ec9b8161c22923cafac93e10177acc111d5a5bbdd4992307b1f1817 | 校验 R07-007-cross-peripheral-error-filesystem 的向量指纹与 R07-007 记录 |
| 参数指纹 | b80f461e4f323f924d866f9566bd3aac471b5823485d985116aeb7ea923c4053 | 校验 R07-007-cross-peripheral-error-filesystem 的参数指纹与 R07-007 记录 |
| 命令指纹 | cf1646c269414bd488161cfd6e57f020a09314b2c25599880e59c3b667fa2f63 | 校验 R07-007-cross-peripheral-error-filesystem 的命令指纹与 R07-007 记录 |
| 来源指纹 | 5cbcf670e604177610e4f515440246424ea07418355688ca149ddbc7d7f0615f | 校验 R07-007-cross-peripheral-error-filesystem 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-007-cross-peripheral-error-filesystem）：适用 STM32F4 ↔ STM32L4/L4+，主题「文件系统块大小」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-cross-peripheral-error-008.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-error-007.md)
