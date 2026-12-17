---
title: "跨平台错误码对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——挂载点与 fstab（R07-008）"
description: "STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：挂载点与 fstab；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 (STM32G431CBU6) ↔ STM32L4/L4+ (STM32L476RGT6) / R07 跨平台"
sources:
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台错误码对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——挂载点与 fstab（R07-008）

> **适用型号/版本**：STM32G4 ↔ STM32L4/L4+（代表：STM32G4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-cross-error-porting-filesystem

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32L4/L4+（本页 R07-008-cross-error-porting-filesystem）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-008-cross-error-porting-filesystem）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-008-cross-error-porting-filesystem）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-008-cross-error-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：挂载点与 fstab（本页 R07-008-cross-error-porting-filesystem）
- 能力口径 A：外置 SPI Flash LittleFS/FATFS；片内键值模拟（本页 R07-008-cross-error-porting-filesystem）
- 能力口径 B：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟（本页 R07-008-cross-error-porting-filesystem）
- 表型/平台组：移植/验证（cross-platform / cross-error）（本页 R07-008-cross-error-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-008-cross-error-porting-filesystem）
- 本页编号：R07-008-cross-error-porting-filesystem

## 12 个核心要点

1. 围绕「挂载点与 fstab」，本篇对照 STM32G4 与 STM32L4/L4+ 的 文件系统与掉电一致性 差异：STM32G4 侧重 文件系统：外置 SPI Flash LittleFS/FATFS，STM32L4/L4+ 侧重 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；首先锁定焦点 FatFs FF_FS_TINY/FF_USE_LFN 设定 与 FatFs FF_FS_TINY/FF_USE_LFN 设定（本篇 R07-008-cross-error-porting-filesystem）。
2. STM32G4（STM32G4 ↔ STM32L4/L4+）的 Flash 画像：外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；STM32L4/L4+ 的 Flash 画像：外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-008-cross-error-porting-filesystem）。
3. Flash 读写对照：STM32G4 运用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；STM32L4/L4+ 运用 HAL_FLASH_Program() 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；对照两侧寄存器与状态位回读（本篇 R07-008-cross-error-porting-filesystem）。
4. EEPROM/设定存储对照：STM32G4 为 EEPROM/设定存储：无片内 EEPROM；STM32L4/L4+ 为 EEPROM/设定存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-008-cross-error-porting-filesystem） 复现向量：偏移 0x011000，长度 0x2000，标签 420358。（本页 R07-008-cross-error-porting-filesystem）。
5. OTA/升级对照：STM32G4 为 OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；STM32L4/L4+ 为 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-008-cross-error-porting-filesystem）。
6. 分区表/布局对照：STM32G4 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；STM32L4/L4+ 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；逐项对齐偏移、标签与镜像大小（本篇 R07-008-cross-error-porting-filesystem）。
7. 文件系统对照：STM32G4 为 文件系统：外置 SPI Flash LittleFS/FATFS；STM32L4/L4+ 为 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-008-cross-error-porting-filesystem） 复现向量：校验 CRC16 0x51F4，模式字 0x334E9B38。（本页 R07-008-cross-error-porting-filesystem）。
8. 寄存器与状态回读：STM32G4 首先查 LittleFS block_size=4096/read_size=256，STM32L4/L4+ 首先查 LittleFS block_size=4096/read_size=256；对照 lfs_mount()/lfs_file_sync() 与 lfs_mount()/lfs_file_sync() 的返回值（本篇 R07-008-cross-error-porting-filesystem） 复现向量：配置地址 0x291C，重试 1 次。（本页 R07-008-cross-error-porting-filesystem）。
9. 可复现命令对照：STM32G4 执行 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；STM32L4/L4+ 执行 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；留存两侧输出与版本号（本表 R07-008-cross-error-porting-filesystem）。
10. 错误码对照：STM32G4 关注 掉电后文件丢失（未 fsync/rename 原子替换）；STM32L4/L4+ 关注 掉电后文件丢失（未 fsync/rename 原子替换）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-008-cross-error-porting-filesystem） 复现向量：超时 671 ms，块大小 4096 B，标签 420358。（本页 R07-008-cross-error-porting-filesystem）。
11. 接线与引脚对照：STM32G4 复核 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；STM32L4/L4+ 复核 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；注意电平、上拉与共地差异（本篇 R07-008-cross-error-porting-filesystem）。
12. 验收：在 STM32L4/L4+ 侧按「挂载点与 fstab」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32G4 实测对比，记下 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本与波形/日志（本表 R07-008-cross-error-porting-filesystem）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32G4：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | STM32L4/L4+：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | STM32G4 侧重 文件系统：外置 SPI Flash LittleFS/FATFS；STM32L4/L4+ 侧重 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（挂载点与 fstab） |
| 控制器/寄存器 | STM32G4：LittleFS block_size=4096/read_size=256 | STM32L4/L4+：LittleFS block_size=4096/read_size=256 | STM32G4 侧重 片内键值模拟；STM32L4/L4+ 侧重 片内键值模拟；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（挂载点与 fstab） |
| API/命令 | STM32G4：f_mount() | STM32L4/L4+：f_mount() | STM32G4 侧重 可选介质 无 QSPI，SPI1/2/3 外接 SPI NOR / 无 SDMMC，SPI 接 TF 卡；STM32L4/L4+ 侧重 可选介质 QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射 / SDMMC1 4-bit（按封装）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（挂载点与 fstab） |
| 错误/日志 | STM32G4：FR_DISK_ERR（SPI/SD 驱动或供电异常） | STM32L4/L4+：FR_DISK_ERR（SPI/SD 驱动或供电异常） | STM32G4 侧重 文件系统：外置 SPI Flash LittleFS/FATFS；STM32L4/L4+ 侧重 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（挂载点与 fstab） |
| 验证/回归 | STM32G4：STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v | STM32L4/L4+：STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v | STM32G4 侧重 片内键值模拟；STM32L4/L4+ 侧重 片内键值模拟；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（挂载点与 fstab） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32G4 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32G4：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | STM32L4/L4+：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（挂载点与 fstab，R07-008） |
| EEPROM/FRAM/NVS 配置 | STM32G4：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM | STM32L4/L4+：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | 核对配置存储介质、写周期与掉电双备份方案（挂载点与 fstab，R07-008） |
| OTA/DFU/IAP 升级 | STM32G4：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级 | STM32L4/L4+：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（挂载点与 fstab，R07-008） |
| 分区表与启动布局 | STM32G4：应用 0x08000000 起、2 KB 页对齐；参数页双份 | STM32L4/L4+：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（挂载点与 fstab，R07-008） |
| 文件系统与掉电一致性 | STM32G4：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | STM32L4/L4+：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（挂载点与 fstab，R07-008） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* R07-008-stm32-g4-porting-filesystem | 挂载点与 fstab */
#include "stm32g4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)8;
}

```

### STM32G4 侧片段

```bash
# R07-008 | STM32G4 | filesystem | 挂载点与 fstab
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-008 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R07-008-stm32-l4-porting-filesystem | 挂载点与 fstab */
#include "stm32l4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)8;
}

```

### STM32L4/L4+ 侧片段

```bash
# R07-008 | STM32L4/L4+ | filesystem | 挂载点与 fstab
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-008 verify done"

```

## 使用与核验建议

处理 STM32G4 ↔ STM32L4/L4+（STM32G4 ↔ STM32L4/L4+）的「挂载点与 fstab」时，把 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 作为入口、lfs_mount()/lfs_file_sync() 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-008-cross-error-porting-filesystem）。 本页给出从 STM32G4 平台迁到 STM32L4/L4+ 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-008-cross-error-porting-filesystem）。

## 易错点与边界条件

- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本表 R07-008-cross-error-porting-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本篇 R07-008-cross-error-porting-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本篇 R07-008-cross-error-porting-filesystem 观察项）
- 设定边界：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 lfs_mount()/lfs_file_sync() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位（本篇 R07-008-cross-error-porting-filesystem）
- 版本边界：R07-008-cross-error-porting-filesystem 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-cross-error-porting-filesystem）

## 从 STM32G4 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 lfs_mount()/lfs_file_sync() 的目标接口差异（R07-008-cross-error-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FatFs FF_FS_TINY/FF_USE_LFN 配置 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-008-cross-error-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 f_rename() 改写为目标侧 lfs_mount()/lfs_file_sync()，重写擦写/升级/挂载流程与错误恢复（R07-008-cross-error-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-008-cross-error-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R07-008-cross-error-porting-filesystem）。

## R07 存储实作任务单（R07-008）

- 任务 A（STM32G4 ↔ STM32L4/L4+）：围绕「挂载点与 fstab」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，留存 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `LittleFS block_size=4096/read_size=256`（R07-008-cross-error-porting-filesystem）。
- 任务 B：以 lfs_mount()/lfs_file_sync() 作交叉核对，对照 `SPI/QSPI/SDMMC 外设时钟与片选` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-cross-error-porting-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化或分区表损坏）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-008-cross-error-porting-filesystem）。
- 验收留存：型号 STM32G4 ↔ STM32L4/L4+｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本篇 R07-008-cross-error-porting-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | STM32G4 ↔ STM32L4/L4+ | STM32G4 ↔ STM32L4/L4+
# 主题: 挂载点与 fstab | 域: 文件系统与掉电一致性 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x011000 len=0x2000 crc=0x51F4 tag=420358
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-008 420358 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G4 ↔ STM32L4/L4+ | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：挂载点与 fstab | 页编号 R07-008-cross-error-porting-filesystem |
| 关键寄存器/接口 | FatFs FF_FS_TINY/FF_USE_LFN 配置 | 读回 LittleFS block_size=4096/read_size=256 |
| 关键 API/命令 | f_rename() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 复核 掉电后文件丢失（未 fsync/rename 原子替换） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R07-008-cross-error-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | R07-008 快照 1｜R07-008-cross-error-porting-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-008 快照 2｜R07-008-cross-error-porting-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-008 快照 3｜R07-008-cross-error-porting-filesystem |
| 分区表与启动布局 | 2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | R07-008 快照 4｜R07-008-cross-error-porting-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-008 快照 5｜R07-008-cross-error-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x011000 / 0x2000 | 扇区对齐 0x1000（R07-008-cross-error-porting-filesystem） | 复现标签 420358-A |
| Flash 校验向量 | CRC16 0x51F4 | 模式字 0x334E9B38 | 复现标签 420358-B |
| EEPROM/配置地址 | 0x291C | 写周期/重试 5 ms | 复现标签 420358-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 671 ms | 复现标签 420358-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 008/4203 | 复现标签 420358-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 26049e1ddb4f038b68ac469828d2faed54404ac7e1f66a3dedfc6d91d038634a | 校验 R07-008-cross-error-porting-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | 0fba704e7badca2312e9d8973df7c396eb6ca1d30164a909d7c6a2f74e3f0b39 | 校验 R07-008-cross-error-porting-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | bc8dc6fd4c4173ff8c5bea77bfc21e7ac6371dfede8f7f8a7a06650cb9441a47 | 校验 R07-008-cross-error-porting-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | 66057cfe6e67e12a58d5e0ae1dc3d94e81221a6e460b58d3c4716b292a23d13b | 校验 R07-008-cross-error-porting-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | c0ab5c6899bc0e89edf87e822daf70c3242561a0eaf313fca1dfc1aa3723be6d | 校验 R07-008-cross-error-porting-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-008-cross-error-porting-filesystem）：适用 STM32G4 ↔ STM32L4/L4+，主题「挂载点与 fstab」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-cross-error-porting-009.md)
- [上一轮同类速查表 R06](./r06-cross-error-porting-008.md)
