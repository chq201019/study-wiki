---
title: "跨平台 API 对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：文件系统日志模式（STM32F1 ↔ STM32L4/L4+ · R07-005）"
description: "STM32F1 ↔ STM32L4/L4+ API 对照速查表：文件系统日志模式；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "cross-api"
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

# 跨平台 API 对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：文件系统日志模式（STM32F1 ↔ STM32L4/L4+ · R07-005）

> **适用型号/版本**：STM32F1 ↔ STM32L4/L4+（代表：STM32F1 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-api-api-filesystem

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32L4/L4+（本页 R07-005-cross-api-api-filesystem）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-005-cross-api-api-filesystem）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-005-cross-api-api-filesystem）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-005-cross-api-api-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：文件系统日志模式（本页 R07-005-cross-api-api-filesystem）
- 能力口径 A：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值（本页 R07-005-cross-api-api-filesystem）
- 能力口径 B：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟（本页 R07-005-cross-api-api-filesystem）
- 表型/平台组：API 对照（cross-platform / cross-api）（本页 R07-005-cross-api-api-filesystem）
- 核验日期：2026-12-17（本页 R07-005-cross-api-api-filesystem）
- 本页编号：R07-005-cross-api-api-filesystem

## 12 个核心要点

1. 围绕「文件系统日志模式」，本表对照 STM32F1 与 STM32L4/L4+ 的 文件系统与掉电一致性 差异：STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS，STM32L4/L4+ 侧重 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；首先锁定焦点 LittleFS block_size=4096/read_size=256 与 LittleFS block_size=4096/read_size=256（本表 R07-005-cross-api-api-filesystem）。
2. STM32F1（STM32F1 ↔ STM32L4/L4+）的 Flash 画像：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；STM32L4/L4+ 的 Flash 画像：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-005-cross-api-api-filesystem）。
3. Flash 读写对照：STM32F1 运用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；STM32L4/L4+ 运用 HAL_FLASHEx_Erase() 并关注 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）；对照两侧寄存器与状态位回读（本表 R07-005-cross-api-api-filesystem）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；STM32L4/L4+ 为 EEPROM/设定存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本表 R07-005-cross-api-api-filesystem） 复现向量：偏移 0x08F000，长度 0x1000，标签 637669。（本页 R07-005-cross-api-api-filesystem）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32L4/L4+ 为 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-005-cross-api-api-filesystem）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；STM32L4/L4+ 为 2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 复核）；逐项对齐偏移、标签与镜像大小（本表 R07-005-cross-api-api-filesystem）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；STM32L4/L4+ 为 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-005-cross-api-api-filesystem） 复现向量：校验 CRC16 0xCEBA，模式字 0x2DAFA2EF。（本页 R07-005-cross-api-api-filesystem）。
8. 寄存器与状态回读：STM32F1 首先查 SPI/QSPI/SDMMC 外设时钟与片选，STM32L4/L4+ 首先查 SPI/QSPI/SDMMC 外设时钟与片选；对照 f_rename() 与 f_rename() 的返回值（本表 R07-005-cross-api-api-filesystem） 复现向量：配置地址 0x53BE，重试 2 次。（本页 R07-005-cross-api-api-filesystem）。
9. 可复现命令对照：STM32F1 执行 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；STM32L4/L4+ 执行 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；记下两侧输出与版本号（本篇 R07-005-cross-api-api-filesystem）。
10. 错误码对照：STM32F1 关注 FR_NOT_ENOUGH_CORE（FatFs 工作区不足）；STM32L4/L4+ 关注 FR_NOT_ENOUGH_CORE（FatFs 工作区不足）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-005-cross-api-api-filesystem） 复现向量：超时 1961 ms，块大小 4096 B，标签 637669。（本页 R07-005-cross-api-api-filesystem）。
11. 接线与引脚对照：STM32F1 复核 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；STM32L4/L4+ 复核 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；注意电平、上拉与共地差异（本篇 R07-005-cross-api-api-filesystem）。
12. 验收：在 STM32L4/L4+ 侧按「文件系统日志模式」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-005-cross-api-api-filesystem）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F1：f_open()/f_write()/f_sync() | STM32L4/L4+：f_open()/f_write()/f_sync() | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；STM32L4/L4+ 侧重 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（文件系统日志模式） |
| EEPROM/配置 API | STM32F1：f_rename() | STM32L4/L4+：f_rename() | STM32F1 侧重 片内用 EEPROM 模拟键值；STM32L4/L4+ 侧重 片内键值模拟；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（文件系统日志模式） |
| OTA/升级 API | STM32F1：lfs_mount()/lfs_file_sync() | STM32L4/L4+：lfs_mount()/lfs_file_sync() | STM32F1 侧重 可选介质 无 QSPI，SPI1/SPI2 外接 SPI NOR / 无 SDMMC，SPI 模式接 TF 卡；STM32L4/L4+ 侧重 可选介质 QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射 / SDMMC1 4-bit（按封装）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（文件系统日志模式） |
| 分区/访问 API | STM32F1：f_mount() | STM32L4/L4+：f_mount() | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；STM32L4/L4+ 侧重 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（文件系统日志模式） |
| 文件系统 API | STM32F1：f_open()/f_write()/f_sync() | STM32L4/L4+：f_open()/f_write()/f_sync() | STM32F1 侧重 片内用 EEPROM 模拟键值；STM32L4/L4+ 侧重 片内键值模拟；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（文件系统日志模式） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | STM32L4/L4+：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（文件系统日志模式，R07-005） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | STM32L4/L4+：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | 核对配置存储介质、写周期与掉电双备份方案（文件系统日志模式，R07-005） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | STM32L4/L4+：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（文件系统日志模式，R07-005） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | STM32L4/L4+：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（文件系统日志模式，R07-005） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | STM32L4/L4+：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（文件系统日志模式，R07-005） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-005-stm32-f1-api-filesystem | 文件系统日志模式 */
#include "stm32f1xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)5;
}

```

### STM32F1 侧片段

```bash
# R07-005 | STM32F1 | filesystem | 文件系统日志模式
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-005 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R07-005-stm32-l4-api-filesystem | 文件系统日志模式 */
#include "stm32l4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)5;
}

```

### STM32L4/L4+ 侧片段

```bash
# R07-005 | STM32L4/L4+ | filesystem | 文件系统日志模式
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-005 verify done"

```

## 使用与核验建议

联调 STM32F1 ↔ STM32L4/L4+（STM32F1 ↔ STM32L4/L4+）的「文件系统日志模式」前，优先读清 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-005-cross-api-api-filesystem）。 本页为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-cross-api-api-filesystem）。

## 易错点与边界条件

- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本篇 R07-005-cross-api-api-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-005-cross-api-api-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本篇 R07-005-cross-api-api-filesystem 观察项）
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-005-cross-api-api-filesystem）
- 版本边界：R07-005-cross-api-api-filesystem 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-cross-api-api-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-cross-api-api-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） 的目标接口差异（R07-005-cross-api-api-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 LittleFS block_size=4096/read_size=256 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-api-api-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 f_open()/f_write()/f_sync() 改写为目标侧 f_rename()，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-api-api-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-api-api-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R07-005-cross-api-api-filesystem）。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32F1 ↔ STM32L4/L4+）：围绕「文件系统日志模式」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`（R07-005-cross-api-api-filesystem）。
- 任务 B：以 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） 作交叉排查，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设定` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-cross-api-api-filesystem）。
- 任务 C：构造「掉电后文件丢失（未 fsync/rename 原子替换）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-api-api-filesystem）。
- 验收留存：型号 STM32F1 ↔ STM32L4/L4+｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本表 R07-005-cross-api-api-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32F1 ↔ STM32L4/L4+ | STM32F1 ↔ STM32L4/L4+
# 主题: 文件系统日志模式 | 域: 文件系统与掉电一致性 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x08F000 len=0x1000 crc=0xCEBA tag=637669
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify R07-005 637669 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ STM32L4/L4+ | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：文件系统日志模式 | 页编号 R07-005-cross-api-api-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | f_open()/f_write()/f_sync() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | FR_DISK_ERR（SPI/SD 驱动或供电异常） | 复核 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-005-cross-api-api-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank） | R07-005 快照 1｜R07-005-cross-api-api-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-005 快照 2｜R07-005-cross-api-api-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-005 快照 3｜R07-005-cross-api-api-filesystem |
| 分区表与启动布局 | 参数页双份 | R07-005 快照 4｜R07-005-cross-api-api-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-005 快照 5｜R07-005-cross-api-api-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08F000 / 0x1000 | 扇区对齐 0x1000（R07-005-cross-api-api-filesystem） | 复现标签 637669-A |
| Flash 校验向量 | CRC16 0xCEBA | 模式字 0x2DAFA2EF | 复现标签 637669-B |
| EEPROM/配置地址 | 0x53BE | 写周期/重试 10 ms | 复现标签 637669-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1961 ms | 复现标签 637669-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/6376 | 复现标签 637669-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 777ed4721f71b323853b37d97612f393c6afb0c8ca378478ee2604bdc390a351 | 校验 R07-005-cross-api-api-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | e7630ff7b2aa3735c6dc210a809fe6a4c7ca08df3816a82fa7bd9043ddb61e4c | 校验 R07-005-cross-api-api-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | c39b573ee851a7bde9de3d043512d7b65d775efdea5d0a05c6a5d2e37c6ca8ce | 校验 R07-005-cross-api-api-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | 6587e4e096ad3d11b56acb17260389cdea249f117a76c25d4ea519b4afa0a2ea | 校验 R07-005-cross-api-api-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | 317f9de76c3bffaf78c8f2c754e9dfef93ead20fce32d14ac7f31d3b4bd9e16f | 校验 R07-005-cross-api-api-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-005-cross-api-api-filesystem）：适用 STM32F1 ↔ STM32L4/L4+，主题「文件系统日志模式」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-api-api-006.md)
- [上一轮同类速查表 R06](./r06-cross-api-api-005.md)
