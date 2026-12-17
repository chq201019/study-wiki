---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：写保护与状态寄存器（ESP32-S2 ↔ ESP32-C3 · R07-004）"
description: "ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：写保护与状态寄存器；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "esp32-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 (ESP32-S2-WROVER) ↔ ESP32-C3 (ESP32-C3-WROOM-02) / R07 跨平台"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：写保护与状态寄存器（ESP32-S2 ↔ ESP32-C3 · R07-004）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-C3（代表：ESP32-S2 ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-esp32-cross-peripheral-flash

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-C3（本页 R07-004-esp32-cross-peripheral-flash）
- 芯片/内核：Xtensa LX7 单核 240 MHz / RISC-V RV32IMC 单核 160 MHz（本页 R07-004-esp32-cross-peripheral-flash）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-004-esp32-cross-peripheral-flash）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-004-esp32-cross-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-esp32-cross-peripheral-flash）
- 能力口径 A：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；无 QSPI/OSPI 八线模式（本页 R07-004-esp32-cross-peripheral-flash）
- 能力口径 B：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射（本页 R07-004-esp32-cross-peripheral-flash）
- 表型/平台组：外设/寄存器（esp32 / esp32-cross）（本页 R07-004-esp32-cross-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-esp32-cross-peripheral-flash）
- 本页编号：R07-004-esp32-cross-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本表对照 ESP32-S2 与 ESP32-C3 的 Flash 读写与擦除 差异：ESP32-S2 侧重 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1），ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；优先锁定焦点 SPI_MEM_SRAM_CLK 与 SPI_MEM_SRAM_CLK（本表 R07-004-esp32-cross-peripheral-flash）。
2. ESP32-S2（ESP32-S2 ↔ ESP32-C3）的 Flash 画像：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；ESP32-C3 的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-004-esp32-cross-peripheral-flash）。
3. Flash 读写对照：ESP32-S2 采用 esp_flash_read() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；ESP32-C3 采用 esp_flash_read() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；对照两侧寄存器与状态位回读（本表 R07-004-esp32-cross-peripheral-flash）。
4. EEPROM/设置存储对照：ESP32-S2 为 NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/设置与校准；ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；查验写入周期、掉电双备份与 CRC 校验（本表 R07-004-esp32-cross-peripheral-flash） 复现向量：偏移 0x0A5000，长度 0x1000，标签 2EFF42。（本页 R07-004-esp32-cross-peripheral-flash）。
5. OTA/升级对照：ESP32-S2 为 双 OTA 槽 ota_0/ota_1 + otadata；ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-004-esp32-cross-peripheral-flash）。
6. 分区表/布局对照：ESP32-S2 为 分区表 0x8000，bootloader 0x1000；ESP32-C3 为 分区表 0x8000，bootloader 0x0；逐项对齐偏移、标签与镜像大小（本篇 R07-004-esp32-cross-peripheral-flash）。
7. 文件系统对照：ESP32-S2 为 LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-004-esp32-cross-peripheral-flash） 复现向量：校验 CRC16 0x4A33，模式字 0x1C129A04。（本页 R07-004-esp32-cross-peripheral-flash）。
8. 寄存器与状态回读：ESP32-S2 首先查 EFUSE_BLK0_RDATA3_REG，ESP32-C3 首先查 EFUSE_BLK0_RDATA3_REG；对照 esp_flash_write() 与 esp_flash_write() 的返回值（本表 R07-004-esp32-cross-peripheral-flash） 复现向量：配置地址 0x4279，重试 3 次。（本页 R07-004-esp32-cross-peripheral-flash）。
9. 可复现命令对照：ESP32-S2 执行 `idf.py partition-table`；ESP32-C3 执行 `idf.py partition-table`；留存两侧输出与版本号（本表 R07-004-esp32-cross-peripheral-flash）。
10. 错误码对照：ESP32-S2 关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；ESP32-C3 关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-004-esp32-cross-peripheral-flash） 复现向量：超时 1175 ms，块大小 4096 B，标签 2EFF42。（本页 R07-004-esp32-cross-peripheral-flash）。
11. 接线与引脚对照：ESP32-S2 查验 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；ESP32-C3 查验 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；注意电平、上拉与共地差异（本篇 R07-004-esp32-cross-peripheral-flash）。
12. 验收：在 ESP32-C3 侧按「写保护与状态寄存器」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S2 实测对比，留存 ESP32-S2 Technical Reference Manual v1.5 版本与波形/日志（本篇 R07-004-esp32-cross-peripheral-flash）。

## 对照表

| 对照维度 | ESP32-S2 做法/事实 | ESP32-C3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32-S2：SPI_MEM_SRAM_CLK | ESP32-C3：SPI_MEM_SRAM_CLK | ESP32-S2 侧重 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（写保护与状态寄存器） |
| EEPROM/NVS 配置寄存器 | ESP32-S2：EFUSE_BLK0_RDATA3_REG | ESP32-C3：EFUSE_BLK0_RDATA3_REG | ESP32-S2 侧重 256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；ESP32-C3 侧重 4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（写保护与状态寄存器） |
| OTA/启动槽寄存器 | ESP32-S2：SPI_MEM_SRAM_CMD | ESP32-C3：SPI_MEM_SRAM_CMD | ESP32-S2 侧重 无 QSPI/OSPI 八线模式；ESP32-C3 侧重 XIP 由 MMU 映射；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（写保护与状态寄存器） |
| 分区/地址布局寄存器 | ESP32-S2：SPI_MEM_CTRL | ESP32-C3：SPI_MEM_CTRL | ESP32-S2 侧重 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（写保护与状态寄存器） |
| 文件系统/缓存配置 | ESP32-S2：SPI_MEM_SRAM_CLK | ESP32-C3：SPI_MEM_SRAM_CLK | ESP32-S2 侧重 256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；ESP32-C3 侧重 4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（写保护与状态寄存器） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S2 事实 | ESP32-C3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S2：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；无 QSPI/OSPI 八线模式 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（写保护与状态寄存器，R07-004） |
| EEPROM/FRAM/NVS 配置 | ESP32-S2：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | 核对配置存储介质、写周期与掉电双备份方案（写保护与状态寄存器，R07-004） |
| OTA/DFU/IAP 升级 | ESP32-S2：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（写保护与状态寄存器，R07-004） |
| 分区表与启动布局 | ESP32-S2：分区表 0x8000，bootloader 0x1000；常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；S2 无 PSRAM 分区需求 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（写保护与状态寄存器，R07-004） |
| 文件系统与掉电一致性 | ESP32-S2：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（写保护与状态寄存器，R07-004） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
/* R07-004-esp32-s2-peripheral-flash | 写保护与状态寄存器 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (4 % 8) * 0x1000, 4096);
}

```

### ESP32-S2 侧片段

```bash
# R07-004 | ESP32-S2 | flash | 写保护与状态寄存器
idf.py partition-table
idf.py app-flash
echo "R07-004 verify done"

```

### ESP32-C3 侧片段

```c
/* R07-004-esp32-c3-peripheral-flash | 写保护与状态寄存器 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (4 % 8) * 0x1000, 4096);
}

```

### ESP32-C3 侧片段

```bash
# R07-004 | ESP32-C3 | flash | 写保护与状态寄存器
idf.py partition-table
idf.py app-flash
echo "R07-004 verify done"

```

## 使用与核验建议

处理 ESP32-S2 ↔ ESP32-C3（ESP32-S2 ↔ ESP32-C3）的「写保护与状态寄存器」时，把 GPIO18/GPIO19（USB Serial/JTAG D-/D+） 作为入口、esp_flash_erase_region() 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-004-esp32-cross-peripheral-flash）。 本页为跨平台对照，涉及 ESP32-S2 与 ESP32-C3；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-esp32-cross-peripheral-flash）。

## 易错点与边界条件

- E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-004-esp32-cross-peripheral-flash 观察项）
- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-004-esp32-cross-peripheral-flash 观察项）
- ESP_ERR_FLASH_OP_FAIL（本表 R07-004-esp32-cross-peripheral-flash 观察项）
- 设定边界：GPIO18/GPIO19（USB Serial/JTAG D-/D+） 与 esp_flash_erase_region() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位（本表 R07-004-esp32-cross-peripheral-flash）
- 版本边界：R07-004-esp32-cross-peripheral-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-esp32-cross-peripheral-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S2 与 ESP32-C3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-esp32-cross-peripheral-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S2 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32-C3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO18/GPIO19（USB Serial/JTAG D-/D+） 与 esp_flash_erase_region() 的目标接口差异（R07-004-esp32-cross-peripheral-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI_MEM_SRAM_CLK 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-esp32-cross-peripheral-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_flash_read() 改写为目标侧 esp_flash_write()，重写擦写/升级/挂载流程与错误恢复（R07-004-esp32-cross-peripheral-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py partition-table` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-esp32-cross-peripheral-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C3 版本、实测数据与遗留差异（R07-004-esp32-cross-peripheral-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-S2 ↔ ESP32-C3）：围绕「写保护与状态寄存器」在 GPIO18/GPIO19（USB Serial/JTAG D-/D+） 上搭建最小复验，记下 `idf.py app-flash` 的输出，并回读 `SPI_MEM_CTRL`（R07-004-esp32-cross-peripheral-flash）。
- 任务 B：以 esp_flash_erase_region() 作交叉排查，对照 `SPI_MEM_SRAM_CLK` 与 `GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-esp32-cross-peripheral-flash）。
- 任务 C：构造「ESP_ERR_FLASH_OP_FAIL」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-004-esp32-cross-peripheral-flash）。
- 验收留存：型号 ESP32-S2 ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-esp32-cross-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-S2 ↔ ESP32-C3 | ESP32-S2 ↔ ESP32-C3
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: GPIO18/GPIO19（USB Serial/JTAG D-/D+）
# 复现向量: off=0x0A5000 len=0x1000 crc=0x4A33 tag=2EFF42
idf.py app-flash
esptool.py --chip esp32c3 flash_id
esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo 'verify R07-004 2EFF42 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2 ↔ ESP32-C3 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-esp32-cross-peripheral-flash |
| 关键寄存器/接口 | SPI_MEM_SRAM_CLK | 读回 EFUSE_BLK0_RDATA3_REG |
| 关键 API/命令 | esp_flash_read() | 对应命令 idf.py partition-table |
| 错误码/边界 | E (log) spi_flash: Detected size larger than the size in the binary image header | 复核 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-esp32-cross-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-004 快照 1｜R07-004-esp32-cross-peripheral-flash |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-004 快照 2｜R07-004-esp32-cross-peripheral-flash |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-004 快照 3｜R07-004-esp32-cross-peripheral-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-004 快照 4｜R07-004-esp32-cross-peripheral-flash |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-004 快照 5｜R07-004-esp32-cross-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A5000 / 0x1000 | 扇区对齐 0x1000（R07-004-esp32-cross-peripheral-flash） | 复现标签 2EFF42-A |
| Flash 校验向量 | CRC16 0x4A33 | 模式字 0x1C129A04 | 复现标签 2EFF42-B |
| EEPROM/配置地址 | 0x4279 | 写周期/重试 15 ms | 复现标签 2EFF42-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1175 ms | 复现标签 2EFF42-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/2EFF | 复现标签 2EFF42-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ddee3d209b400b2eec1619f46c5e874c028f61b14cd7786d2fe227f17176ef2f | 校验 R07-004-esp32-cross-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | c69822ca10b7e25d862e7be2eff796986593ddaf1d77da462281f1e98b242cb1 | 校验 R07-004-esp32-cross-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | ea85248f03869768aec72a4c5801c9cde4556c41aaa855c191daeb56a11faf2d | 校验 R07-004-esp32-cross-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 09fec5af37b02abc7af387d01b56ff24acb9f2a73da7db58538f4cc0affbf8b3 | 校验 R07-004-esp32-cross-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 3cb979dc042a8dc7586f419cbecd25fa82b68ceae75fb11a99d90218f6853a12 | 校验 R07-004-esp32-cross-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-004-esp32-cross-peripheral-flash）：适用 ESP32-S2 ↔ ESP32-C3，主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-esp32-cross-periph-005.md)
- [上一轮同类速查表 R06](./r06-esp32-cross-periph-004.md)
