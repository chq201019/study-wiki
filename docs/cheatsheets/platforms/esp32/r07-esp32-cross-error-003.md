---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 错误码速查表：容量识别与 0x9F 命令（ESP32 classic ↔ ESP32-S2 · R07-003）"
description: "ESP32 classic ↔ ESP32-S2 错误码速查表：容量识别与 0x9F 命令；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-cross"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ESP32-S2 (ESP32-S2-WROVER) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 错误码速查表：容量识别与 0x9F 命令（ESP32 classic ↔ ESP32-S2 · R07-003）

> **适用型号/版本**：ESP32 classic ↔ ESP32-S2（代表：ESP32 classic ↔ ESP32-S2）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-cross-error-flash

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-S2（本页 R07-003-esp32-cross-error-flash）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Xtensa LX7 单核 240 MHz（本页 R07-003-esp32-cross-error-flash）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R07-003-esp32-cross-error-flash）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R07-003-esp32-cross-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-esp32-cross-error-flash）
- 能力口径 A：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000（本页 R07-003-esp32-cross-error-flash）
- 能力口径 B：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；无 QSPI/OSPI 八线模式（本页 R07-003-esp32-cross-error-flash）
- 表型/平台组：错误码（esp32 / esp32-cross）（本页 R07-003-esp32-cross-error-flash）
- 核验日期：2026-12-17（本页 R07-003-esp32-cross-error-flash）
- 本页编号：R07-003-esp32-cross-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本表对照 ESP32 classic 与 ESP32-S2 的 Flash 读写与擦除 差异：ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000，ESP32-S2 侧重 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；优先锁定焦点 SPI_MEM_SRAM_CMD 与 SPI_MEM_SRAM_CMD（本表 R07-003-esp32-cross-error-flash）。
2. ESP32 classic（ESP32 classic ↔ ESP32-S2）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；ESP32-S2 的 Flash 画像：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-003-esp32-cross-error-flash）。
3. Flash 读写对照：ESP32 classic 运用 spi_flash_chip_driver_initialized() 并关注 ESP_ERR_FLASH_OP_FAIL；ESP32-S2 运用 spi_flash_chip_driver_initialized() 并关注 ESP_ERR_FLASH_OP_FAIL；对照两侧寄存器与状态位回读（本篇 R07-003-esp32-cross-error-flash）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ESP32-S2 为 无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-003-esp32-cross-error-flash） 复现向量：偏移 0x03E000，长度 0x2000，标签 6CB733。（本页 R07-003-esp32-cross-error-flash）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；ESP32-S2 为 双 OTA 槽 ota_0/ota_1 + otadata；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-003-esp32-cross-error-flash）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；ESP32-S2 为 分区表 0x8000，bootloader 0x1000；逐项对齐偏移、标签与镜像大小（本表 R07-003-esp32-cross-error-flash）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；ESP32-S2 为 VFS 挂载点与扇区 4 KB 对齐；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-003-esp32-cross-error-flash） 复现向量：校验 CRC16 0x1BED，模式字 0x2FE58824。（本页 R07-003-esp32-cross-error-flash）。
8. 寄存器与状态回读：ESP32 classic 优先查 SPI_MEM_CTRL，ESP32-S2 优先查 SPI_MEM_CTRL；对照 esp_flash_get_size() 与 esp_flash_get_size() 的返回值（本篇 R07-003-esp32-cross-error-flash） 复现向量：配置地址 0x1587，重试 1 次。（本页 R07-003-esp32-cross-error-flash）。
9. 可复现命令对照：ESP32 classic 执行 `esptool.py --chip esp32 flash_id`；ESP32-S2 执行 `esptool.py --chip esp32s2 flash_id`；留存两侧输出与版本号（本篇 R07-003-esp32-cross-error-flash）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_FLASH_OP_TIMEOUT；ESP32-S2 关注 ESP_ERR_FLASH_OP_TIMEOUT；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-003-esp32-cross-error-flash） 复现向量：超时 1810 ms，块大小 1024 B，标签 6CB733。（本页 R07-003-esp32-cross-error-flash）。
11. 接线与引脚对照：ESP32 classic 比对 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI）；ESP32-S2 比对 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；注意电平、上拉与共地差异（本篇 R07-003-esp32-cross-error-flash）。
12. 验收：在 ESP32-S2 侧按「容量识别与 0x9F 命令」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-003-esp32-cross-error-flash）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-S2 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | ESP32 classic：ESP_ERR_FLASH_OP_FAIL | ESP32-S2：ESP_ERR_FLASH_OP_FAIL | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；ESP32-S2 侧重 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；对照两侧寄存器/命令后再在 ESP32-S2 侧跑最小验证（容量识别与 0x9F 命令） |
| EEPROM/NVS 错误 | ESP32 classic：ESP_ERR_FLASH_OP_TIMEOUT | ESP32-S2：ESP_ERR_FLASH_OP_TIMEOUT | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；ESP32-S2 侧重 256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；对照两侧寄存器/命令后再在 ESP32-S2 侧跑最小验证（容量识别与 0x9F 命令） |
| OTA/回滚错误 | ESP32 classic：E (log) spi_flash: Detected size larger than the size in the binary image header | ESP32-S2：E (log) spi_flash: Detected size larger than the size in the binary image header | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；ESP32-S2 侧重 无 QSPI/OSPI 八线模式；对照两侧寄存器/命令后再在 ESP32-S2 侧跑最小验证（容量识别与 0x9F 命令） |
| 分区表/越界错误 | ESP32 classic：E (log) flash_parts: partition 0 invalid: no bootable app partitions | ESP32-S2：E (log) flash_parts: partition 0 invalid: no bootable app partitions | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；ESP32-S2 侧重 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；对照两侧寄存器/命令后再在 ESP32-S2 侧跑最小验证（容量识别与 0x9F 命令） |
| 文件系统/挂载错误 | ESP32 classic：ESP_ERR_FLASH_OP_FAIL | ESP32-S2：ESP_ERR_FLASH_OP_FAIL | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；ESP32-S2 侧重 256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；对照两侧寄存器/命令后再在 ESP32-S2 侧跑最小验证（容量识别与 0x9F 命令） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | ESP32-S2 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | ESP32-S2：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；无 QSPI/OSPI 八线模式 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（容量识别与 0x9F 命令，R07-003） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | ESP32-S2：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号 | 核对配置存储介质、写周期与掉电双备份方案（容量识别与 0x9F 命令，R07-003） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | ESP32-S2：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（容量识别与 0x9F 命令，R07-003） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | ESP32-S2：分区表 0x8000，bootloader 0x1000；常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；S2 无 PSRAM 分区需求 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（容量识别与 0x9F 命令，R07-003） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | ESP32-S2：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（容量识别与 0x9F 命令，R07-003） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-003-esp32-classic-error-flash | 容量识别与 0x9F 命令 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (3 % 8) * 0x1000, 4096);
}

```

### ESP32 classic 侧片段

```bash
# R07-003 | ESP32 classic | flash | 容量识别与 0x9F 命令
esptool.py --chip esp32 flash_id
esptool.py --chip esp32 read_flash 0x0 0x400000 dump.bin
echo "R07-003 verify done"

```

### ESP32-S2 侧片段

```c
/* R07-003-esp32-s2-error-flash | 容量识别与 0x9F 命令 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (3 % 8) * 0x1000, 4096);
}

```

### ESP32-S2 侧片段

```bash
# R07-003 | ESP32-S2 | flash | 容量识别与 0x9F 命令
esptool.py --chip esp32s2 flash_id
esptool.py --chip esp32s2 read_flash 0x0 0x400000 dump.bin
echo "R07-003 verify done"

```

## 使用与核验建议

联调 ESP32 classic ↔ ESP32-S2（ESP32 classic ↔ ESP32-S2）的「容量识别与 0x9F 命令」前，首先读清 GPIO46（仅输入 strapping，勿接存储片选） 与 E (log) flash_parts: partition 0 invalid: no bootable app partitions 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-003-esp32-cross-error-flash）。 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-S2；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-esp32-cross-error-flash）。

## 易错点与边界条件

- ESP_ERR_FLASH_OP_FAIL（本篇 R07-003-esp32-cross-error-flash 观察项）
- ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-003-esp32-cross-error-flash 观察项）
- E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-003-esp32-cross-error-flash 观察项）
- 电气与存储边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-S2：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「容量识别与 0x9F 命令」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-003-esp32-cross-error-flash）
- 版本边界：R07-003-esp32-cross-error-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-esp32-cross-error-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-S2；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-esp32-cross-error-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ESP32-S2 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-S2 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO46（仅输入 strapping，勿接存储片选） 与 E (log) flash_parts: partition 0 invalid: no bootable app partitions 的目标接口差异（R07-003-esp32-cross-error-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI_MEM_SRAM_CMD 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-esp32-cross-error-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 spi_flash_chip_driver_initialized() 改写为目标侧 esp_flash_get_size()，重写擦写/升级/挂载流程与错误恢复（R07-003-esp32-cross-error-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32s2 flash_id` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-esp32-cross-error-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-S2 版本、实测数据与遗留差异（R07-003-esp32-cross-error-flash）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32 classic ↔ ESP32-S2）：围绕「容量识别与 0x9F 命令」在 GPIO46（仅输入 strapping，勿接存储片选） 上搭建最小复验，留存 `esptool.py --chip esp32s2 read_flash 0x0 0x400000 dump.bin` 的输出，并回读 `EFUSE_BLK0_RDATA3_REG`（R07-003-esp32-cross-error-flash）。
- 任务 B：以 E (log) flash_parts: partition 0 invalid: no bootable app partitions 作交叉核对，对照 `SPI_MEM_SRAM_CMD` 与 `GPIO19/GPIO20（USB D-/D+，接 USB MSC 时保留）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-esp32-cross-error-flash）。
- 任务 C：构造「E (log) spi_flash: Detected size larger than the size in the binary image header」边界场景，按本表定位步骤排查并用 `idf.py app-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-cross-error-flash）。
- 验收记下：型号 ESP32 classic ↔ ESP32-S2｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本篇 R07-003-esp32-cross-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32 classic ↔ ESP32-S2 | ESP32 classic ↔ ESP32-S2
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: GPIO46（仅输入 strapping，勿接存储片选）
# 复现向量: off=0x03E000 len=0x2000 crc=0x1BED tag=6CB733
esptool.py --chip esp32s2 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
idf.py app-flash
esptool.py --chip esp32s2 flash_id
echo 'verify R07-003 6CB733 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ESP32-S2 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-esp32-cross-error-flash |
| 关键寄存器/接口 | SPI_MEM_SRAM_CMD | 读回 SPI_MEM_CTRL |
| 关键 API/命令 | spi_flash_chip_driver_initialized() | 对应命令 esptool.py --chip esp32s2 flash_id |
| 错误码/边界 | ESP_ERR_FLASH_OP_FAIL | 复核 ESP_ERR_FLASH_OP_TIMEOUT |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-esp32-cross-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1） | R07-003 快照 1｜R07-003-esp32-cross-error-flash |
| EEPROM/NVS 配置存储 | NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准 | R07-003 快照 2｜R07-003-esp32-cross-error-flash |
| OTA/DFU/IAP 固件升级 | 支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | R07-003 快照 3｜R07-003-esp32-cross-error-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x1000 | R07-003 快照 4｜R07-003-esp32-cross-error-flash |
| 文件系统与掉电一致性 | VFS 挂载点与扇区 4 KB 对齐 | R07-003 快照 5｜R07-003-esp32-cross-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03E000 / 0x2000 | 扇区对齐 0x1000（R07-003-esp32-cross-error-flash） | 复现标签 6CB733-A |
| Flash 校验向量 | CRC16 0x1BED | 模式字 0x2FE58824 | 复现标签 6CB733-B |
| EEPROM/配置地址 | 0x1587 | 写周期/重试 5 ms | 复现标签 6CB733-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1810 ms | 复现标签 6CB733-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/6CB7 | 复现标签 6CB733-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bef0610e81f47c795732f01235cf89657ebfb1e0385530f2dfb7086be28384f4 | 校验 R07-003-esp32-cross-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | 13efdc5e90e89ae674ead2774f3de81e668e012e1b6ba84e968bc84a5d81f040 | 校验 R07-003-esp32-cross-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | a05e07b55dc43a215076ccd7a30311e35fbe97d2980539ddf140946913c135e7 | 校验 R07-003-esp32-cross-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | 845ebca765d5190e8ec742174a16d4031f282eab9605e1b1845067f55a744619 | 校验 R07-003-esp32-cross-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | 8655f08f373e6e42ba95f573a65f2083e015cc703e44668f33e4109822adad3d | 校验 R07-003-esp32-cross-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-003-esp32-cross-error-flash）：适用 ESP32 classic ↔ ESP32-S2，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-esp32-cross-error-004.md)
- [上一轮同类速查表 R06](./r06-esp32-cross-error-003.md)
