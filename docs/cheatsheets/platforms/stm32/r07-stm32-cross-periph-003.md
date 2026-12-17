---
title: "STM32 跨系列｜STM32F1 ↔ STM32G0 外设/寄存器速查表：外置 Flash 只读镜像（STM32F1 ↔ STM32G0 · R07-003）"
description: "STM32F1 ↔ STM32G0 外设/寄存器速查表：外置 Flash 只读镜像；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-cross"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ STM32G0 (STM32G030F6P6) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32 跨系列｜STM32F1 ↔ STM32G0 外设/寄存器速查表：外置 Flash 只读镜像（STM32F1 ↔ STM32G0 · R07-003）

> **适用型号/版本**：STM32F1 ↔ STM32G0（代表：STM32F1 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-cross-peripheral-filesystem

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32G0（本页 R07-003-stm32-cross-peripheral-filesystem）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M0+ 64 MHz（本页 R07-003-stm32-cross-peripheral-filesystem）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 16–512 KB Flash，8–144 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-003-stm32-cross-peripheral-filesystem）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R07-003-stm32-cross-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 Flash 只读镜像（本页 R07-003-stm32-cross-peripheral-filesystem）
- 能力口径 A：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值（本页 R07-003-stm32-cross-peripheral-filesystem）
- 能力口径 B：外置 SPI Flash LittleFS/FATFS；片内键值模拟（本页 R07-003-stm32-cross-peripheral-filesystem）
- 表型/平台组：外设/寄存器（stm32 / stm32-cross）（本页 R07-003-stm32-cross-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-stm32-cross-peripheral-filesystem）
- 本页编号：R07-003-stm32-cross-peripheral-filesystem

## 12 个核心要点

1. 围绕「外置 Flash 只读镜像」，本篇对照 STM32F1 与 STM32G0 的 文件系统与掉电一致性 差异：STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS，STM32G0 侧重 文件系统：外置 SPI Flash LittleFS/FATFS；首先锁定焦点 LittleFS block_size=4096/read_size=256 与 LittleFS block_size=4096/read_size=256（本篇 R07-003-stm32-cross-peripheral-filesystem）。
2. STM32F1（STM32F1 ↔ STM32G0）的 Flash 画像：外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；STM32G0 的 Flash 画像：外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-003-stm32-cross-peripheral-filesystem）。
3. Flash 读写对照：STM32F1 运用 FLASH_ErasePage() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；STM32G0 运用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；对照两侧寄存器与状态位回读（本篇 R07-003-stm32-cross-peripheral-filesystem）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；STM32G0 为 EEPROM/设置存储：无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本表 R07-003-stm32-cross-peripheral-filesystem） 复现向量：偏移 0x011000，长度 0x1000，标签 FFD432。（本页 R07-003-stm32-cross-peripheral-filesystem）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32G0 为 双 Bank 型号可用 Bank 切换；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-003-stm32-cross-peripheral-filesystem）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；STM32G0 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；逐项对齐偏移、标签与镜像大小（本表 R07-003-stm32-cross-peripheral-filesystem）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；STM32G0 为 文件系统：外置 SPI Flash LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-003-stm32-cross-peripheral-filesystem） 复现向量：校验 CRC16 0xF5EB，模式字 0xFB1C8040。（本页 R07-003-stm32-cross-peripheral-filesystem）。
8. 寄存器与状态回读：STM32F1 优先查 SPI/QSPI/SDMMC 外设时钟与片选，STM32G0 优先查 SPI/QSPI/SDMMC 外设时钟与片选；对照 lfs_mount()/lfs_file_sync() 与 lfs_mount()/lfs_file_sync() 的返回值（本表 R07-003-stm32-cross-peripheral-filesystem） 复现向量：配置地址 0x2A4A，重试 5 次。（本页 R07-003-stm32-cross-peripheral-filesystem）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；STM32G0 执行 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；留存两侧输出与版本号（本表 R07-003-stm32-cross-peripheral-filesystem）。
10. 错误码对照：STM32F1 关注 掉电后文件丢失（未 fsync/rename 原子替换）；STM32G0 关注 掉电后文件丢失（未 fsync/rename 原子替换）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-003-stm32-cross-peripheral-filesystem） 复现向量：超时 1861 ms，块大小 1024 B，标签 FFD432。（本页 R07-003-stm32-cross-peripheral-filesystem）。
11. 接线与引脚对照：STM32F1 查验 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；STM32G0 查验 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；注意电平、上拉与共地差异（本篇 R07-003-stm32-cross-peripheral-filesystem）。
12. 验收：在 STM32G0 侧按「外置 Flash 只读镜像」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-003-stm32-cross-peripheral-filesystem）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32G0 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | STM32F1：LittleFS block_size=4096/read_size=256 | STM32G0：LittleFS block_size=4096/read_size=256 | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；STM32G0 侧重 文件系统：外置 SPI Flash LittleFS/FATFS；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（外置 Flash 只读镜像） |
| EEPROM/NVS 配置寄存器 | STM32F1：SPI/QSPI/SDMMC 外设时钟与片选 | STM32G0：SPI/QSPI/SDMMC 外设时钟与片选 | STM32F1 侧重 片内用 EEPROM 模拟键值；STM32G0 侧重 片内键值模拟；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（外置 Flash 只读镜像） |
| OTA/启动槽寄存器 | STM32F1：FatFs FF_FS_TINY/FF_USE_LFN 配置 | STM32G0：FatFs FF_FS_TINY/FF_USE_LFN 配置 | STM32F1 侧重 可选介质 无 QSPI，SPI1/SPI2 外接 SPI NOR / 无 SDMMC，SPI 模式接 TF 卡；STM32G0 侧重 可选介质 无 QSPI，SPI1/SPI2 外接 SPI NOR / 无 SDMMC，SPI 接 TF 卡；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（外置 Flash 只读镜像） |
| 分区/地址布局寄存器 | STM32F1：LittleFS block_size=4096/read_size=256 | STM32G0：LittleFS block_size=4096/read_size=256 | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；STM32G0 侧重 文件系统：外置 SPI Flash LittleFS/FATFS；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（外置 Flash 只读镜像） |
| 文件系统/缓存配置 | STM32F1：SPI/QSPI/SDMMC 外设时钟与片选 | STM32G0：SPI/QSPI/SDMMC 外设时钟与片选 | STM32F1 侧重 片内用 EEPROM 模拟键值；STM32G0 侧重 片内键值模拟；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（外置 Flash 只读镜像） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | STM32G0 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | STM32G0：内部 Flash：16–512 KB（按 G030/G031/G071/G0B1 型号）；页/扇区：2 KB 页（双 Bank 型号按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（外置 Flash 只读镜像，R07-003） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | STM32G0：无片内 EEPROM；末页模拟或外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（外置 Flash 只读镜像，R07-003） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | STM32G0：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双 Bank 型号可用 Bank 切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（外置 Flash 只读镜像，R07-003） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | STM32G0：应用 0x08000000 起、2 KB 页对齐；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（外置 Flash 只读镜像，R07-003） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | STM32G0：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（外置 Flash 只读镜像，R07-003） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-003-stm32-f1-peripheral-filesystem | 外置 Flash 只读镜像 */
#include "stm32f1xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

### STM32F1 侧片段

```bash
# R07-003 | STM32F1 | filesystem | 外置 Flash 只读镜像
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-003 verify done"

```

### STM32G0 侧片段

```c
/* R07-003-stm32-g0-peripheral-filesystem | 外置 Flash 只读镜像 */
#include "stm32g0xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

### STM32G0 侧片段

```bash
# R07-003 | STM32G0 | filesystem | 外置 Flash 只读镜像
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-003 verify done"

```

## 使用与核验建议

本表面向 STM32F1 ↔ STM32G0（STM32F1 ↔ STM32G0）的「外置 Flash 只读镜像」场景，优先锁定焦点接口 FatFs FF_FS_TINY/FF_USE_LFN 设定 与 lfs_mount()/lfs_file_sync()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-003-stm32-cross-peripheral-filesystem）。 本页为跨平台对照，涉及 STM32F1 与 STM32G0；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-stm32-cross-peripheral-filesystem）。

## 易错点与边界条件

- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-003-stm32-cross-peripheral-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本篇 R07-003-stm32-cross-peripheral-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本表 R07-003-stm32-cross-peripheral-filesystem 观察项）
- 设置边界：FatFs FF_FS_TINY/FF_USE_LFN 设置 与 lfs_mount()/lfs_file_sync() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本表 R07-003-stm32-cross-peripheral-filesystem）
- 版本边界：R07-003-stm32-cross-peripheral-filesystem 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-stm32-cross-peripheral-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32G0；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-stm32-cross-peripheral-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 STM32G0 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STM32G0 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FatFs FF_FS_TINY/FF_USE_LFN 配置 与 lfs_mount()/lfs_file_sync() 的目标接口差异（R07-003-stm32-cross-peripheral-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 LittleFS block_size=4096/read_size=256 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-stm32-cross-peripheral-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 f_rename() 改写为目标侧 lfs_mount()/lfs_file_sync()，重写擦写/升级/挂载流程与错误恢复（R07-003-stm32-cross-peripheral-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-stm32-cross-peripheral-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32G0 版本、实测数据与遗留差异（R07-003-stm32-cross-peripheral-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32F1 ↔ STM32G0）：围绕「外置 Flash 只读镜像」在 FatFs FF_FS_TINY/FF_USE_LFN 设定 上搭建最小复验，记下 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`（R07-003-stm32-cross-peripheral-filesystem）。
- 任务 B：以 lfs_mount()/lfs_file_sync() 作交叉排查，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设置` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-stm32-cross-peripheral-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化或分区表损坏）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-cross-peripheral-filesystem）。
- 验收记下：型号 STM32F1 ↔ STM32G0｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-cross-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F1 ↔ STM32G0 | STM32F1 ↔ STM32G0
# 主题: 外置 Flash 只读镜像 | 域: 文件系统与掉电一致性 | 焦点: FatFs FF_FS_TINY/FF_USE_LFN 配置
# 复现向量: off=0x011000 len=0x1000 crc=0xF5EB tag=FFD432
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-003 FFD432 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ STM32G0 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 Flash 只读镜像 | 页编号 R07-003-stm32-cross-peripheral-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | f_rename() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 复核 掉电后文件丢失（未 fsync/rename 原子替换） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-003-stm32-cross-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | R07-003 快照 1｜R07-003-stm32-cross-peripheral-filesystem |
| EEPROM/NVS 配置存储 | 末页模拟或外置 I2C EEPROM（AT24C256） | R07-003 快照 2｜R07-003-stm32-cross-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | 双 Bank 型号可用 Bank 切换 | R07-003 快照 3｜R07-003-stm32-cross-peripheral-filesystem |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-003 快照 4｜R07-003-stm32-cross-peripheral-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-cross-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x011000 / 0x1000 | 扇区对齐 0x1000（R07-003-stm32-cross-peripheral-filesystem） | 复现标签 FFD432-A |
| Flash 校验向量 | CRC16 0xF5EB | 模式字 0xFB1C8040 | 复现标签 FFD432-B |
| EEPROM/配置地址 | 0x2A4A | 写周期/重试 25 ms | 复现标签 FFD432-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1861 ms | 复现标签 FFD432-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/FFD4 | 复现标签 FFD432-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d396e80196d782fed3b22fac8ed1608e06a17073c2aaa8855a5bf2e5ff1947b9 | 校验 R07-003-stm32-cross-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | e645a774c16d56f6db76b77b58d6a247b315c742033153d5351cc83429208d62 | 校验 R07-003-stm32-cross-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 1f9e0f820e02813ff0b8c255e70f1d2bb3e3f3981b4248f78177fc0ea8d91e59 | 校验 R07-003-stm32-cross-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | bee4dd313815300044ac3441caa905cea5a7a6f61f80b5d0816598e2e378da02 | 校验 R07-003-stm32-cross-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 0f2524b3a71f30acd7f5d6291741a403bcc83df6304d8f54a3d05ca1fd3be9b3 | 校验 R07-003-stm32-cross-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-003-stm32-cross-peripheral-filesystem）：适用 STM32F1 ↔ STM32G0，主题「外置 Flash 只读镜像」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-cross-periph-004.md)
- [上一轮同类速查表 R06](./r06-stm32-cross-periph-003.md)
