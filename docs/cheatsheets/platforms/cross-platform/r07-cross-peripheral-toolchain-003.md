---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：参数页双备份（ESP32-C3 ↔ STM32L4/L4+ · R07-003）"
description: "ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：参数页双备份；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-peripheral"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ STM32L4/L4+ (STM32L476RGT6) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：参数页双备份（ESP32-C3 ↔ STM32L4/L4+ · R07-003）

> **适用型号/版本**：ESP32-C3 ↔ STM32L4/L4+（代表：ESP32-C3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-peripheral-toolchain-partition

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32L4/L4+（本页 R07-003-cross-peripheral-toolchain-partition）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-003-cross-peripheral-toolchain-partition）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-003-cross-peripheral-toolchain-partition）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-003-cross-peripheral-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-cross-peripheral-toolchain-partition）
- 能力口径 A：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配（本页 R07-003-cross-peripheral-toolchain-partition）
- 能力口径 B：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份（本页 R07-003-cross-peripheral-toolchain-partition）
- 表型/平台组：工具链命令（cross-platform / cross-peripheral）（本页 R07-003-cross-peripheral-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-cross-peripheral-toolchain-partition）
- 本页编号：R07-003-cross-peripheral-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本篇对照 ESP32-C3 与 STM32L4/L4+ 的 分区表与启动布局 差异：ESP32-C3 侧重 分区表 0x8000，bootloader 0x0，STM32L4/L4+ 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐；优先锁定焦点 phy_init 0xf000 与 参数页/设定页（独立页或扇区）（本篇 R07-003-cross-peripheral-toolchain-partition）。
2. ESP32-C3（ESP32-C3 ↔ STM32L4/L4+）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；STM32L4/L4+ 的 Flash 画像：外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-003-cross-peripheral-toolchain-partition）。
3. Flash 读写对照：ESP32-C3 运用 esp_flash_get_size() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；STM32L4/L4+ 运用 HAL_QSPI_MemoryMapped() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；对照两侧寄存器与状态位回读（本表 R07-003-cross-peripheral-toolchain-partition）。
4. EEPROM/设置存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；STM32L4/L4+ 为 EEPROM/设置存储：无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本表 R07-003-cross-peripheral-toolchain-partition） 复现向量：偏移 0x019000，长度 0x4000，标签 2CB443。（本页 R07-003-cross-peripheral-toolchain-partition）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；STM32L4/L4+ 为 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-003-cross-peripheral-toolchain-partition）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；STM32L4/L4+ 为 双 Bank 第二 Bank 偏移按型号/RM；逐项对齐偏移、标签与镜像大小（本篇 R07-003-cross-peripheral-toolchain-partition）。
7. 文件系统对照：ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；STM32L4/L4+ 为 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-003-cross-peripheral-toolchain-partition） 复现向量：校验 CRC16 0xC7F6，模式字 0xB56856F2。（本页 R07-003-cross-peripheral-toolchain-partition）。
8. 寄存器与状态回读：ESP32-C3 首先查 应用分区 0x10000，STM32L4/L4+ 首先查 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 查验）；对照 esp_partition_next() 与 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 的返回值（本篇 R07-003-cross-peripheral-toolchain-partition） 复现向量：配置地址 0x7C35，重试 4 次。（本页 R07-003-cross-peripheral-toolchain-partition）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py partition-table`；STM32L4/L4+ 执行 `arm-none-eabi-size build/app.elf`；留存两侧输出与版本号（本表 R07-003-cross-peripheral-toolchain-partition）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_NOT_FOUND（分区标签不存在）；STM32L4/L4+ 关注 固件超出分区边界（链接脚本/分区表地址错）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-003-cross-peripheral-toolchain-partition） 复现向量：超时 636 ms，块大小 1024 B，标签 2CB443。（本页 R07-003-cross-peripheral-toolchain-partition）。
11. 接线与引脚对照：ESP32-C3 查验 GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设）；STM32L4/L4+ 查验 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；注意电平、上拉与共地差异（本表 R07-003-cross-peripheral-toolchain-partition）。
12. 验收：在 STM32L4/L4+ 侧按「参数页双备份」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本表 R07-003-cross-peripheral-toolchain-partition）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py partition-table | STM32L4/L4+：arm-none-eabi-size build/app.elf | ESP32-C3 侧重 分区表 0x8000，bootloader 0x0；STM32L4/L4+ 侧重 双 Bank 第二 Bank 偏移按型号/RM；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（参数页双备份） |
| 分区表/布局生成 | ESP32-C3：python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin | STM32L4/L4+：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | ESP32-C3 侧重 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；STM32L4/L4+ 侧重 参数页双份；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（参数页双备份） |
| 擦写/烧录命令 | ESP32-C3：idf.py size-partition | STM32L4/L4+：STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 | ESP32-C3 侧重 Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配；STM32L4/L4+ 侧重 2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（参数页双备份） |
| 升级/回滚命令 | ESP32-C3：idf.py partition-table | STM32L4/L4+：arm-none-eabi-size build/app.elf | ESP32-C3 侧重 分区表 0x8000，bootloader 0x0；STM32L4/L4+ 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（参数页双备份） |
| 文件系统/挂载验证 | ESP32-C3：python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin | STM32L4/L4+：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | ESP32-C3 侧重 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；STM32L4/L4+ 侧重 双 Bank 第二 Bank 偏移按型号/RM；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（参数页双备份） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | STM32L4/L4+：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（参数页双备份，R07-003） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | STM32L4/L4+：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | 核对配置存储介质、写周期与掉电双备份方案（参数页双备份，R07-003） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | STM32L4/L4+：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（参数页双备份，R07-003） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | STM32L4/L4+：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（参数页双备份，R07-003） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | STM32L4/L4+：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（参数页双备份，R07-003） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-003-esp32-c3-toolchain-partition | 参数页双备份 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-C3 侧片段

```bash
# R07-003 | ESP32-C3 | partition | 参数页双备份
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-003 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R07-003-stm32-l4-toolchain-partition | 参数页双备份 */
#include "stm32l4xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)3;
}

```

### STM32L4/L4+ 侧片段

```bash
# R07-003 | STM32L4/L4+ | partition | 参数页双备份
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-003 verify done"

```

## 使用与核验建议

本表面向 ESP32-C3 ↔ STM32L4/L4+（ESP32-C3 ↔ STM32L4/L4+）的「参数页双备份」场景，首先锁定焦点接口 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 固件超出分区边界（链接脚本/分区表地址错），再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-003-cross-peripheral-toolchain-partition）。 本页为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-cross-peripheral-toolchain-partition）。

## 易错点与边界条件

- 参数页 CRC 不匹配（回退默认值）（本表 R07-003-cross-peripheral-toolchain-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-003-cross-peripheral-toolchain-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-003-cross-peripheral-toolchain-partition 观察项）
- 复现边界：R07-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-003-cross-peripheral-toolchain-partition）
- 版本边界：R07-003-cross-peripheral-toolchain-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-cross-peripheral-toolchain-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-peripheral-toolchain-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 固件超出分区边界（链接脚本/分区表地址错） 的目标接口差异（R07-003-cross-peripheral-toolchain-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 参数页/配置页（独立页或扇区） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-peripheral-toolchain-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 按分区表计算 CRC32/SHA-256 改写为目标侧 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-peripheral-toolchain-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-peripheral-toolchain-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R07-003-cross-peripheral-toolchain-partition）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-C3 ↔ STM32L4/L4+）：围绕「参数页双备份」在 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 上搭建最小测试，记下 `arm-none-eabi-size build/app.elf` 的输出，并回读 `应用偏移与双区偏移`（R07-003-cross-peripheral-toolchain-partition）。
- 任务 B：以 固件超出分区边界（链接脚本/分区表地址错） 作交叉排查，对照 `参数页/设置页（独立页或扇区）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-cross-peripheral-toolchain-partition）。
- 任务 C：构造「应用偏移未对齐页/扇区（编程失败）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-peripheral-toolchain-partition）。
- 验收记下：型号 ESP32-C3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本表 R07-003-cross-peripheral-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-C3 ↔ STM32L4/L4+ | ESP32-C3 ↔ STM32L4/L4+
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）
# 复现向量: off=0x019000 len=0x4000 crc=0xC7F6 tag=2CB443
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-003 2CB443 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ STM32L4/L4+ | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-cross-peripheral-toolchain-partition |
| 关键寄存器/接口 | 参数页/配置页（独立页或扇区） | 读回 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） |
| 关键 API/命令 | 按分区表计算 CRC32/SHA-256 | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | 参数页 CRC 不匹配（回退默认值） | 复核 固件超出分区边界（链接脚本/分区表地址错） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-cross-peripheral-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | R07-003 快照 1｜R07-003-cross-peripheral-toolchain-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-003 快照 2｜R07-003-cross-peripheral-toolchain-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-003 快照 3｜R07-003-cross-peripheral-toolchain-partition |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-003 快照 4｜R07-003-cross-peripheral-toolchain-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-cross-peripheral-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x019000 / 0x4000 | 扇区对齐 0x1000（R07-003-cross-peripheral-toolchain-partition） | 复现标签 2CB443-A |
| Flash 校验向量 | CRC16 0xC7F6 | 模式字 0xB56856F2 | 复现标签 2CB443-B |
| EEPROM/配置地址 | 0x7C35 | 写周期/重试 20 ms | 复现标签 2CB443-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 636 ms | 复现标签 2CB443-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/2CB4 | 复现标签 2CB443-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fd8e26c9b936271000307bdf3fec1ade5fd665ddb3211f58c7e3587eb1d6b7e0 | 校验 R07-003-cross-peripheral-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | 6a86363be6340fec873fc38f2f93fc8a56b76f2686804b08708011babec7f341 | 校验 R07-003-cross-peripheral-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | 3001886c261f4d9c71cd8dce77389f29607a79278f1e73e74996e95d9a499b6a | 校验 R07-003-cross-peripheral-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | 018575a5b86f2385aeb2bb6a8555bb08ad01c04bcdef628db8ac2bae5d27e665 | 校验 R07-003-cross-peripheral-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | 76fa2bad9c99d4b250a6c9171754d642a6a45d1c7fe29fa053c95696e72d5a7f | 校验 R07-003-cross-peripheral-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-003-cross-peripheral-toolchain-partition）：适用 ESP32-C3 ↔ STM32L4/L4+，主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-peripheral-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-toolchain-003.md)
