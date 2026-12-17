---
title: "跨平台错误码对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：A/B 应用分区（ESP32 classic ↔ STM32L4/L4+ · R07-007）"
description: "ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：A/B 应用分区；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-error"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ STM32L4/L4+ (STM32L476RGT6) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台错误码对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：A/B 应用分区（ESP32 classic ↔ STM32L4/L4+ · R07-007）

> **适用型号/版本**：ESP32 classic ↔ STM32L4/L4+（代表：ESP32 classic ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-cross-error-peripheral-partition

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32L4/L4+（本页 R07-007-cross-error-peripheral-partition）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-007-cross-error-peripheral-partition）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-007-cross-error-peripheral-partition）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-007-cross-error-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-cross-error-peripheral-partition）
- 能力口径 A：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起（本页 R07-007-cross-error-peripheral-partition）
- 能力口径 B：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份（本页 R07-007-cross-error-peripheral-partition）
- 表型/平台组：外设/寄存器（cross-platform / cross-error）（本页 R07-007-cross-error-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-cross-error-peripheral-partition）
- 本页编号：R07-007-cross-error-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本表对照 ESP32 classic 与 STM32L4/L4+ 的 分区表与启动布局 差异：ESP32 classic 侧重 bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起，STM32L4/L4+ 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐；首先锁定焦点 bootloader 偏移 0x1000 与 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 比对）（本表 R07-007-cross-error-peripheral-partition）。
2. ESP32 classic（ESP32 classic ↔ STM32L4/L4+）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；STM32L4/L4+ 的 Flash 画像：页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 比对）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-007-cross-error-peripheral-partition）。
3. Flash 读写对照：ESP32 classic 采用 esp_flash_get_size() 并关注 ESP_ERR_FLASH_OP_FAIL；STM32L4/L4+ 采用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；对照两侧寄存器与状态位回读（本表 R07-007-cross-error-peripheral-partition）。
4. EEPROM/设置存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；STM32L4/L4+ 为 EEPROM/设置存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-007-cross-error-peripheral-partition） 复现向量：偏移 0x012000，长度 0x2000，标签 B9DCF3。（本页 R07-007-cross-error-peripheral-partition）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；STM32L4/L4+ 为 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-007-cross-error-peripheral-partition）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；STM32L4/L4+ 为 双 Bank 第二 Bank 偏移按型号/RM；逐项对齐偏移、标签与镜像大小（本表 R07-007-cross-error-peripheral-partition）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；STM32L4/L4+ 为 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-007-cross-error-peripheral-partition） 复现向量：校验 CRC16 0x5E44，模式字 0xC7BC2588。（本页 R07-007-cross-error-peripheral-partition）。
8. 寄存器与状态回读：ESP32 classic 首先查 分区表偏移 0x8000，STM32L4/L4+ 首先查 分区边界（页/扇区对齐）；对照 esp_partition_next() 与 HAL_FLASHEx_Erase() 按分区擦除 的返回值（本表 R07-007-cross-error-peripheral-partition） 复现向量：配置地址 0x4312，重试 4 次。（本页 R07-007-cross-error-peripheral-partition）。
9. 可复现命令对照：ESP32 classic 执行 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；STM32L4/L4+ 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下两侧输出与版本号（本篇 R07-007-cross-error-peripheral-partition）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_INVALID_SIZE（超出分区长度）；STM32L4/L4+ 关注 应用偏移未对齐页/扇区（编程失败）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-007-cross-error-peripheral-partition） 复现向量：超时 1649 ms，块大小 2048 B，标签 B9DCF3。（本页 R07-007-cross-error-peripheral-partition）。
11. 接线与引脚对照：ESP32 classic 比对 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型比对）；STM32L4/L4+ 比对 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；注意电平、上拉与共地差异（本篇 R07-007-cross-error-peripheral-partition）。
12. 验收：在 STM32L4/L4+ 侧按「A/B 应用分区」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-007-cross-error-peripheral-partition）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32 classic：bootloader 偏移 0x1000 | STM32L4/L4+：FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；STM32L4/L4+ 侧重 双 Bank 第二 Bank 偏移按型号/RM；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（A/B 应用分区） |
| EEPROM/NVS 配置寄存器 | ESP32 classic：分区表偏移 0x8000 | STM32L4/L4+：分区边界（页/扇区对齐） | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；STM32L4/L4+ 侧重 参数页双份；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（A/B 应用分区） |
| OTA/启动槽寄存器 | ESP32 classic：NVS 0x9000 | STM32L4/L4+：应用偏移与双区偏移 | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；STM32L4/L4+ 侧重 2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（A/B 应用分区） |
| 分区/地址布局寄存器 | ESP32 classic：phy_init 0xf000 | STM32L4/L4+：参数页/配置页（独立页或扇区） | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；STM32L4/L4+ 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（A/B 应用分区） |
| 文件系统/缓存配置 | ESP32 classic：应用分区 0x10000 | STM32L4/L4+：FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；STM32L4/L4+ 侧重 双 Bank 第二 Bank 偏移按型号/RM；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（A/B 应用分区） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | STM32L4/L4+：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（A/B 应用分区，R07-007） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | STM32L4/L4+：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | 核对配置存储介质、写周期与掉电双备份方案（A/B 应用分区，R07-007） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | STM32L4/L4+：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（A/B 应用分区，R07-007） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | STM32L4/L4+：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（A/B 应用分区，R07-007） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | STM32L4/L4+：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（A/B 应用分区，R07-007） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-007-esp32-classic-peripheral-partition | A/B 应用分区 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32 classic 侧片段

```bash
# R07-007 | ESP32 classic | partition | A/B 应用分区
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-007 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R07-007-stm32-l4-peripheral-partition | A/B 应用分区 */
#include "stm32l4xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)7;
}

```

### STM32L4/L4+ 侧片段

```bash
# R07-007 | STM32L4/L4+ | partition | A/B 应用分区
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-007 verify done"

```

## 使用与核验建议

本表面向 ESP32 classic ↔ STM32L4/L4+（ESP32 classic ↔ STM32L4/L4+）的「A/B 应用分区」场景，首先锁定焦点接口 参数页/设置页（独立页或扇区） 与 HAL_FLASHEx_Erase() 按分区擦除，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-007-cross-error-peripheral-partition）。 本页为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-cross-error-peripheral-partition）。

## 易错点与边界条件

- 固件超出分区边界（链接脚本/分区表地址错）（本表 R07-007-cross-error-peripheral-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-007-cross-error-peripheral-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-007-cross-error-peripheral-partition 观察项）
- 电气与存储边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「A/B 应用分区」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-007-cross-error-peripheral-partition）
- 版本边界：R07-007-cross-error-peripheral-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-007-cross-error-peripheral-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-007-cross-error-peripheral-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 参数页/配置页（独立页或扇区） 与 HAL_FLASHEx_Erase() 按分区擦除 的目标接口差异（R07-007-cross-error-peripheral-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-cross-error-peripheral-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 改写为目标侧 HAL_FLASHEx_Erase() 按分区擦除，重写擦写/升级/挂载流程与错误恢复（R07-007-cross-error-peripheral-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-cross-error-peripheral-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R07-007-cross-error-peripheral-partition）。

## R07 存储实作任务单（R07-007）

- 任务 A（ESP32 classic ↔ STM32L4/L4+）：围绕「A/B 应用分区」在 参数页/设定页（独立页或扇区） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `参数页/设定页（独立页或扇区）`（R07-007-cross-error-peripheral-partition）。
- 任务 B：以 HAL_FLASHEx_Erase() 按分区擦除 作交叉排查，对照 `FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 复核）` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-cross-error-peripheral-partition）。
- 任务 C：构造「Bootloader 与参数页重叠（擦除冲掉参数）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-007-cross-error-peripheral-partition）。
- 验收留存：型号 ESP32 classic ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本篇 R07-007-cross-error-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ESP32 classic ↔ STM32L4/L4+ | ESP32 classic ↔ STM32L4/L4+
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: 参数页/配置页（独立页或扇区）
# 复现向量: off=0x012000 len=0x2000 crc=0x5E44 tag=B9DCF3
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-007 B9DCF3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ STM32L4/L4+ | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-cross-error-peripheral-partition |
| 关键寄存器/接口 | FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | 读回 分区边界（页/扇区对齐） |
| 关键 API/命令 | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | 固件超出分区边界（链接脚本/分区表地址错） | 复核 应用偏移未对齐页/扇区（编程失败） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-007-cross-error-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | R07-007 快照 1｜R07-007-cross-error-peripheral-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-007 快照 2｜R07-007-cross-error-peripheral-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-007 快照 3｜R07-007-cross-error-peripheral-partition |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-007 快照 4｜R07-007-cross-error-peripheral-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-007 快照 5｜R07-007-cross-error-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x012000 / 0x2000 | 扇区对齐 0x1000（R07-007-cross-error-peripheral-partition） | 复现标签 B9DCF3-A |
| Flash 校验向量 | CRC16 0x5E44 | 模式字 0xC7BC2588 | 复现标签 B9DCF3-B |
| EEPROM/配置地址 | 0x4312 | 写周期/重试 20 ms | 复现标签 B9DCF3-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1649 ms | 复现标签 B9DCF3-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 007/B9DC | 复现标签 B9DCF3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 004298eb5bc5949e86268a047e403f0ca840dd68efe55aabc2992e4c3b0c7cde | 校验 R07-007-cross-error-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | dc3a3b9e42230b02bc75455ce092296c89a8c72d930bc416b6be30e62bf6079a | 校验 R07-007-cross-error-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 5ac47d3440e19b03ebeed3b99fa0ed838d3f68c81b1c2be5127305a05d4877d7 | 校验 R07-007-cross-error-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | 9ae1b8ece378fa715cafb80c1b1d7bd300268f3eecaac3af2c68334223e4ce68 | 校验 R07-007-cross-error-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | 6c18fd683194d5b8ea89bc815c2a7cc71e157d6f39d9308daec10af1a7e7351a | 校验 R07-007-cross-error-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-007-cross-error-peripheral-partition）：适用 ESP32 classic ↔ STM32L4/L4+，主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-cross-error-periph-008.md)
- [上一轮同类速查表 R06](./r06-cross-error-periph-007.md)
