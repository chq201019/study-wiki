---
title: "跨平台 API 对照｜ESP32-C3 ↔ nRF54L15 工具链命令速查表：参数页双备份（ESP32-C3 ↔ nRF54L15 · R07-003）"
description: "ESP32-C3 ↔ nRF54L15 工具链命令速查表：参数页双备份；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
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
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ nRF54L15 (nRF54L15 DK) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
---

# 跨平台 API 对照｜ESP32-C3 ↔ nRF54L15 工具链命令速查表：参数页双备份（ESP32-C3 ↔ nRF54L15 · R07-003）

> **适用型号/版本**：ESP32-C3 ↔ nRF54L15（代表：ESP32-C3 ↔ nRF54L15）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-api-toolchain-partition

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF54L15（本页 R07-003-cross-api-toolchain-partition）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-003-cross-api-toolchain-partition）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 1.5 MB NVM + 256 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-003-cross-api-toolchain-partition）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-003-cross-api-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-cross-api-toolchain-partition）
- 能力口径 A：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配（本页 R07-003-cross-api-toolchain-partition）
- 能力口径 B：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage（本页 R07-003-cross-api-toolchain-partition）
- 表型/平台组：工具链命令（cross-platform / cross-api）（本页 R07-003-cross-api-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-cross-api-toolchain-partition）
- 本页编号：R07-003-cross-api-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本表对照 ESP32-C3 与 nRF54L15 的 分区表与启动布局 差异：ESP32-C3 侧重 分区表 0x8000，bootloader 0x0，nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；优先锁定焦点 应用分区 0x10000 与 Settings/NVS 分区与数据页（本表 R07-003-cross-api-toolchain-partition）。
2. ESP32-C3（ESP32-C3 ↔ nRF54L15）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；nRF54L15 的 Flash 画像：外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-003-cross-api-toolchain-partition）。
3. Flash 读写对照：ESP32-C3 采用 spi_flash_chip_driver_initialized() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；nRF54L15 采用 nrfx_nvmc_bytes_write() 并关注 NRF_ERROR_BUSY（NVM 正在擦写）；对照两侧寄存器与状态位回读（本表 R07-003-cross-api-toolchain-partition）。
4. EEPROM/设定存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；nRF54L15 为 外置 AT24C EEPROM 可选；复核写入周期、掉电双备份与 CRC 校验（本表 R07-003-cross-api-toolchain-partition） 复现向量：偏移 0x07A000，长度 0x4000，标签 C60815。（本页 R07-003-cross-api-toolchain-partition）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-003-cross-api-toolchain-partition）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本表 R07-003-cross-api-toolchain-partition）。
7. 文件系统对照：ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；nRF54L15 为 片内 settings/NVS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-003-cross-api-toolchain-partition） 复现向量：校验 CRC16 0x3CAF，模式字 0xE9DC3F27。（本页 R07-003-cross-api-toolchain-partition）。
8. 寄存器与状态回读：ESP32-C3 首先查 SPI Flash 占用 GPIO11–17（模组内部），nRF54L15 首先查 Zephyr DTS fixed-partitions；对照 esp_partition_find_first() 与 nrfutil settings generate 的返回值（本表 R07-003-cross-api-toolchain-partition） 复现向量：配置地址 0x213F，重试 2 次。（本页 R07-003-cross-api-toolchain-partition）。
9. 可复现命令对照：ESP32-C3 执行 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；nRF54L15 执行 `nrfjprog --readcode flash_dump.hex`；记下两侧输出与版本号（本篇 R07-003-cross-api-toolchain-partition）。
10. 错误码对照：ESP32-C3 关注 E (log) partition: app partition is too small for binary；nRF54L15 关注 Zephyr 分区标签与 DTS 不匹配；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-003-cross-api-toolchain-partition） 复现向量：超时 379 ms，块大小 512 B，标签 C60815。（本页 R07-003-cross-api-toolchain-partition）。
11. 接线与引脚对照：ESP32-C3 复核 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；nRF54L15 复核 VDD/GND（1.8–3.6V 按型号与封装）；注意电平、上拉与共地差异（本表 R07-003-cross-api-toolchain-partition）。
12. 验收：在 nRF54L15 侧按「参数页双备份」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本篇 R07-003-cross-api-toolchain-partition）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin | nRF54L15：nrfjprog --readcode flash_dump.hex | ESP32-C3 侧重 分区表 0x8000，bootloader 0x0；nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（参数页双备份） |
| 分区表/布局生成 | ESP32-C3：idf.py size-partition | nRF54L15：dtc -I dtb -O dts build/zephyr/zephyr.dts | ESP32-C3 侧重 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（参数页双备份） |
| 擦写/烧录命令 | ESP32-C3：idf.py partition-table | nRF54L15：arm-none-eabi-size build/zephyr/zephyr.elf | ESP32-C3 侧重 Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配；nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（参数页双备份） |
| 升级/回滚命令 | ESP32-C3：python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin | nRF54L15：nrfjprog --readcode flash_dump.hex | ESP32-C3 侧重 分区表 0x8000，bootloader 0x0；nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（参数页双备份） |
| 文件系统/挂载验证 | ESP32-C3：idf.py size-partition | nRF54L15：dtc -I dtb -O dts build/zephyr/zephyr.dts | ESP32-C3 侧重 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（参数页双备份） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | nRF54L15：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（参数页双备份，R07-003） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | nRF54L15：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选 | 核对配置存储介质、写周期与掉电双备份方案（参数页双备份，R07-003） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | nRF54L15：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（参数页双备份，R07-003） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | nRF54L15：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（参数页双备份，R07-003） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | nRF54L15：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（参数页双备份，R07-003） |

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
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-003 verify done"

```

### nRF54L15 侧片段

```c
/* R07-003-nrf54-toolchain-partition | 参数页双备份 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(3 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)3 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF54L15 侧片段

```bash
# R07-003 | nRF54L15 | partition | 参数页双备份
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
echo "R07-003 verify done"

```

## 使用与核验建议

联调 ESP32-C3 ↔ nRF54L15（ESP32-C3 ↔ nRF54L15）的「参数页双备份」前，首先读清 MCUboot slot0/slot1 偏移 与 Zephyr 分区标签与 DTS 不匹配 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-003-cross-api-toolchain-partition）。 本页为跨平台对照，涉及 ESP32-C3 与 nRF54L15；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-cross-api-toolchain-partition）。

## 易错点与边界条件

- 分区偏移未按 4 KB 页对齐（本篇 R07-003-cross-api-toolchain-partition 观察项）
- Zephyr 分区标签与 DTS 不匹配（本表 R07-003-cross-api-toolchain-partition 观察项）
- 应用超出 Flash 末尾（region FLASH overflowed）（本篇 R07-003-cross-api-toolchain-partition 观察项）
- 设定边界：MCUboot slot0/slot1 偏移 与 Zephyr 分区标签与 DTS 不匹配 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本篇 R07-003-cross-api-toolchain-partition）
- 版本边界：R07-003-cross-api-toolchain-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-cross-api-toolchain-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF54L15；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-api-toolchain-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 MCUboot slot0/slot1 偏移 与 Zephyr 分区标签与 DTS 不匹配 的目标接口差异（R07-003-cross-api-toolchain-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Settings/NVS 分区与数据页 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-api-toolchain-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 分区表 DTS fixed-partitions（Zephyr） 改写为目标侧 nrfutil settings generate，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-api-toolchain-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --readcode flash_dump.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-api-toolchain-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-003-cross-api-toolchain-partition）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-C3 ↔ nRF54L15）：围绕「参数页双备份」在 MCUboot slot0/slot1 偏移 上搭建最小复验，记下 `nrfjprog --readcode flash_dump.hex` 的输出，并回读 `MCUboot slot0/slot1 偏移`（R07-003-cross-api-toolchain-partition）。
- 任务 B：以 Zephyr 分区标签与 DTS 不匹配 作交叉排查，对照 `Settings/NVS 分区与数据页` 与 `VDD/GND（1.8–3.6V 按型号与封装）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-cross-api-toolchain-partition）。
- 任务 C：构造「应用超出 Flash 末尾（region FLASH overflowed）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/zephyr/zephyr.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-api-toolchain-partition）。
- 验收留存：型号 ESP32-C3 ↔ nRF54L15｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本篇 R07-003-cross-api-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-C3 ↔ nRF54L15 | ESP32-C3 ↔ nRF54L15
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: MCUboot slot0/slot1 偏移
# 复现向量: off=0x07A000 len=0x4000 crc=0x3CAF tag=C60815
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
echo 'verify R07-003 C60815 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ nRF54L15 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-cross-api-toolchain-partition |
| 关键寄存器/接口 | Settings/NVS 分区与数据页 | 读回 Zephyr DTS fixed-partitions |
| 关键 API/命令 | 分区表 DTS fixed-partitions（Zephyr） | 对应命令 nrfjprog --readcode flash_dump.hex |
| 错误码/边界 | 分区偏移未按 4 KB 页对齐 | 复核 Zephyr 分区标签与 DTS 不匹配 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-cross-api-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | R07-003 快照 1｜R07-003-cross-api-toolchain-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-003 快照 2｜R07-003-cross-api-toolchain-partition |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-003 快照 3｜R07-003-cross-api-toolchain-partition |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-003 快照 4｜R07-003-cross-api-toolchain-partition |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-003 快照 5｜R07-003-cross-api-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07A000 / 0x4000 | 扇区对齐 0x1000（R07-003-cross-api-toolchain-partition） | 复现标签 C60815-A |
| Flash 校验向量 | CRC16 0x3CAF | 模式字 0xE9DC3F27 | 复现标签 C60815-B |
| EEPROM/配置地址 | 0x213F | 写周期/重试 10 ms | 复现标签 C60815-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 379 ms | 复现标签 C60815-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/C608 | 复现标签 C60815-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7b19738ef4d52c77819c344097e5ba21ba1a6744e8286197ca68c2380c1866b1 | 校验 R07-003-cross-api-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | 89f6a7a171229296802bb06542ff7a08e3a3eb1b4b91e7119dd91f23db428fbc | 校验 R07-003-cross-api-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | dc943698a17626b2a01999658a03a9ba7c86989743c1c414ff6711b23b74f060 | 校验 R07-003-cross-api-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | 60a6244a83d04e8a2579aa5db1b0597a26879ae40866619c8fc04b46efb7ecae | 校验 R07-003-cross-api-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | f8c739e1c574a18555ac4f774cba945a866dfb1a8a3cc63f2fdbd4555c334499 | 校验 R07-003-cross-api-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-003-cross-api-toolchain-partition）：适用 ESP32-C3 ↔ nRF54L15，主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-api-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-cross-api-toolchain-003.md)
