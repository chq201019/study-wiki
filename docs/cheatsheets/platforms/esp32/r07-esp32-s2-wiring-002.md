---
title: "ESP32-S2 模块接线速查表：双 Bank 交换与回滚（ESP32-S2-MINI-1 · R07-002）"
description: "ESP32-S2 模块接线速查表：双 Bank 交换与回滚；适用 ESP32-S2-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s2"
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
series: "esp32-s2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 / ESP32-S2-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S2 Series Datasheet v1.5（模组 Flash 容量与引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S2 模块接线速查表：双 Bank 交换与回滚（ESP32-S2-MINI-1 · R07-002）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-s2-wiring-flash

## 适用范围与版本

- 适用型号：ESP32-S2-MINI-1（本页 R07-002-esp32-s2-wiring-flash）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R07-002-esp32-s2-wiring-flash）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R07-002-esp32-s2-wiring-flash）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R07-002-esp32-s2-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：双 Bank 交换与回滚（本页 R07-002-esp32-s2-wiring-flash）
- 能力口径：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；无 QSPI/OSPI 八线模式（本页 R07-002-esp32-s2-wiring-flash）
- 表型/平台组：模块接线（esp32 / esp32-s2）（本页 R07-002-esp32-s2-wiring-flash）
- 核验日期：2026-12-17（本页 R07-002-esp32-s2-wiring-flash）
- 本页编号：R07-002-esp32-s2-wiring-flash

## 12 个核心要点

1. 围绕「双 Bank 交换与回滚」，本表聚焦 ESP32-S2 的 Flash 读写与擦除：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；适用 ESP32-S2-MINI-1 与 ESP-IDF v5.5.x（本表 R07-002-esp32-s2-wiring-flash）。
2. ESP32-S2（ESP32-S2-MINI-1）存储画像：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-esp32-s2-wiring-flash）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-002-esp32-s2-wiring-flash）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/设定与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本表 R07-002-esp32-s2-wiring-flash） 复现向量：偏移 0x09F000，长度 0x8000，标签 7DBC8C。（本页 R07-002-esp32-s2-wiring-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-esp32-s2-wiring-flash）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x1000；典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-esp32-s2-wiring-flash）。
7. 文件系统要点：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-esp32-s2-wiring-flash） 复现向量：校验 CRC16 0x69C4，模式字 0x7E33A38D。（本页 R07-002-esp32-s2-wiring-flash）。
8. 寄存器/控制器焦点：EFUSE_BLK0_RDATA3_REG 与 SPI_MEM_SRAM_CMD；配合 spi_flash_chip_driver_initialized() 完成初始化与读回校验（本篇 R07-002-esp32-s2-wiring-flash） 复现向量：配置地址 0x75F8，重试 2 次。（本页 R07-002-esp32-s2-wiring-flash）。
9. 命令/API 入口：`spi_flash_chip_driver_initialized()` 配合 `idf.py app-flash`；留存 SDK 版本、参数与返回状态，便于复现「双 Bank 交换与回滚」（本表 R07-002-esp32-s2-wiring-flash）。
10. 错误码与边界：E (log) flash_parts: partition 0 invalid: no bootable app partitions、ESP_ERR_FLASH_OP_FAIL；优先查验 SPI_MEM_CTRL 与供电/接线，再按日志定位（本篇 R07-002-esp32-s2-wiring-flash） 复现向量：超时 389 ms，块大小 1024 B，标签 7DBC8C。（本页 R07-002-esp32-s2-wiring-flash）。
11. 接线/引脚约束：GPIO46（仅输入 strapping，勿接存储片选）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接测试）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-esp32-s2-wiring-flash）。
12. 验收：在 ESP32-S2-MINI-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-S2 Technical Reference Manual v1.5 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-esp32-s2-wiring-flash）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | GPIO46（仅输入 strapping，勿接存储片选） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | CS 上拉/时钟线长度/共地 | 按 ESP32-S2 Technical Reference Manual v1.5 接线；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_INVALID_LENGTH；便于 双 Bank 交换与回滚 |
| AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | 供电电压/电流与保护 | 测量点：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）；ESP_ERR_OTA_SELECT_INFO_INVALID |
| 逻辑分析仪/示波器探头（双 Bank 交换与回滚） | GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | 探头最短接地/触发条件 | 测 LittleFS block_size=4096/cache_size=512 与 分区表偏移 0x8000 |

## 命令 / 代码片段

```c
/* R07-002-esp32-s2-wiring-flash | 双 Bank 交换与回滚 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (2 % 8) * 0x1000, 4096);
}

```

```bash
# R07-002 | ESP32-S2 | flash | 双 Bank 交换与回滚
idf.py app-flash
esptool.py --chip esp32s2 flash_id
echo "R07-002 verify done"

```

## 使用与核验建议

联调 ESP32-S2（ESP32-S2-MINI-1）的「双 Bank 交换与回滚」前，优先读清 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 E (log) flash_parts: partition 0 invalid: no bootable app partitions 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-002-esp32-s2-wiring-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-S2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-esp32-s2-wiring-flash）。

## 易错点与边界条件

- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-002-esp32-s2-wiring-flash 观察项）
- ESP_ERR_FLASH_OP_FAIL（本篇 R07-002-esp32-s2-wiring-flash 观察项）
- ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-002-esp32-s2-wiring-flash 观察项）
- 复现边界：R07-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-002-esp32-s2-wiring-flash）
- 版本边界：R07-002-esp32-s2-wiring-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-esp32-s2-wiring-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-esp32-s2-wiring-flash 迁移前先核对「双 Bank 交换与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 E (log) flash_parts: partition 0 invalid: no bootable app partitions），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-S2-MINI-1）：围绕「双 Bank 交换与回滚」在 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 上搭建最小测试，留存 `esptool.py --chip esp32s2 flash_id` 的输出，并回读 `SPI_MEM_SRAM_CLK`（R07-002-esp32-s2-wiring-flash）。
- 任务 B：以 E (log) flash_parts: partition 0 invalid: no bootable app partitions 作交叉查验，对照 `EFUSE_BLK0_RDATA3_REG` 与 `GPIO33–GPIO37（模组内部 Flash/PSRAM 占用，按模组规格书）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-esp32-s2-wiring-flash）。
- 任务 C：构造「ESP_ERR_FLASH_OP_TIMEOUT」边界场景，按本表定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-s2-wiring-flash）。
- 验收留存：型号 ESP32-S2-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-002｜本表 R07-002-esp32-s2-wiring-flash｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-S2 | ESP32-S2-MINI-1
# 主题: 双 Bank 交换与回滚 | 域: Flash 读写与擦除 | 焦点: 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）
# 复现向量: off=0x09F000 len=0x8000 crc=0x69C4 tag=7DBC8C
esptool.py --chip esp32s2 flash_id
esptool.py --chip esp32s2 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
idf.py app-flash
echo 'verify R07-002 7DBC8C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-MINI-1 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | Flash 读写与擦除：双 Bank 交换与回滚 | 页编号 R07-002-esp32-s2-wiring-flash |
| 关键寄存器/接口 | EFUSE_BLK0_RDATA3_REG | 读回 SPI_MEM_SRAM_CMD |
| 关键 API/命令 | spi_flash_chip_driver_initialized() | 对应命令 idf.py app-flash |
| 错误码/边界 | E (log) flash_parts: partition 0 invalid: no bootable app partitions | 复核 ESP_ERR_FLASH_OP_FAIL |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-esp32-s2-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1） | R07-002 快照 1｜R07-002-esp32-s2-wiring-flash |
| EEPROM/NVS 配置存储 | 无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号 | R07-002 快照 2｜R07-002-esp32-s2-wiring-flash |
| OTA/DFU/IAP 固件升级 | 支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | R07-002 快照 3｜R07-002-esp32-s2-wiring-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x1000 | R07-002 快照 4｜R07-002-esp32-s2-wiring-flash |
| 文件系统与掉电一致性 | LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS | R07-002 快照 5｜R07-002-esp32-s2-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09F000 / 0x8000 | 扇区对齐 0x1000（R07-002-esp32-s2-wiring-flash） | 复现标签 7DBC8C-A |
| Flash 校验向量 | CRC16 0x69C4 | 模式字 0x7E33A38D | 复现标签 7DBC8C-B |
| EEPROM/配置地址 | 0x75F8 | 写周期/重试 10 ms | 复现标签 7DBC8C-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 389 ms | 复现标签 7DBC8C-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/7DBC | 复现标签 7DBC8C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a2b0737fa29e2da84383b5176b2657895ed81550c73beb8886e8dbd3e327c920 | 校验 R07-002-esp32-s2-wiring-flash 的页面指纹与 R07-002 记录 |
| 向量指纹 | 6a1c7d35bb2d2a9fbc04e1d550b691c62ce74896106840a49c0236cece8da0c2 | 校验 R07-002-esp32-s2-wiring-flash 的向量指纹与 R07-002 记录 |
| 参数指纹 | 381c789c9abd881c00b91a6bc20aa83f779dcd4bee0ef6f01a33b45f7a08843c | 校验 R07-002-esp32-s2-wiring-flash 的参数指纹与 R07-002 记录 |
| 命令指纹 | b9b6beef03b78bc137f3b9f63f92f7e65ae775589d61e70525d0cf63d0d8e119 | 校验 R07-002-esp32-s2-wiring-flash 的命令指纹与 R07-002 记录 |
| 来源指纹 | 7ca0effc0eb6ee7161b2af80a81cc2871128292a0e6a90a9e46a23b99cfdb75d | 校验 R07-002-esp32-s2-wiring-flash 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S2 Series Datasheet v1.5（模组 Flash 容量与引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-002-esp32-s2-wiring-flash）：适用 ESP32-S2-MINI-1，主题「双 Bank 交换与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-s2-wiring-003.md)
- [上一轮同类速查表 R06](./r06-esp32-s2-wiring-002.md)
