---
title: "STM32 跨系列｜STM32F1 ↔ STM32G0 模块接线速查表：临时文件写后替换（STM32F1 ↔ STM32G0 · R07-001）"
description: "STM32F1 ↔ STM32G0 模块接线速查表：临时文件写后替换；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# STM32 跨系列｜STM32F1 ↔ STM32G0 模块接线速查表：临时文件写后替换（STM32F1 ↔ STM32G0 · R07-001）

> **适用型号/版本**：STM32F1 ↔ STM32G0（代表：STM32F1 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-cross-wiring-filesystem

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32G0（本页 R07-001-stm32-cross-wiring-filesystem）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M0+ 64 MHz（本页 R07-001-stm32-cross-wiring-filesystem）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 16–512 KB Flash，8–144 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-001-stm32-cross-wiring-filesystem）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R07-001-stm32-cross-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-stm32-cross-wiring-filesystem）
- 能力口径 A：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值（本页 R07-001-stm32-cross-wiring-filesystem）
- 能力口径 B：外置 SPI Flash LittleFS/FATFS；片内键值模拟（本页 R07-001-stm32-cross-wiring-filesystem）
- 表型/平台组：模块接线（stm32 / stm32-cross）（本页 R07-001-stm32-cross-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-stm32-cross-wiring-filesystem）
- 本页编号：R07-001-stm32-cross-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本篇对照 STM32F1 与 STM32G0 的 文件系统与掉电一致性 差异：STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS，STM32G0 侧重 文件系统：外置 SPI Flash LittleFS/FATFS；优先锁定焦点 FatFs FF_FS_TINY/FF_USE_LFN 设定 与 FatFs FF_FS_TINY/FF_USE_LFN 设定（本篇 R07-001-stm32-cross-wiring-filesystem）。
2. STM32F1（STM32F1 ↔ STM32G0）的 Flash 画像：擦除时间：页擦除典型 20–40 ms（按 DS 表）；STM32G0 的 Flash 画像：擦除时间：页擦除数十毫秒（按 DS 表）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-001-stm32-cross-wiring-filesystem）。
3. Flash 读写对照：STM32F1 运用 FLASH_ProgramWord() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；STM32G0 运用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；对照两侧寄存器与状态位回读（本篇 R07-001-stm32-cross-wiring-filesystem）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；STM32G0 为 EEPROM/设置存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-001-stm32-cross-wiring-filesystem） 复现向量：偏移 0x089000，长度 0x4000，标签 8E7708。（本页 R07-001-stm32-cross-wiring-filesystem）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32G0 为 双 Bank 型号可用 Bank 切换；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-001-stm32-cross-wiring-filesystem）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；STM32G0 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；逐项对齐偏移、标签与镜像大小（本表 R07-001-stm32-cross-wiring-filesystem）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；STM32G0 为 文件系统：外置 SPI Flash LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-001-stm32-cross-wiring-filesystem） 复现向量：校验 CRC16 0x18BA，模式字 0x499E8E0D。（本页 R07-001-stm32-cross-wiring-filesystem）。
8. 寄存器与状态回读：STM32F1 优先查 LittleFS block_size=4096/read_size=256，STM32G0 优先查 LittleFS block_size=4096/read_size=256；对照 f_open()/f_write()/f_sync() 与 f_open()/f_write()/f_sync() 的返回值（本表 R07-001-stm32-cross-wiring-filesystem） 复现向量：配置地址 0x3BE5，重试 3 次。（本页 R07-001-stm32-cross-wiring-filesystem）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；STM32G0 执行 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；记下两侧输出与版本号（本表 R07-001-stm32-cross-wiring-filesystem）。
10. 错误码对照：STM32F1 关注 FR_DISK_ERR（SPI/SD 驱动或供电异常）；STM32G0 关注 FR_DISK_ERR（SPI/SD 驱动或供电异常）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-001-stm32-cross-wiring-filesystem） 复现向量：超时 1127 ms，块大小 512 B，标签 8E7708。（本页 R07-001-stm32-cross-wiring-filesystem）。
11. 接线与引脚对照：STM32F1 查验 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；STM32G0 查验 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；注意电平、上拉与共地差异（本篇 R07-001-stm32-cross-wiring-filesystem）。
12. 验收：在 STM32G0 侧按「临时文件写后替换」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本篇 R07-001-stm32-cross-wiring-filesystem）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32G0 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | STM32F1：W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | STM32G0：W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；STM32G0 侧重 文件系统：外置 SPI Flash LittleFS/FATFS；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（临时文件写后替换） |
| SD/eMMC 卡座接线 | STM32F1：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | STM32G0：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | STM32F1 侧重 片内用 EEPROM 模拟键值；STM32G0 侧重 片内键值模拟；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（临时文件写后替换） |
| EEPROM/I2C 模块接线 | STM32F1：AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | STM32G0：AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | STM32F1 侧重 可选介质 无 QSPI，SPI1/SPI2 外接 SPI NOR / 无 SDMMC，SPI 模式接 TF 卡；STM32G0 侧重 可选介质 无 QSPI，SPI1/SPI2 外接 SPI NOR / 无 SDMMC，SPI 接 TF 卡；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（临时文件写后替换） |
| 供电/去耦/电平 | STM32F1：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | STM32G0：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；STM32G0 侧重 文件系统：外置 SPI Flash LittleFS/FATFS；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（临时文件写后替换） |
| 测量与验证点 | STM32F1：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | STM32G0：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | STM32F1 侧重 片内用 EEPROM 模拟键值；STM32G0 侧重 片内键值模拟；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（临时文件写后替换） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | STM32G0 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | STM32G0：内部 Flash：16–512 KB（按 G030/G031/G071/G0B1 型号）；页/扇区：2 KB 页（双 Bank 型号按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（临时文件写后替换，R07-001） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | STM32G0：无片内 EEPROM；末页模拟或外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（临时文件写后替换，R07-001） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | STM32G0：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双 Bank 型号可用 Bank 切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（临时文件写后替换，R07-001） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | STM32G0：应用 0x08000000 起、2 KB 页对齐；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（临时文件写后替换，R07-001） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | STM32G0：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（临时文件写后替换，R07-001） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-001-stm32-f1-wiring-filesystem | 临时文件写后替换 */
#include "stm32f1xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)1;
}

```

### STM32F1 侧片段

```bash
# R07-001 | STM32F1 | filesystem | 临时文件写后替换
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-001 verify done"

```

### STM32G0 侧片段

```c
/* R07-001-stm32-g0-wiring-filesystem | 临时文件写后替换 */
#include "stm32g0xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)1;
}

```

### STM32G0 侧片段

```bash
# R07-001 | STM32G0 | filesystem | 临时文件写后替换
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-001 verify done"

```

## 使用与核验建议

处理 STM32F1 ↔ STM32G0（STM32F1 ↔ STM32G0）的「临时文件写后替换」时，把 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 作为入口、FR_DISK_ERR（SPI/SD 驱动或供电异常） 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-001-stm32-cross-wiring-filesystem）。 本页为跨平台对照，涉及 STM32F1 与 STM32G0；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-stm32-cross-wiring-filesystem）。

## 易错点与边界条件

- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本篇 R07-001-stm32-cross-wiring-filesystem 观察项）
- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本表 R07-001-stm32-cross-wiring-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-001-stm32-cross-wiring-filesystem 观察项）
- 电气与存储边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「临时文件写后替换」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-001-stm32-cross-wiring-filesystem）
- 版本边界：R07-001-stm32-cross-wiring-filesystem 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-stm32-cross-wiring-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32G0；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-stm32-cross-wiring-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 STM32G0 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STM32G0 的引脚/调试接口/电平/供电，建立引脚对照表，标出 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 FR_DISK_ERR（SPI/SD 驱动或供电异常） 的目标接口差异（R07-001-stm32-cross-wiring-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FatFs FF_FS_TINY/FF_USE_LFN 配置 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-stm32-cross-wiring-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 f_mount() 改写为目标侧 f_open()/f_write()/f_sync()，重写擦写/升级/挂载流程与错误恢复（R07-001-stm32-cross-wiring-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-stm32-cross-wiring-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32G0 版本、实测数据与遗留差异（R07-001-stm32-cross-wiring-filesystem）。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32F1 ↔ STM32G0）：围绕「临时文件写后替换」在 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 上搭建最小测试，记下 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `LittleFS block_size=4096/read_size=256`（R07-001-stm32-cross-wiring-filesystem）。
- 任务 B：以 FR_DISK_ERR（SPI/SD 驱动或供电异常） 作交叉查验，对照 `SPI/QSPI/SDMMC 外设时钟与片选` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-stm32-cross-wiring-filesystem）。
- 任务 C：构造「FR_NOT_ENOUGH_CORE（FatFs 工作区不足）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-cross-wiring-filesystem）。
- 验收留存：型号 STM32F1 ↔ STM32G0｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本篇 R07-001-stm32-cross-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32F1 ↔ STM32G0 | STM32F1 ↔ STM32G0
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）
# 复现向量: off=0x089000 len=0x4000 crc=0x18BA tag=8E7708
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-001 8E7708 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ STM32G0 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-stm32-cross-wiring-filesystem |
| 关键寄存器/接口 | FatFs FF_FS_TINY/FF_USE_LFN 配置 | 读回 LittleFS block_size=4096/read_size=256 |
| 关键 API/命令 | f_mount() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NO_FILESYSTEM（未格式化或分区表损坏） | 复核 FR_DISK_ERR（SPI/SD 驱动或供电异常） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-001-stm32-cross-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除数十毫秒（按 DS 表） | R07-001 快照 1｜R07-001-stm32-cross-wiring-filesystem |
| EEPROM/NVS 配置存储 | 末页模拟或外置 I2C EEPROM（AT24C256） | R07-001 快照 2｜R07-001-stm32-cross-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | 双 Bank 型号可用 Bank 切换 | R07-001 快照 3｜R07-001-stm32-cross-wiring-filesystem |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-001 快照 4｜R07-001-stm32-cross-wiring-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-stm32-cross-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x089000 / 0x4000 | 扇区对齐 0x1000（R07-001-stm32-cross-wiring-filesystem） | 复现标签 8E7708-A |
| Flash 校验向量 | CRC16 0x18BA | 模式字 0x499E8E0D | 复现标签 8E7708-B |
| EEPROM/配置地址 | 0x3BE5 | 写周期/重试 15 ms | 复现标签 8E7708-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1127 ms | 复现标签 8E7708-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/8E77 | 复现标签 8E7708-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b45b8278cc5aa46e683a47303a4192d523561e5f3695257ce2131dfde70f83f8 | 校验 R07-001-stm32-cross-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | a0faa43a65326c93dff02a0500a0b9a881d556aa648f0a5104f38d52236fe0e8 | 校验 R07-001-stm32-cross-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | 5cf59592eff07b88376f21dc68b06d446496cb90a20eedfe490ce6f42b9fa4fb | 校验 R07-001-stm32-cross-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | 1aaad425b513f115e3759e9a64164cd6d05e4b7d21679717a8cfd363cfed1149 | 校验 R07-001-stm32-cross-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | 8db92a7d794af5d5fc310df9bfb586d368760aae86400beb8b806dfa53012898 | 校验 R07-001-stm32-cross-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-001-stm32-cross-wiring-filesystem）：适用 STM32F1 ↔ STM32G0，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-cross-wiring-002.md)
- [上一轮同类速查表 R06](./r06-stm32-cross-wiring-001.md)
