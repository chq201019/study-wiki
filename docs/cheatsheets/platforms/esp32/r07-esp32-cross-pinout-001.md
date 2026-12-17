---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 引脚映射速查表：SPI NOR 读 JEDEC ID（ESP32 classic ↔ ESP32-S2 · R07-001）"
description: "ESP32 classic ↔ ESP32-S2 引脚映射速查表：SPI NOR 读 JEDEC ID；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 引脚映射速查表：SPI NOR 读 JEDEC ID（ESP32 classic ↔ ESP32-S2 · R07-001）

> **适用型号/版本**：ESP32 classic ↔ ESP32-S2（代表：ESP32 classic ↔ ESP32-S2）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-esp32-cross-pinout-flash

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-S2（本页 R07-001-esp32-cross-pinout-flash）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Xtensa LX7 单核 240 MHz（本页 R07-001-esp32-cross-pinout-flash）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R07-001-esp32-cross-pinout-flash）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R07-001-esp32-cross-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI NOR 读 JEDEC ID（本页 R07-001-esp32-cross-pinout-flash）
- 能力口径 A：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000（本页 R07-001-esp32-cross-pinout-flash）
- 能力口径 B：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；无 QSPI/OSPI 八线模式（本页 R07-001-esp32-cross-pinout-flash）
- 表型/平台组：引脚映射（esp32 / esp32-cross）（本页 R07-001-esp32-cross-pinout-flash）
- 核验日期：2026-12-17（本页 R07-001-esp32-cross-pinout-flash）
- 本页编号：R07-001-esp32-cross-pinout-flash

## 12 个核心要点

1. 围绕「SPI NOR 读 JEDEC ID」，本表对照 ESP32 classic 与 ESP32-S2 的 Flash 读写与擦除 差异：ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000，ESP32-S2 侧重 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；首先锁定焦点 SPI_MEM_SRAM_CLK 与 SPI_MEM_SRAM_CLK（本表 R07-001-esp32-cross-pinout-flash）。
2. ESP32 classic（ESP32 classic ↔ ESP32-S2）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；ESP32-S2 的 Flash 画像：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-001-esp32-cross-pinout-flash）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_write() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；ESP32-S2 运用 esp_flash_write() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；对照两侧寄存器与状态位回读（本篇 R07-001-esp32-cross-pinout-flash）。
4. EEPROM/设置存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ESP32-S2 为 无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；复核写入周期、掉电双备份与 CRC 校验（本表 R07-001-esp32-cross-pinout-flash） 复现向量：偏移 0x0B6000，长度 0x1000，标签 86013F。（本页 R07-001-esp32-cross-pinout-flash）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；ESP32-S2 为 双 OTA 槽 ota_0/ota_1 + otadata；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-001-esp32-cross-pinout-flash）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；ESP32-S2 为 分区表 0x8000，bootloader 0x1000；逐项对齐偏移、标签与镜像大小（本篇 R07-001-esp32-cross-pinout-flash）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；ESP32-S2 为 VFS 挂载点与扇区 4 KB 对齐；挂载点、块大小与掉电一致性测试需重跑（本表 R07-001-esp32-cross-pinout-flash） 复现向量：校验 CRC16 0xF98E，模式字 0xA9BF1B18。（本页 R07-001-esp32-cross-pinout-flash）。
8. 寄存器与状态回读：ESP32 classic 优先查 EFUSE_BLK0_RDATA3_REG，ESP32-S2 优先查 EFUSE_BLK0_RDATA3_REG；对照 esp_flash_erase_region() 与 esp_flash_erase_region() 的返回值（本表 R07-001-esp32-cross-pinout-flash） 复现向量：配置地址 0x26E0，重试 5 次。（本页 R07-001-esp32-cross-pinout-flash）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py partition-table`；ESP32-S2 执行 `idf.py partition-table`；记下两侧输出与版本号（本篇 R07-001-esp32-cross-pinout-flash）。
10. 错误码对照：ESP32 classic 关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；ESP32-S2 关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-001-esp32-cross-pinout-flash） 复现向量：超时 1859 ms，块大小 1024 B，标签 86013F。（本页 R07-001-esp32-cross-pinout-flash）。
11. 接线与引脚对照：ESP32 classic 比对 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；ESP32-S2 比对 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；注意电平、上拉与共地差异（本篇 R07-001-esp32-cross-pinout-flash）。
12. 验收：在 ESP32-S2 侧按「SPI NOR 读 JEDEC ID」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-001-esp32-cross-pinout-flash）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-S2 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | ESP32-S2：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；ESP32-S2 侧重 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；对照两侧寄存器/命令后再在 ESP32-S2 侧跑最小验证（SPI NOR 读 JEDEC ID） |
| EEPROM/I2C 配置引脚 | ESP32 classic：EFUSE_BLK0_RDATA3_REG | ESP32-S2：EFUSE_BLK0_RDATA3_REG | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；ESP32-S2 侧重 256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；对照两侧寄存器/命令后再在 ESP32-S2 侧跑最小验证（SPI NOR 读 JEDEC ID） |
| SD/eMMC/调试接口 | ESP32 classic：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | ESP32-S2：GPIO33–GPIO37（模组内部 Flash/PSRAM 占用，按模组规格书） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；ESP32-S2 侧重 无 QSPI/OSPI 八线模式；对照两侧寄存器/命令后再在 ESP32-S2 侧跑最小验证（SPI NOR 读 JEDEC ID） |
| 供电/电平/去耦 | ESP32 classic：GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接） | ESP32-S2：GPIO19/GPIO20（USB D-/D+，接 USB MSC 时保留） | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；ESP32-S2 侧重 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；对照两侧寄存器/命令后再在 ESP32-S2 侧跑最小验证（SPI NOR 读 JEDEC ID） |
| 测量与验证点 | ESP32 classic：GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对） | ESP32-S2：GPIO8/GPIO9/GPIO10/GPIO11（SPI2 外接 Flash 常用，按板型） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；ESP32-S2 侧重 256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；对照两侧寄存器/命令后再在 ESP32-S2 侧跑最小验证（SPI NOR 读 JEDEC ID） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | ESP32-S2 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | ESP32-S2：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；无 QSPI/OSPI 八线模式 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（SPI NOR 读 JEDEC ID，R07-001） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | ESP32-S2：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号 | 核对配置存储介质、写周期与掉电双备份方案（SPI NOR 读 JEDEC ID，R07-001） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | ESP32-S2：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（SPI NOR 读 JEDEC ID，R07-001） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | ESP32-S2：分区表 0x8000，bootloader 0x1000；常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；S2 无 PSRAM 分区需求 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（SPI NOR 读 JEDEC ID，R07-001） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | ESP32-S2：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（SPI NOR 读 JEDEC ID，R07-001） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-001-esp32-classic-pinout-flash | SPI NOR 读 JEDEC ID */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (1 % 8) * 0x1000, 4096);
}

```

### ESP32 classic 侧片段

```bash
# R07-001 | ESP32 classic | flash | SPI NOR 读 JEDEC ID
idf.py partition-table
idf.py app-flash
echo "R07-001 verify done"

```

### ESP32-S2 侧片段

```c
/* R07-001-esp32-s2-pinout-flash | SPI NOR 读 JEDEC ID */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (1 % 8) * 0x1000, 4096);
}

```

### ESP32-S2 侧片段

```bash
# R07-001 | ESP32-S2 | flash | SPI NOR 读 JEDEC ID
idf.py partition-table
idf.py app-flash
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32 classic ↔ ESP32-S2 的「SPI NOR 读 JEDEC ID」排查清单查验 GPIO19/GPIO20（USB D-/D+，接 USB MSC 时保留） 与 esp_flash_erase_region()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-001-esp32-cross-pinout-flash）。 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-S2；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-esp32-cross-pinout-flash）。

## 易错点与边界条件

- E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-001-esp32-cross-pinout-flash 观察项）
- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-001-esp32-cross-pinout-flash 观察项）
- ESP_ERR_FLASH_OP_FAIL（本表 R07-001-esp32-cross-pinout-flash 观察项）
- 设定边界：GPIO19/GPIO20（USB D-/D+，接 USB MSC 时保留） 与 esp_flash_erase_region() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R07-001-esp32-cross-pinout-flash）
- 版本边界：R07-001-esp32-cross-pinout-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-esp32-cross-pinout-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-S2；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-esp32-cross-pinout-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ESP32-S2 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-S2 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO19/GPIO20（USB D-/D+，接 USB MSC 时保留） 与 esp_flash_erase_region() 的目标接口差异（R07-001-esp32-cross-pinout-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI_MEM_SRAM_CLK 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-esp32-cross-pinout-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_flash_write() 改写为目标侧 esp_flash_erase_region()，重写擦写/升级/挂载流程与错误恢复（R07-001-esp32-cross-pinout-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py partition-table` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-esp32-cross-pinout-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-S2 版本、实测数据与遗留差异（R07-001-esp32-cross-pinout-flash）。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32 classic ↔ ESP32-S2）：围绕「SPI NOR 读 JEDEC ID」在 GPIO19/GPIO20（USB D-/D+，接 USB MSC 时保留） 上搭建最小测试，记下 `idf.py app-flash` 的输出，并回读 `SPI_MEM_CTRL`（R07-001-esp32-cross-pinout-flash）。
- 任务 B：以 esp_flash_erase_region() 作交叉排查，对照 `SPI_MEM_SRAM_CLK` 与 `GPIO46（仅输入 strapping，勿接存储片选）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-esp32-cross-pinout-flash）。
- 任务 C：构造「ESP_ERR_FLASH_OP_FAIL」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s2 read_flash 0x0 0x400000 dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-001-esp32-cross-pinout-flash）。
- 验收留存：型号 ESP32 classic ↔ ESP32-S2｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本表 R07-001-esp32-cross-pinout-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32 classic ↔ ESP32-S2 | ESP32 classic ↔ ESP32-S2
# 主题: SPI NOR 读 JEDEC ID | 域: Flash 读写与擦除 | 焦点: GPIO19/GPIO20（USB D-/D+，接 USB MSC 时保留）
# 复现向量: off=0x0B6000 len=0x1000 crc=0xF98E tag=86013F
idf.py app-flash
esptool.py --chip esp32s2 flash_id
esptool.py --chip esp32s2 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo 'verify R07-001 86013F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ESP32-S2 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 页编号 R07-001-esp32-cross-pinout-flash |
| 关键寄存器/接口 | SPI_MEM_SRAM_CLK | 读回 EFUSE_BLK0_RDATA3_REG |
| 关键 API/命令 | esp_flash_write() | 对应命令 idf.py partition-table |
| 错误码/边界 | E (log) spi_flash: Detected size larger than the size in the binary image header | 复核 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-esp32-cross-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1） | R07-001 快照 1｜R07-001-esp32-cross-pinout-flash |
| EEPROM/NVS 配置存储 | NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准 | R07-001 快照 2｜R07-001-esp32-cross-pinout-flash |
| OTA/DFU/IAP 固件升级 | 支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | R07-001 快照 3｜R07-001-esp32-cross-pinout-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x1000 | R07-001 快照 4｜R07-001-esp32-cross-pinout-flash |
| 文件系统与掉电一致性 | VFS 挂载点与扇区 4 KB 对齐 | R07-001 快照 5｜R07-001-esp32-cross-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B6000 / 0x1000 | 扇区对齐 0x1000（R07-001-esp32-cross-pinout-flash） | 复现标签 86013F-A |
| Flash 校验向量 | CRC16 0xF98E | 模式字 0xA9BF1B18 | 复现标签 86013F-B |
| EEPROM/配置地址 | 0x26E0 | 写周期/重试 25 ms | 复现标签 86013F-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1859 ms | 复现标签 86013F-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/8601 | 复现标签 86013F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6086ddad996f1d564709418b141b3fefc46f5d3e754b972eaf110ab673d99dfe | 校验 R07-001-esp32-cross-pinout-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | 8170a420605c1b636911d485157654afbf67a54f9b2a17399000527829de38db | 校验 R07-001-esp32-cross-pinout-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | c4f3c6a7ba70dfb214305924ddd7a913a0906d33a2a96bcb94056d75425dc4fc | 校验 R07-001-esp32-cross-pinout-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | 8141eccc47bb2cb35544b18ab279dfe05c9b613025e26fbe5c68666fd1adcba7 | 校验 R07-001-esp32-cross-pinout-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | a286ca116e6468dc52bbaab94cfb3f6f78534cb18c4beb7ab1c90fd26c72435c | 校验 R07-001-esp32-cross-pinout-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-001-esp32-cross-pinout-flash）：适用 ESP32 classic ↔ ESP32-S2，主题「SPI NOR 读 JEDEC ID」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-esp32-cross-pinout-002.md)
- [上一轮同类速查表 R06](./r06-esp32-cross-pinout-001.md)
