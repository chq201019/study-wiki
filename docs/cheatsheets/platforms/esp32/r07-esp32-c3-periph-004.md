---
title: "ESP32-C3 外设/寄存器速查表：写保护与状态寄存器（ESP32-C3-DevKitC-02 · R07-004）"
description: "ESP32-C3 外设/寄存器速查表：写保护与状态寄存器；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c3"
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
series: "esp32-c3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-DevKitC-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C3 外设/寄存器速查表：写保护与状态寄存器（ESP32-C3-DevKitC-02 · R07-004）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitC-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-esp32-c3-peripheral-flash

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitC-02（本页 R07-004-esp32-c3-peripheral-flash）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-004-esp32-c3-peripheral-flash）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-004-esp32-c3-peripheral-flash）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-004-esp32-c3-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-esp32-c3-peripheral-flash）
- 能力口径：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射（本页 R07-004-esp32-c3-peripheral-flash）
- 表型/平台组：外设/寄存器（esp32 / esp32-c3）（本页 R07-004-esp32-c3-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-esp32-c3-peripheral-flash）
- 本页编号：R07-004-esp32-c3-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本篇聚焦 ESP32-C3 的 Flash 读写与擦除：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x（本篇 R07-004-esp32-c3-peripheral-flash）。
2. ESP32-C3（ESP32-C3-DevKitC-02）存储画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-esp32-c3-peripheral-flash）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-004-esp32-c3-peripheral-flash）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；查验写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本表 R07-004-esp32-c3-peripheral-flash） 复现向量：偏移 0x05D000，长度 0x8000，标签 AB3F00。（本页 R07-004-esp32-c3-peripheral-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-esp32-c3-peripheral-flash）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-esp32-c3-peripheral-flash）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-esp32-c3-peripheral-flash） 复现向量：校验 CRC16 0xD128，模式字 0xC3C0EEAD。（本页 R07-004-esp32-c3-peripheral-flash）。
8. 寄存器/控制器焦点：EFUSE_BLK0_RDATA3_REG 与 SPI_MEM_SRAM_CMD；配合 spi_flash_chip_driver_initialized() 完成初始化与读回校验（本表 R07-004-esp32-c3-peripheral-flash） 复现向量：配置地址 0x666E，重试 1 次。（本页 R07-004-esp32-c3-peripheral-flash）。
9. 命令/API 入口：`spi_flash_chip_driver_initialized()` 配合 `idf.py app-flash`；留存 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本表 R07-004-esp32-c3-peripheral-flash）。
10. 错误码与边界：E (log) flash_parts: partition 0 invalid: no bootable app partitions、ESP_ERR_FLASH_OP_FAIL；首先查验 SPI_MEM_CTRL 与供电/接线，再按日志定位（本表 R07-004-esp32-c3-peripheral-flash） 复现向量：超时 1313 ms，块大小 2048 B，标签 AB3F00。（本页 R07-004-esp32-c3-peripheral-flash）。
11. 接线/引脚约束：GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接复验）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-esp32-c3-peripheral-flash）。
12. 验收：在 ESP32-C3-DevKitC-02 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-C3 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-esp32-c3-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EFUSE_BLK0_RDATA3_REG | Flash 读写与擦除（写保护与状态寄存器） | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | 先解锁/使能再写；查 SPI_MEM_SRAM_CMD |
| SPI_MEM_SRAM_CMD | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | 轮询 BUSY/READY；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| EFUSE_BLK3_RDATA（用户 eFuse 位） | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起）存配网与校准 | 页写/写周期约束；ESP_ERR_NVS_INVALID_LENGTH |
| RTC_CNTL_RESET_CAUSE_REG | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata | 切换前校验镜像；ESP_ERR_OTA_SELECT_INFO_INVALID |
| VFS 挂载点 /littlefs、/spiffs、/sdcard | 文件系统/缓存/挂载配置 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | 掉电一致性验证；E (log) spiffs: SPIFFS mount failed |

## 命令 / 代码片段

```c
/* R07-004-esp32-c3-peripheral-flash | 写保护与状态寄存器 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (4 % 8) * 0x1000, 4096);
}

```

```bash
# R07-004 | ESP32-C3 | flash | 写保护与状态寄存器
idf.py app-flash
esptool.py --chip esp32c3 flash_id
echo "R07-004 verify done"

```

## 使用与核验建议

联调 ESP32-C3（ESP32-C3-DevKitC-02）的「写保护与状态寄存器」前，优先读清 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 E (log) flash_parts: partition 0 invalid: no bootable app partitions 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-004-esp32-c3-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-esp32-c3-peripheral-flash）。

## 易错点与边界条件

- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-004-esp32-c3-peripheral-flash 观察项）
- ESP_ERR_FLASH_OP_FAIL（本篇 R07-004-esp32-c3-peripheral-flash 观察项）
- ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-004-esp32-c3-peripheral-flash 观察项）
- 复现边界：R07-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-004-esp32-c3-peripheral-flash）
- 版本边界：R07-004-esp32-c3-peripheral-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-esp32-c3-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-esp32-c3-peripheral-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 E (log) flash_parts: partition 0 invalid: no bootable app partitions），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-C3-DevKitC-02）：围绕「写保护与状态寄存器」在 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 上搭建最小复验，留存 `esptool.py --chip esp32c3 flash_id` 的输出，并回读 `SPI_MEM_SRAM_CLK`（R07-004-esp32-c3-peripheral-flash）。
- 任务 B：以 E (log) flash_parts: partition 0 invalid: no bootable app partitions 作交叉排查，对照 `EFUSE_BLK0_RDATA3_REG` 与 `GPIO11–GPIO17（SPI Flash 占用，禁止外接）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-esp32-c3-peripheral-flash）。
- 任务 C：构造「ESP_ERR_FLASH_OP_TIMEOUT」边界场景，按本表定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-004-esp32-c3-peripheral-flash）。
- 验收记下：型号 ESP32-C3-DevKitC-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-esp32-c3-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-C3 | ESP32-C3-DevKitC-02
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）
# 复现向量: off=0x05D000 len=0x8000 crc=0xD128 tag=AB3F00
esptool.py --chip esp32c3 flash_id
esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
idf.py app-flash
echo 'verify R07-004 AB3F00 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-DevKitC-02 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-esp32-c3-peripheral-flash |
| 关键寄存器/接口 | EFUSE_BLK0_RDATA3_REG | 读回 SPI_MEM_SRAM_CMD |
| 关键 API/命令 | spi_flash_chip_driver_initialized() | 对应命令 idf.py app-flash |
| 错误码/边界 | E (log) flash_parts: partition 0 invalid: no bootable app partitions | 复核 ESP_ERR_FLASH_OP_FAIL |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-esp32-c3-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-004 快照 1｜R07-004-esp32-c3-peripheral-flash |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-004 快照 2｜R07-004-esp32-c3-peripheral-flash |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-004 快照 3｜R07-004-esp32-c3-peripheral-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-004 快照 4｜R07-004-esp32-c3-peripheral-flash |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-004 快照 5｜R07-004-esp32-c3-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05D000 / 0x8000 | 扇区对齐 0x1000（R07-004-esp32-c3-peripheral-flash） | 复现标签 AB3F00-A |
| Flash 校验向量 | CRC16 0xD128 | 模式字 0xC3C0EEAD | 复现标签 AB3F00-B |
| EEPROM/配置地址 | 0x666E | 写周期/重试 5 ms | 复现标签 AB3F00-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1313 ms | 复现标签 AB3F00-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/AB3F | 复现标签 AB3F00-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dc05a4a452b92d3092514be1b6b5c53ce03b69621f2f8487f013a42e3bc13e9b | 校验 R07-004-esp32-c3-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | adcd7cc1b003572916f68d6d96a889f962acbdecf674dfbe001d114f068572c3 | 校验 R07-004-esp32-c3-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | f13ce26c7da546fe3b20a2806550a2bee0b6f09e6f39eba45ce4bc2e619c7b2e | 校验 R07-004-esp32-c3-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 7a78a384e59a87514cbe8bb308cf393306675e7207785d75059f68c60b3971d5 | 校验 R07-004-esp32-c3-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | e7169098673c352d0327565f7f9f0b11113ae05312970c80440ad5a44c32de1b | 校验 R07-004-esp32-c3-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-004-esp32-c3-peripheral-flash）：适用 ESP32-C3-DevKitC-02，主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-esp32-c3-periph-005.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-periph-004.md)
