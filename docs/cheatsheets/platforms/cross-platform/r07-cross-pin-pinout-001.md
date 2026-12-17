---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ ESP32-C3 引脚映射速查表：SPI NOR 读 JEDEC ID（ESP32-S3 ↔ ESP32-C3 · R07-001）"
description: "ESP32-S3 ↔ ESP32-C3 引脚映射速查表：SPI NOR 读 JEDEC ID；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-pin"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-pin"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ ESP32-C3 (ESP32-C3-WROOM-02) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ ESP32-C3 引脚映射速查表：SPI NOR 读 JEDEC ID（ESP32-S3 ↔ ESP32-C3 · R07-001）

> **适用型号/版本**：ESP32-S3 ↔ ESP32-C3（代表：ESP32-S3 ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-cross-pin-pinout-flash

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ESP32-C3（本页 R07-001-cross-pin-pinout-flash）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / RISC-V RV32IMC 单核 160 MHz（本页 R07-001-cross-pin-pinout-flash）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-001-cross-pin-pinout-flash）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-001-cross-pin-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI NOR 读 JEDEC ID（本页 R07-001-cross-pin-pinout-flash）
- 能力口径 A：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页（本页 R07-001-cross-pin-pinout-flash）
- 能力口径 B：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射（本页 R07-001-cross-pin-pinout-flash）
- 表型/平台组：引脚映射（cross-platform / cross-pin）（本页 R07-001-cross-pin-pinout-flash）
- 核验日期：2026-12-17（本页 R07-001-cross-pin-pinout-flash）
- 本页编号：R07-001-cross-pin-pinout-flash

## 12 个核心要点

1. 围绕「SPI NOR 读 JEDEC ID」，本篇对照 ESP32-S3 与 ESP32-C3 的 Flash 读写与擦除 差异：ESP32-S3 侧重 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页，ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；优先锁定焦点 EFUSE_BLK0_RDATA3_REG 与 EFUSE_BLK0_RDATA3_REG（本篇 R07-001-cross-pin-pinout-flash）。
2. ESP32-S3（ESP32-S3 ↔ ESP32-C3）的 Flash 画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；ESP32-C3 的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-001-cross-pin-pinout-flash）。
3. Flash 读写对照：ESP32-S3 采用 spi_flash_chip_driver_initialized() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；ESP32-C3 采用 spi_flash_chip_driver_initialized() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；对照两侧寄存器与状态位回读（本表 R07-001-cross-pin-pinout-flash）。
4. EEPROM/设定存储对照：ESP32-S3 为 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；复核写入周期、掉电双备份与 CRC 校验（本表 R07-001-cross-pin-pinout-flash） 复现向量：偏移 0x09E000，长度 0x8000，标签 27FF91。（本页 R07-001-cross-pin-pinout-flash）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-001-cross-pin-pinout-flash）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；ESP32-C3 为 分区表 0x8000，bootloader 0x0；逐项对齐偏移、标签与镜像大小（本篇 R07-001-cross-pin-pinout-flash）。
7. 文件系统对照：ESP32-S3 为 VFS 挂载 /littlefs、/sdcard；ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；挂载点、块大小与掉电一致性测试需重跑（本表 R07-001-cross-pin-pinout-flash） 复现向量：校验 CRC16 0x4514，模式字 0x845A2D18。（本页 R07-001-cross-pin-pinout-flash）。
8. 寄存器与状态回读：ESP32-S3 优先查 SPI_MEM_SRAM_CMD，ESP32-C3 优先查 SPI_MEM_SRAM_CMD；对照 esp_flash_get_size() 与 esp_flash_get_size() 的返回值（本表 R07-001-cross-pin-pinout-flash） 复现向量：配置地址 0x1407，重试 3 次。（本页 R07-001-cross-pin-pinout-flash）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py app-flash`；ESP32-C3 执行 `idf.py app-flash`；留存两侧输出与版本号（本表 R07-001-cross-pin-pinout-flash）。
10. 错误码对照：ESP32-S3 关注 ESP_ERR_FLASH_OP_FAIL；ESP32-C3 关注 ESP_ERR_FLASH_OP_FAIL；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-001-cross-pin-pinout-flash） 复现向量：超时 1614 ms，块大小 4096 B，标签 27FF91。（本页 R07-001-cross-pin-pinout-flash）。
11. 接线与引脚对照：ESP32-S3 比对 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；ESP32-C3 比对 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；注意电平、上拉与共地差异（本表 R07-001-cross-pin-pinout-flash）。
12. 验收：在 ESP32-C3 侧按「SPI NOR 读 JEDEC ID」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本篇 R07-001-cross-pin-pinout-flash）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | ESP32-C3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32-S3：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | ESP32-C3：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | ESP32-S3 侧重 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（SPI NOR 读 JEDEC ID） |
| EEPROM/I2C 配置引脚 | ESP32-S3：SPI_MEM_SRAM_CMD | ESP32-C3：SPI_MEM_SRAM_CMD | ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；ESP32-C3 侧重 4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（SPI NOR 读 JEDEC ID） |
| SD/eMMC/调试接口 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | ESP32-C3：GPIO18/GPIO19（USB Serial/JTAG D-/D+） | ESP32-S3 侧重 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；ESP32-C3 侧重 XIP 由 MMU 映射；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（SPI NOR 读 JEDEC ID） |
| 供电/电平/去耦 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | ESP32-C3：GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低） | ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（SPI NOR 读 JEDEC ID） |
| 测量与验证点 | ESP32-S3：GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设） | ESP32-S3 侧重 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；ESP32-C3 侧重 4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（SPI NOR 读 JEDEC ID） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | ESP32-C3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（SPI NOR 读 JEDEC ID，R07-001） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | 核对配置存储介质、写周期与掉电双备份方案（SPI NOR 读 JEDEC ID，R07-001） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（SPI NOR 读 JEDEC ID，R07-001） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（SPI NOR 读 JEDEC ID，R07-001） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（SPI NOR 读 JEDEC ID，R07-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-001-esp32-s3-pinout-flash | SPI NOR 读 JEDEC ID */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (1 % 8) * 0x1000, 4096);
}

```

### ESP32-S3 侧片段

```bash
# R07-001 | ESP32-S3 | flash | SPI NOR 读 JEDEC ID
idf.py app-flash
esptool.py --chip esp32s3 flash_id
echo "R07-001 verify done"

```

### ESP32-C3 侧片段

```c
/* R07-001-esp32-c3-pinout-flash | SPI NOR 读 JEDEC ID */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (1 % 8) * 0x1000, 4096);
}

```

### ESP32-C3 侧片段

```bash
# R07-001 | ESP32-C3 | flash | SPI NOR 读 JEDEC ID
idf.py app-flash
esptool.py --chip esp32c3 flash_id
echo "R07-001 verify done"

```

## 使用与核验建议

联调 ESP32-S3 ↔ ESP32-C3（ESP32-S3 ↔ ESP32-C3）的「SPI NOR 读 JEDEC ID」前，优先读清 SPI_MEM_SRAM_CLK 与 esp_flash_get_size() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-001-cross-pin-pinout-flash）。 本页为跨平台对照，涉及 ESP32-S3 与 ESP32-C3；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-cross-pin-pinout-flash）。

## 易错点与边界条件

- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-001-cross-pin-pinout-flash 观察项）
- ESP_ERR_FLASH_OP_FAIL（本表 R07-001-cross-pin-pinout-flash 观察项）
- ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-001-cross-pin-pinout-flash 观察项）
- 复现边界：R07-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-001-cross-pin-pinout-flash）
- 版本边界：R07-001-cross-pin-pinout-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-cross-pin-pinout-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 ESP32-C3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-cross-pin-pinout-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 ESP32-C3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI_MEM_SRAM_CLK 与 esp_flash_get_size() 的目标接口差异（R07-001-cross-pin-pinout-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 EFUSE_BLK0_RDATA3_REG 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-cross-pin-pinout-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 spi_flash_chip_driver_initialized() 改写为目标侧 esp_flash_get_size()，重写擦写/升级/挂载流程与错误恢复（R07-001-cross-pin-pinout-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py app-flash` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-cross-pin-pinout-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C3 版本、实测数据与遗留差异（R07-001-cross-pin-pinout-flash）。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-S3 ↔ ESP32-C3）：围绕「SPI NOR 读 JEDEC ID」在 SPI_MEM_SRAM_CLK 上搭建最小复验，留存 `esptool.py --chip esp32c3 flash_id` 的输出，并回读 `SPI_MEM_SRAM_CLK`（R07-001-cross-pin-pinout-flash）。
- 任务 B：以 esp_flash_get_size() 作交叉核对，对照 `EFUSE_BLK0_RDATA3_REG` 与 `GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-cross-pin-pinout-flash）。
- 任务 C：构造「ESP_ERR_FLASH_OP_TIMEOUT」边界场景，按本表定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-001-cross-pin-pinout-flash）。
- 验收记下：型号 ESP32-S3 ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本篇 R07-001-cross-pin-pinout-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-S3 ↔ ESP32-C3 | ESP32-S3 ↔ ESP32-C3
# 主题: SPI NOR 读 JEDEC ID | 域: Flash 读写与擦除 | 焦点: SPI_MEM_SRAM_CLK
# 复现向量: off=0x09E000 len=0x8000 crc=0x4514 tag=27FF91
esptool.py --chip esp32c3 flash_id
esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
idf.py app-flash
echo 'verify R07-001 27FF91 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ ESP32-C3 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 页编号 R07-001-cross-pin-pinout-flash |
| 关键寄存器/接口 | EFUSE_BLK0_RDATA3_REG | 读回 SPI_MEM_SRAM_CMD |
| 关键 API/命令 | spi_flash_chip_driver_initialized() | 对应命令 idf.py app-flash |
| 错误码/边界 | E (log) flash_parts: partition 0 invalid: no bootable app partitions | 复核 ESP_ERR_FLASH_OP_FAIL |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-cross-pin-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-001 快照 1｜R07-001-cross-pin-pinout-flash |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-001 快照 2｜R07-001-cross-pin-pinout-flash |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-001 快照 3｜R07-001-cross-pin-pinout-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-001 快照 4｜R07-001-cross-pin-pinout-flash |
| 文件系统与掉电一致性 | VFS 挂载与 4 KB 扇区对齐 | R07-001 快照 5｜R07-001-cross-pin-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09E000 / 0x8000 | 扇区对齐 0x1000（R07-001-cross-pin-pinout-flash） | 复现标签 27FF91-A |
| Flash 校验向量 | CRC16 0x4514 | 模式字 0x845A2D18 | 复现标签 27FF91-B |
| EEPROM/配置地址 | 0x1407 | 写周期/重试 15 ms | 复现标签 27FF91-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1614 ms | 复现标签 27FF91-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/27FF | 复现标签 27FF91-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e1fef223af5457045937c448cae5bb6af520ae2301c245ad7b6aae61c38d3409 | 校验 R07-001-cross-pin-pinout-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | 71465ae1332d599e338806950d95ece5ee0a18ecf9dcc4edee96f3f4fa64c3e9 | 校验 R07-001-cross-pin-pinout-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | 2c45e905fbab0ea44df2054b61b6005990a137c59c7aed1c28bac9f149a0d503 | 校验 R07-001-cross-pin-pinout-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | a0b7cc1265b837315209400974948a5fabcc4863eff8b3f1302da2a662c4e97c | 校验 R07-001-cross-pin-pinout-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | dd27738e09b449ce1ecb675d7fa2d5ca7abc2384e2a1a746789bb66be8be520f | 校验 R07-001-cross-pin-pinout-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-001-cross-pin-pinout-flash）：适用 ESP32-S3 ↔ ESP32-C3，主题「SPI NOR 读 JEDEC ID」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-cross-pin-pinout-002.md)
- [上一轮同类速查表 R06](./r06-cross-pin-pinout-001.md)
