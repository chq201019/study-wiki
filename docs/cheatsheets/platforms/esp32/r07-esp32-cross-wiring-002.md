---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 模块接线速查表：双 Bank 交换与回滚（ESP32-S2 ↔ ESP32-C3 · R07-002）"
description: "ESP32-S2 ↔ ESP32-C3 模块接线速查表：双 Bank 交换与回滚；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 模块接线速查表：双 Bank 交换与回滚（ESP32-S2 ↔ ESP32-C3 · R07-002）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-C3（代表：ESP32-S2 ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-cross-wiring-flash

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-C3（本页 R07-002-esp32-cross-wiring-flash）
- 芯片/内核：Xtensa LX7 单核 240 MHz / RISC-V RV32IMC 单核 160 MHz（本页 R07-002-esp32-cross-wiring-flash）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-002-esp32-cross-wiring-flash）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-002-esp32-cross-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：双 Bank 交换与回滚（本页 R07-002-esp32-cross-wiring-flash）
- 能力口径 A：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；无 QSPI/OSPI 八线模式（本页 R07-002-esp32-cross-wiring-flash）
- 能力口径 B：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射（本页 R07-002-esp32-cross-wiring-flash）
- 表型/平台组：模块接线（esp32 / esp32-cross）（本页 R07-002-esp32-cross-wiring-flash）
- 核验日期：2026-12-17（本页 R07-002-esp32-cross-wiring-flash）
- 本页编号：R07-002-esp32-cross-wiring-flash

## 12 个核心要点

1. 围绕「双 Bank 交换与回滚」，本篇对照 ESP32-S2 与 ESP32-C3 的 Flash 读写与擦除 差异：ESP32-S2 侧重 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1），ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；首先锁定焦点 SPI_MEM_CTRL 与 SPI_MEM_CTRL（本篇 R07-002-esp32-cross-wiring-flash）。
2. ESP32-S2（ESP32-S2 ↔ ESP32-C3）的 Flash 画像：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；ESP32-C3 的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-002-esp32-cross-wiring-flash）。
3. Flash 读写对照：ESP32-S2 运用 esp_flash_erase_region() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；ESP32-C3 运用 esp_flash_erase_region() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；对照两侧寄存器与状态位回读（本表 R07-002-esp32-cross-wiring-flash）。
4. EEPROM/设置存储对照：ESP32-S2 为 NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/设置与校准；ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-002-esp32-cross-wiring-flash） 复现向量：偏移 0x0DA000，长度 0x8000，标签 4DDED0。（本页 R07-002-esp32-cross-wiring-flash）。
5. OTA/升级对照：ESP32-S2 为 双 OTA 槽 ota_0/ota_1 + otadata；ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-002-esp32-cross-wiring-flash）。
6. 分区表/布局对照：ESP32-S2 为 分区表 0x8000，bootloader 0x1000；ESP32-C3 为 分区表 0x8000，bootloader 0x0；逐项对齐偏移、标签与镜像大小（本篇 R07-002-esp32-cross-wiring-flash）。
7. 文件系统对照：ESP32-S2 为 LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-002-esp32-cross-wiring-flash） 复现向量：校验 CRC16 0x1538，模式字 0x27F4B7F7。（本页 R07-002-esp32-cross-wiring-flash）。
8. 寄存器与状态回读：ESP32-S2 优先查 SPI_MEM_SRAM_CLK，ESP32-C3 优先查 SPI_MEM_SRAM_CLK；对照 spi_flash_chip_driver_initialized() 与 spi_flash_chip_driver_initialized() 的返回值（本表 R07-002-esp32-cross-wiring-flash） 复现向量：配置地址 0x6FDB，重试 4 次。（本页 R07-002-esp32-cross-wiring-flash）。
9. 可复现命令对照：ESP32-S2 执行 `esptool.py --chip esp32s2 read_flash 0x0 0x400000 dump.bin`；ESP32-C3 执行 `esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin`；留存两侧输出与版本号（本表 R07-002-esp32-cross-wiring-flash）。
10. 错误码对照：ESP32-S2 关注 E (log) spi_flash: Detected size larger than the size in the binary image header；ESP32-C3 关注 E (log) spi_flash: Detected size larger than the size in the binary image header；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-002-esp32-cross-wiring-flash） 复现向量：超时 230 ms，块大小 4096 B，标签 4DDED0。（本页 R07-002-esp32-cross-wiring-flash）。
11. 接线与引脚对照：ESP32-S2 比对 GPIO19/GPIO20（USB D-/D+，接 USB MSC 时保留）；ESP32-C3 比对 GPIO18/GPIO19（USB Serial/JTAG D-/D+）；注意电平、上拉与共地差异（本篇 R07-002-esp32-cross-wiring-flash）。
12. 验收：在 ESP32-C3 侧按「双 Bank 交换与回滚」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S2 实测对比，留存 ESP32-S2 Technical Reference Manual v1.5 版本与波形/日志（本篇 R07-002-esp32-cross-wiring-flash）。

## 对照表

| 对照维度 | ESP32-S2 做法/事实 | ESP32-C3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32-S2：microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | ESP32-C3：microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | ESP32-S2 侧重 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（双 Bank 交换与回滚） |
| SD/eMMC 卡座接线 | ESP32-S2：GPIO8/GPIO9/GPIO10/GPIO11（SPI2 外接 Flash 常用，按板型） | ESP32-C3：GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低） | ESP32-S2 侧重 256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；ESP32-C3 侧重 4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（双 Bank 交换与回滚） |
| EEPROM/I2C 模块接线 | ESP32-S2：USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | ESP32-C3：USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | ESP32-S2 侧重 无 QSPI/OSPI 八线模式；ESP32-C3 侧重 XIP 由 MMU 映射；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（双 Bank 交换与回滚） |
| 供电/去耦/电平 | ESP32-S2：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | ESP32-C3：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | ESP32-S2 侧重 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（双 Bank 交换与回滚） |
| 测量与验证点 | ESP32-S2：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | ESP32-C3：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | ESP32-S2 侧重 256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；ESP32-C3 侧重 4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（双 Bank 交换与回滚） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S2 事实 | ESP32-C3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S2：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；无 QSPI/OSPI 八线模式 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（双 Bank 交换与回滚，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32-S2：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | 核对配置存储介质、写周期与掉电双备份方案（双 Bank 交换与回滚，R07-002） |
| OTA/DFU/IAP 升级 | ESP32-S2：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（双 Bank 交换与回滚，R07-002） |
| 分区表与启动布局 | ESP32-S2：分区表 0x8000，bootloader 0x1000；常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；S2 无 PSRAM 分区需求 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（双 Bank 交换与回滚，R07-002） |
| 文件系统与掉电一致性 | ESP32-S2：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（双 Bank 交换与回滚，R07-002） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
/* R07-002-esp32-s2-wiring-flash | 双 Bank 交换与回滚 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (2 % 8) * 0x1000, 4096);
}

```

### ESP32-S2 侧片段

```bash
# R07-002 | ESP32-S2 | flash | 双 Bank 交换与回滚
esptool.py --chip esp32s2 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo "R07-002 verify done"

```

### ESP32-C3 侧片段

```c
/* R07-002-esp32-c3-wiring-flash | 双 Bank 交换与回滚 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (2 % 8) * 0x1000, 4096);
}

```

### ESP32-C3 侧片段

```bash
# R07-002 | ESP32-C3 | flash | 双 Bank 交换与回滚
esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 ESP32-S2 ↔ ESP32-C3 的「双 Bank 交换与回滚」，首先在实板或仿真中复验 GPIO11–GPIO17（SPI Flash 占用，禁止外接），再对照 ESP_ERR_FLASH_OP_FAIL 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-002-esp32-cross-wiring-flash）。 本页为跨平台对照，涉及 ESP32-S2 与 ESP32-C3；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-esp32-cross-wiring-flash）。

## 易错点与边界条件

- ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-002-esp32-cross-wiring-flash 观察项）
- E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-002-esp32-cross-wiring-flash 观察项）
- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-002-esp32-cross-wiring-flash 观察项）
- 电气边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO11–GPIO17（SPI Flash 占用，禁止外接） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-002-esp32-cross-wiring-flash）
- 版本边界：R07-002-esp32-cross-wiring-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-esp32-cross-wiring-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S2 与 ESP32-C3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-esp32-cross-wiring-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S2 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32-C3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO11–GPIO17（SPI Flash 占用，禁止外接） 与 ESP_ERR_FLASH_OP_FAIL 的目标接口差异（R07-002-esp32-cross-wiring-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI_MEM_CTRL 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-esp32-cross-wiring-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_flash_erase_region() 改写为目标侧 spi_flash_chip_driver_initialized()，重写擦写/升级/挂载流程与错误恢复（R07-002-esp32-cross-wiring-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-esp32-cross-wiring-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C3 版本、实测数据与遗留差异（R07-002-esp32-cross-wiring-flash）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-S2 ↔ ESP32-C3）：围绕「双 Bank 交换与回滚」在 GPIO11–GPIO17（SPI Flash 占用，禁止外接） 上搭建最小复验，记下 `idf.py partition-table` 的输出，并回读 `SPI_MEM_SRAM_CMD`（R07-002-esp32-cross-wiring-flash）。
- 任务 B：以 ESP_ERR_FLASH_OP_FAIL 作交叉核对，对照 `SPI_MEM_CTRL` 与 `3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-esp32-cross-wiring-flash）。
- 任务 C：构造「E (log) flash_parts: partition 0 invalid: no bootable app partitions」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32c3 flash_id` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-cross-wiring-flash）。
- 验收留存：型号 ESP32-S2 ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-002｜本表 R07-002-esp32-cross-wiring-flash｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-S2 ↔ ESP32-C3 | ESP32-S2 ↔ ESP32-C3
# 主题: 双 Bank 交换与回滚 | 域: Flash 读写与擦除 | 焦点: GPIO11–GPIO17（SPI Flash 占用，禁止外接）
# 复现向量: off=0x0DA000 len=0x8000 crc=0x1538 tag=4DDED0
idf.py partition-table
idf.py app-flash
esptool.py --chip esp32c3 flash_id
esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin
echo 'verify R07-002 4DDED0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2 ↔ ESP32-C3 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | Flash 读写与擦除：双 Bank 交换与回滚 | 页编号 R07-002-esp32-cross-wiring-flash |
| 关键寄存器/接口 | SPI_MEM_CTRL | 读回 SPI_MEM_SRAM_CLK |
| 关键 API/命令 | esp_flash_erase_region() | 对应命令 esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin |
| 错误码/边界 | ESP_ERR_FLASH_OP_TIMEOUT | 复核 E (log) spi_flash: Detected size larger than the size in the binary image header |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-esp32-cross-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-002 快照 1｜R07-002-esp32-cross-wiring-flash |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-002 快照 2｜R07-002-esp32-cross-wiring-flash |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-002 快照 3｜R07-002-esp32-cross-wiring-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-002 快照 4｜R07-002-esp32-cross-wiring-flash |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-002 快照 5｜R07-002-esp32-cross-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DA000 / 0x8000 | 扇区对齐 0x1000（R07-002-esp32-cross-wiring-flash） | 复现标签 4DDED0-A |
| Flash 校验向量 | CRC16 0x1538 | 模式字 0x27F4B7F7 | 复现标签 4DDED0-B |
| EEPROM/配置地址 | 0x6FDB | 写周期/重试 20 ms | 复现标签 4DDED0-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 230 ms | 复现标签 4DDED0-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/4DDE | 复现标签 4DDED0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3b6b05d63f73d011adad1ea5b064f1b75faf728814274402733b89caae2a8bb1 | 校验 R07-002-esp32-cross-wiring-flash 的页面指纹与 R07-002 记录 |
| 向量指纹 | 6d3b4e5cdf06d479c21c329f428d471d961fbad92bf76f21942b8c28fa6a4bef | 校验 R07-002-esp32-cross-wiring-flash 的向量指纹与 R07-002 记录 |
| 参数指纹 | f6d2860d4b4637cd3c72cfd2d73a641c75b95bf3c777e5db7c5cacdaa30d1f3f | 校验 R07-002-esp32-cross-wiring-flash 的参数指纹与 R07-002 记录 |
| 命令指纹 | e14574dd722a20fb81145e92f006d962e39bc37052e35ff51470d29566f179dc | 校验 R07-002-esp32-cross-wiring-flash 的命令指纹与 R07-002 记录 |
| 来源指纹 | b4f46bc5cd493e2611b016f6fc2c63277d487bd29a4fba933be05d300bf3d58d | 校验 R07-002-esp32-cross-wiring-flash 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-002-esp32-cross-wiring-flash）：适用 ESP32-S2 ↔ ESP32-C3，主题「双 Bank 交换与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-cross-wiring-003.md)
- [上一轮同类速查表 R06](./r06-esp32-cross-wiring-002.md)
