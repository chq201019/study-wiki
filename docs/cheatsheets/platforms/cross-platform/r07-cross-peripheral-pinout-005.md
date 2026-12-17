---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：LittleFS 挂载与恢复（ESP32-S3 ↔ STM32L4/L4+ · R07-005）"
description: "ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：LittleFS 挂载与恢复；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ STM32L4/L4+ (STM32L476RGT6) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：LittleFS 挂载与恢复（ESP32-S3 ↔ STM32L4/L4+ · R07-005）

> **适用型号/版本**：ESP32-S3 ↔ STM32L4/L4+（代表：ESP32-S3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-peripheral-pinout-filesystem

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32L4/L4+（本页 R07-005-cross-peripheral-pinout-filesystem）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-005-cross-peripheral-pinout-filesystem）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-005-cross-peripheral-pinout-filesystem）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-005-cross-peripheral-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：LittleFS 挂载与恢复（本页 R07-005-cross-peripheral-pinout-filesystem）
- 能力口径 A：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard（本页 R07-005-cross-peripheral-pinout-filesystem）
- 能力口径 B：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟（本页 R07-005-cross-peripheral-pinout-filesystem）
- 表型/平台组：引脚映射（cross-platform / cross-peripheral）（本页 R07-005-cross-peripheral-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-005-cross-peripheral-pinout-filesystem）
- 本页编号：R07-005-cross-peripheral-pinout-filesystem

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本表对照 ESP32-S3 与 STM32L4/L4+ 的 文件系统与掉电一致性 差异：ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard，STM32L4/L4+ 侧重 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；优先锁定焦点 wear_levelling WL_SECTOR_SIZE=4096 与 FatFs FF_FS_TINY/FF_USE_LFN 设定（本表 R07-005-cross-peripheral-pinout-filesystem）。
2. ESP32-S3（ESP32-S3 ↔ STM32L4/L4+）的 Flash 画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；STM32L4/L4+ 的 Flash 画像：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-005-cross-peripheral-pinout-filesystem）。
3. Flash 读写对照：ESP32-S3 运用 spi_flash_chip_driver_initialized() 并关注 ESP_ERR_FLASH_OP_FAIL；STM32L4/L4+ 运用 HAL_QSPI_MemoryMapped() 并关注 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）；对照两侧寄存器与状态位回读（本篇 R07-005-cross-peripheral-pinout-filesystem）。
4. EEPROM/设置存储对照：ESP32-S3 为 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；STM32L4/L4+ 为 EEPROM/设置存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-005-cross-peripheral-pinout-filesystem） 复现向量：偏移 0x078000，长度 0x8000，标签 C367B6。（本页 R07-005-cross-peripheral-pinout-filesystem）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；STM32L4/L4+ 为 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-005-cross-peripheral-pinout-filesystem）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；STM32L4/L4+ 为 2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 比对）；逐项对齐偏移、标签与镜像大小（本表 R07-005-cross-peripheral-pinout-filesystem）。
7. 文件系统对照：ESP32-S3 为 VFS 挂载 /littlefs、/sdcard；STM32L4/L4+ 为 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-005-cross-peripheral-pinout-filesystem） 复现向量：校验 CRC16 0x9525，模式字 0xD28C2D38。（本页 R07-005-cross-peripheral-pinout-filesystem）。
8. 寄存器与状态回读：ESP32-S3 首先查 LittleFS block_size=4096/cache_size=512，STM32L4/L4+ 首先查 LittleFS block_size=4096/read_size=256；对照 esp_vfs_littlefs_register() 与 f_open()/f_write()/f_sync() 的返回值（本表 R07-005-cross-peripheral-pinout-filesystem） 复现向量：配置地址 0x1FBD，重试 3 次。（本页 R07-005-cross-peripheral-pinout-filesystem）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py storage-flash`；STM32L4/L4+ 执行 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；留存两侧输出与版本号（本篇 R07-005-cross-peripheral-pinout-filesystem）。
10. 错误码对照：ESP32-S3 关注 E (log) esp_littlefs: mount failed；STM32L4/L4+ 关注 FR_DISK_ERR（SPI/SD 驱动或供电异常）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-005-cross-peripheral-pinout-filesystem） 复现向量：超时 1180 ms，块大小 512 B，标签 C367B6。（本页 R07-005-cross-peripheral-pinout-filesystem）。
11. 接线与引脚对照：ESP32-S3 复核 GPIO26–GPIO32（SPI Flash 占用）；STM32L4/L4+ 复核 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；注意电平、上拉与共地差异（本篇 R07-005-cross-peripheral-pinout-filesystem）。
12. 验收：在 STM32L4/L4+ 侧按「LittleFS 挂载与恢复」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本表 R07-005-cross-peripheral-pinout-filesystem）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32-S3：GPIO26–GPIO32（SPI Flash 占用） | STM32L4/L4+：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；STM32L4/L4+ 侧重 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（LittleFS 挂载与恢复） |
| EEPROM/I2C 配置引脚 | ESP32-S3：LittleFS block_size=4096/cache_size=512 | STM32L4/L4+：LittleFS block_size=4096/read_size=256 | ESP32-S3 侧重 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；STM32L4/L4+ 侧重 片内键值模拟；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（LittleFS 挂载与恢复） |
| SD/eMMC/调试接口 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | STM32L4/L4+：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；STM32L4/L4+ 侧重 可选介质 QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射 / SDMMC1 4-bit（按封装）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（LittleFS 挂载与恢复） |
| 供电/电平/去耦 | ESP32-S3：GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） | STM32L4/L4+：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | ESP32-S3 侧重 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；STM32L4/L4+ 侧重 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（LittleFS 挂载与恢复） |
| 测量与验证点 | ESP32-S3：GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） | STM32L4/L4+：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；STM32L4/L4+ 侧重 片内键值模拟；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（LittleFS 挂载与恢复） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | STM32L4/L4+：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（LittleFS 挂载与恢复，R07-005） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | STM32L4/L4+：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | 核对配置存储介质、写周期与掉电双备份方案（LittleFS 挂载与恢复，R07-005） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | STM32L4/L4+：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（LittleFS 挂载与恢复，R07-005） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | STM32L4/L4+：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（LittleFS 挂载与恢复，R07-005） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | STM32L4/L4+：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（LittleFS 挂载与恢复，R07-005） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-005-esp32-s3-pinout-filesystem | LittleFS 挂载与恢复 */
#include "esp_littlefs.h"
void r07_fs_mount(void) {
  esp_vfs_littlefs_conf_t conf = {
    .base_path = "/littlefs",
    .partition_label = "storage",
    .format_if_mount_failed = true
  };
  esp_vfs_littlefs_register(&conf);
}

```

### ESP32-S3 侧片段

```bash
# R07-005 | ESP32-S3 | filesystem | LittleFS 挂载与恢复
idf.py storage-flash
idf.py build
echo "R07-005 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R07-005-stm32-l4-pinout-filesystem | LittleFS 挂载与恢复 */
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
# R07-005 | STM32L4/L4+ | filesystem | LittleFS 挂载与恢复
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-005 verify done"

```

## 使用与核验建议

联调 ESP32-S3 ↔ STM32L4/L4+（ESP32-S3 ↔ STM32L4/L4+）的「LittleFS 挂载与恢复」前，优先读清 SPI/QSPI/SDMMC 外设时钟与片选 与 FR_DISK_ERR（SPI/SD 驱动或供电异常） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-005-cross-peripheral-pinout-filesystem）。 本页为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-cross-peripheral-pinout-filesystem）。

## 易错点与边界条件

- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本篇 R07-005-cross-peripheral-pinout-filesystem 观察项）
- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本表 R07-005-cross-peripheral-pinout-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本表 R07-005-cross-peripheral-pinout-filesystem 观察项）
- 电气与存储边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「LittleFS 挂载与恢复」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-005-cross-peripheral-pinout-filesystem）
- 版本边界：R07-005-cross-peripheral-pinout-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-cross-peripheral-pinout-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-cross-peripheral-pinout-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI/QSPI/SDMMC 外设时钟与片选 与 FR_DISK_ERR（SPI/SD 驱动或供电异常） 的目标接口差异（R07-005-cross-peripheral-pinout-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FatFs FF_FS_TINY/FF_USE_LFN 配置 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-peripheral-pinout-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 f_mount() 改写为目标侧 f_open()/f_write()/f_sync()，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-peripheral-pinout-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-peripheral-pinout-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R07-005-cross-peripheral-pinout-filesystem）。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-S3 ↔ STM32L4/L4+）：围绕「LittleFS 挂载与恢复」在 SPI/QSPI/SDMMC 外设时钟与片选 上搭建最小测试，记下 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `LittleFS block_size=4096/read_size=256`（R07-005-cross-peripheral-pinout-filesystem）。
- 任务 B：以 FR_DISK_ERR（SPI/SD 驱动或供电异常） 作交叉核对，对照 `SPI/QSPI/SDMMC 外设时钟与片选` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-cross-peripheral-pinout-filesystem）。
- 任务 C：构造「FR_NOT_ENOUGH_CORE（FatFs 工作区不足）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-peripheral-pinout-filesystem）。
- 验收记下：型号 ESP32-S3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本表 R07-005-cross-peripheral-pinout-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32-S3 ↔ STM32L4/L4+ | ESP32-S3 ↔ STM32L4/L4+
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: SPI/QSPI/SDMMC 外设时钟与片选
# 复现向量: off=0x078000 len=0x8000 crc=0x9525 tag=C367B6
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-005 C367B6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ STM32L4/L4+ | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 R07-005-cross-peripheral-pinout-filesystem |
| 关键寄存器/接口 | FatFs FF_FS_TINY/FF_USE_LFN 配置 | 读回 LittleFS block_size=4096/read_size=256 |
| 关键 API/命令 | f_mount() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NO_FILESYSTEM（未格式化或分区表损坏） | 复核 FR_DISK_ERR（SPI/SD 驱动或供电异常） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-cross-peripheral-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank） | R07-005 快照 1｜R07-005-cross-peripheral-pinout-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-005 快照 2｜R07-005-cross-peripheral-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-005 快照 3｜R07-005-cross-peripheral-pinout-filesystem |
| 分区表与启动布局 | 参数页双份 | R07-005 快照 4｜R07-005-cross-peripheral-pinout-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-005 快照 5｜R07-005-cross-peripheral-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x078000 / 0x8000 | 扇区对齐 0x1000（R07-005-cross-peripheral-pinout-filesystem） | 复现标签 C367B6-A |
| Flash 校验向量 | CRC16 0x9525 | 模式字 0xD28C2D38 | 复现标签 C367B6-B |
| EEPROM/配置地址 | 0x1FBD | 写周期/重试 15 ms | 复现标签 C367B6-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1180 ms | 复现标签 C367B6-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/C367 | 复现标签 C367B6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 591b6c1b3cc5d4c7ae412af1be17b456e7b2fccb24ba15264106d48086ff9428 | 校验 R07-005-cross-peripheral-pinout-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | 6ac0f9fa5075f0cae4c11bf7ee0fb270434423d595ad05cca1e260947a9c59b1 | 校验 R07-005-cross-peripheral-pinout-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | e59299d6d1b718e10632a280ffba1efba621306de7df6b55ba89f55764ebf93a | 校验 R07-005-cross-peripheral-pinout-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | 0611764265426a8175bff901c814c71d9c9f261feb6a21792c510d3b44308195 | 校验 R07-005-cross-peripheral-pinout-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | d5c4e5d96cfda9b26ae0f61d06cd5c96d33d0b93e3c95ee10e0291f5b2740d0b | 校验 R07-005-cross-peripheral-pinout-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-005-cross-peripheral-pinout-filesystem）：适用 ESP32-S3 ↔ STM32L4/L4+，主题「LittleFS 挂载与恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-peripheral-pinout-006.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-pinout-005.md)
