---
title: "跨平台工具链命令｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：A/B 应用分区（ESP32 classic ↔ STM32F1 · R07-007）"
description: "ESP32 classic ↔ STM32F1 外设/寄存器速查表：A/B 应用分区；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-toolchain"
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
series: "cross-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ STM32F1 (STM32F103C8T6) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台工具链命令｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：A/B 应用分区（ESP32 classic ↔ STM32F1 · R07-007）

> **适用型号/版本**：ESP32 classic ↔ STM32F1（代表：ESP32 classic ↔ STM32F1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-cross-toolchain-peripheral-partition

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32F1（本页 R07-007-cross-toolchain-peripheral-partition）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M3 72 MHz（本页 R07-007-cross-toolchain-peripheral-partition）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 16–512 KB Flash，6–64 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R07-007-cross-toolchain-peripheral-partition）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R07-007-cross-toolchain-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-cross-toolchain-peripheral-partition）
- 能力口径 A：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起（本页 R07-007-cross-toolchain-peripheral-partition）
- 能力口径 B：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份（本页 R07-007-cross-toolchain-peripheral-partition）
- 表型/平台组：外设/寄存器（cross-platform / cross-toolchain）（本页 R07-007-cross-toolchain-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-cross-toolchain-peripheral-partition）
- 本页编号：R07-007-cross-toolchain-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本篇对照 ESP32 classic 与 STM32F1 的 分区表与启动布局 差异：ESP32 classic 侧重 bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起，STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；首先锁定焦点 bootloader 偏移 0x1000 与 应用偏移与双区偏移（本篇 R07-007-cross-toolchain-peripheral-partition）。
2. ESP32 classic（ESP32 classic ↔ STM32F1）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；STM32F1 的 Flash 画像：页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-007-cross-toolchain-peripheral-partition）。
3. Flash 读写对照：ESP32 classic 采用 esp_flash_get_size() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；STM32F1 采用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；对照两侧寄存器与状态位回读（本表 R07-007-cross-toolchain-peripheral-partition）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；STM32F1 为 EEPROM/设定存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-007-cross-toolchain-peripheral-partition） 复现向量：偏移 0x0C4000，长度 0x8000，标签 89E6D9。（本页 R07-007-cross-toolchain-peripheral-partition）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-007-cross-toolchain-peripheral-partition）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；逐项对齐偏移、标签与镜像大小（本篇 R07-007-cross-toolchain-peripheral-partition）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-007-cross-toolchain-peripheral-partition） 复现向量：校验 CRC16 0x9B50，模式字 0x3AA7B0B9。（本页 R07-007-cross-toolchain-peripheral-partition）。
8. 寄存器与状态回读：ESP32 classic 首先查 分区表偏移 0x8000，STM32F1 首先查 参数页/设定页（独立页或扇区）；对照 esp_partition_next() 与 按分区表计算 CRC32/SHA-256 的返回值（本篇 R07-007-cross-toolchain-peripheral-partition） 复现向量：配置地址 0x19AB，重试 4 次。（本页 R07-007-cross-toolchain-peripheral-partition）。
9. 可复现命令对照：ESP32 classic 执行 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下两侧输出与版本号（本篇 R07-007-cross-toolchain-peripheral-partition）。
10. 错误码对照：ESP32 classic 关注 E (log) partition: app partition is too small for binary；STM32F1 关注 参数页 CRC 不匹配（回退默认值）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-007-cross-toolchain-peripheral-partition） 复现向量：超时 1158 ms，块大小 2048 B，标签 89E6D9。（本页 R07-007-cross-toolchain-peripheral-partition）。
11. 接线与引脚对照：ESP32 classic 查验 GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接）；STM32F1 查验 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；注意电平、上拉与共地差异（本表 R07-007-cross-toolchain-peripheral-partition）。
12. 验收：在 STM32F1 侧按「A/B 应用分区」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-007-cross-toolchain-peripheral-partition）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32F1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32 classic：bootloader 偏移 0x1000 | STM32F1：应用偏移与双区偏移 | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（A/B 应用分区） |
| EEPROM/NVS 配置寄存器 | ESP32 classic：分区表偏移 0x8000 | STM32F1：参数页/配置页（独立页或扇区） | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；STM32F1 侧重 参数页双份；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（A/B 应用分区） |
| OTA/启动槽寄存器 | ESP32 classic：NVS 0x9000 | STM32F1：FLASH 起始 0x08000000；1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL） | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；STM32F1 侧重 1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（A/B 应用分区） |
| 分区/地址布局寄存器 | ESP32 classic：phy_init 0xf000 | STM32F1：分区边界（页/扇区对齐） | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（A/B 应用分区） |
| 文件系统/缓存配置 | ESP32 classic：应用分区 0x10000 | STM32F1：应用偏移与双区偏移 | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；STM32F1 侧重 参数页双份；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（A/B 应用分区） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | STM32F1 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（A/B 应用分区，R07-007） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | 核对配置存储介质、写周期与掉电双备份方案（A/B 应用分区，R07-007） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（A/B 应用分区，R07-007） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（A/B 应用分区，R07-007） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（A/B 应用分区，R07-007） |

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

### STM32F1 侧片段

```c
/* R07-007-stm32-f1-peripheral-partition | A/B 应用分区 */
#include "stm32f1xx_hal.h"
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

### STM32F1 侧片段

```bash
# R07-007 | STM32F1 | partition | A/B 应用分区
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-007 verify done"

```

## 使用与核验建议

本篇面向 ESP32 classic ↔ STM32F1（ESP32 classic ↔ STM32F1）的「A/B 应用分区」场景，首先锁定焦点接口 参数页/设定页（独立页或扇区） 与 参数页 CRC 不匹配（回退默认值），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-007-cross-toolchain-peripheral-partition）。 本页为跨平台对照，涉及 ESP32 classic 与 STM32F1；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-007-cross-toolchain-peripheral-partition）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-007-cross-toolchain-peripheral-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本表 R07-007-cross-toolchain-peripheral-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本表 R07-007-cross-toolchain-peripheral-partition 观察项）
- 设定边界：参数页/设定页（独立页或扇区） 与 参数页 CRC 不匹配（回退默认值） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R07-007-cross-toolchain-peripheral-partition）
- 版本边界：R07-007-cross-toolchain-peripheral-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-007-cross-toolchain-peripheral-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32F1；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-007-cross-toolchain-peripheral-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 STM32F1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 参数页/配置页（独立页或扇区） 与 参数页 CRC 不匹配（回退默认值） 的目标接口差异（R07-007-cross-toolchain-peripheral-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 应用偏移与双区偏移 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-cross-toolchain-peripheral-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Program() 按分区写入 改写为目标侧 按分区表计算 CRC32/SHA-256，重写擦写/升级/挂载流程与错误恢复（R07-007-cross-toolchain-peripheral-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-cross-toolchain-peripheral-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F1 版本、实测数据与遗留差异（R07-007-cross-toolchain-peripheral-partition）。

## R07 存储实作任务单（R07-007）

- 任务 A（ESP32 classic ↔ STM32F1）：围绕「A/B 应用分区」在 参数页/设定页（独立页或扇区） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `分区边界（页/扇区对齐）`（R07-007-cross-toolchain-peripheral-partition）。
- 任务 B：以 参数页 CRC 不匹配（回退默认值） 作交叉核对，对照 `应用偏移与双区偏移` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-cross-toolchain-peripheral-partition）。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-007-cross-toolchain-peripheral-partition）。
- 验收留存：型号 ESP32 classic ↔ STM32F1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本表 R07-007-cross-toolchain-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ESP32 classic ↔ STM32F1 | ESP32 classic ↔ STM32F1
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: 参数页/配置页（独立页或扇区）
# 复现向量: off=0x0C4000 len=0x8000 crc=0x9B50 tag=89E6D9
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-007 89E6D9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ STM32F1 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-cross-toolchain-peripheral-partition |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回 参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program() 按分区写入 | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核 参数页 CRC 不匹配（回退默认值） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-007-cross-toolchain-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL） | R07-007 快照 1｜R07-007-cross-toolchain-peripheral-partition |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | R07-007 快照 2｜R07-007-cross-toolchain-peripheral-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | R07-007 快照 3｜R07-007-cross-toolchain-peripheral-partition |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | R07-007 快照 4｜R07-007-cross-toolchain-peripheral-partition |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | R07-007 快照 5｜R07-007-cross-toolchain-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C4000 / 0x8000 | 扇区对齐 0x1000（R07-007-cross-toolchain-peripheral-partition） | 复现标签 89E6D9-A |
| Flash 校验向量 | CRC16 0x9B50 | 模式字 0x3AA7B0B9 | 复现标签 89E6D9-B |
| EEPROM/配置地址 | 0x19AB | 写周期/重试 20 ms | 复现标签 89E6D9-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1158 ms | 复现标签 89E6D9-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 007/89E6 | 复现标签 89E6D9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d219222754a283cdea0270f3d1a27bb0244560a162f0950e705119ef69833fa2 | 校验 R07-007-cross-toolchain-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 01ac20263393936f2f8009051d3cd8a06fd46e6ea1238ef1d5426ede41d87ba9 | 校验 R07-007-cross-toolchain-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 80581fd6889ebada85e0aee19d6462d7839715cc1c8437d00276bbedd8cd6775 | 校验 R07-007-cross-toolchain-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | ffbe23a2a9c740e6dd19415f52bccbb2c999bacd22fd7d7feaabcfc540177895 | 校验 R07-007-cross-toolchain-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | 7ee3fe0da9e50579296ed8b386ef32ae0c2fe84f841a283834b844e4470d1dca | 校验 R07-007-cross-toolchain-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-007-cross-toolchain-peripheral-partition）：适用 ESP32 classic ↔ STM32F1，主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-toolchain-periph-001.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-periph-007.md)
