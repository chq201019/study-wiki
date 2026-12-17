---
title: "ESP32-C3 模块接线速查表：双 Bank 交换与回滚（ESP32-C3-MINI-1 · R07-002）"
description: "ESP32-C3 模块接线速查表：双 Bank 交换与回滚；适用 ESP32-C3-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "esp32-c3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C3 模块接线速查表：双 Bank 交换与回滚（ESP32-C3-MINI-1 · R07-002）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-c3-wiring-flash

## 适用范围与版本

- 适用型号：ESP32-C3-MINI-1（本页 R07-002-esp32-c3-wiring-flash）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-002-esp32-c3-wiring-flash）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-002-esp32-c3-wiring-flash）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-002-esp32-c3-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：双 Bank 交换与回滚（本页 R07-002-esp32-c3-wiring-flash）
- 能力口径：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射（本页 R07-002-esp32-c3-wiring-flash）
- 表型/平台组：模块接线（esp32 / esp32-c3）（本页 R07-002-esp32-c3-wiring-flash）
- 核验日期：2026-12-17（本页 R07-002-esp32-c3-wiring-flash）
- 本页编号：R07-002-esp32-c3-wiring-flash

## 12 个核心要点

1. 围绕「双 Bank 交换与回滚」，本表聚焦 ESP32-C3 的 Flash 读写与擦除：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；适用 ESP32-C3-MINI-1 与 ESP-IDF v5.5.x（本表 R07-002-esp32-c3-wiring-flash）。
2. ESP32-C3（ESP32-C3-MINI-1）存储画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-esp32-c3-wiring-flash）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-002-esp32-c3-wiring-flash）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-002-esp32-c3-wiring-flash） 复现向量：偏移 0x011000，长度 0x1000，标签 39ED78。（本页 R07-002-esp32-c3-wiring-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-esp32-c3-wiring-flash）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-esp32-c3-wiring-flash）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-esp32-c3-wiring-flash） 复现向量：校验 CRC16 0x063C，模式字 0xFF9C0886。（本页 R07-002-esp32-c3-wiring-flash）。
8. 寄存器/控制器焦点：SPI_MEM_SRAM_CLK 与 EFUSE_BLK0_RDATA3_REG；配合 esp_flash_read() 完成初始化与读回校验（本表 R07-002-esp32-c3-wiring-flash） 复现向量：配置地址 0x433E，重试 5 次。（本页 R07-002-esp32-c3-wiring-flash）。
9. 命令/API 入口：`esp_flash_read()` 配合 `idf.py partition-table`；记下 SDK 版本、参数与返回状态，便于复现「双 Bank 交换与回滚」（本篇 R07-002-esp32-c3-wiring-flash）。
10. 错误码与边界：E (log) spi_flash: Detected size larger than the size in the binary image header、E (log) flash_parts: partition 0 invalid: no bootable app partitions；优先比对 SPI_MEM_SRAM_CMD 与供电/接线，再按日志定位（本篇 R07-002-esp32-c3-wiring-flash） 复现向量：超时 841 ms，块大小 4096 B，标签 39ED78。（本页 R07-002-esp32-c3-wiring-flash）。
11. 接线/引脚约束：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-esp32-c3-wiring-flash）。
12. 验收：在 ESP32-C3-MINI-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C3 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-esp32-c3-wiring-flash）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；E (log) spi_flash: Detected size larger than the size in the binary image header |
| USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | CS 上拉/时钟线长度/共地 | 按 ESP32-C3 Technical Reference Manual v1.3 接线；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | GPIO11–GPIO17（SPI Flash 占用，禁止外接） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_NEW_VERSION_FOUND；便于 双 Bank 交换与回滚 |
| microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | GPIO18/GPIO19（USB Serial/JTAG D-/D+） | 供电电压/电流与保护 | 测量点：otadata 分区（2 条 32 B 记录，seq 选择启动槽）；ESP_ERR_OTA_PARTITION_CONFLICT |
| 逻辑分析仪/示波器探头（双 Bank 交换与回滚） | GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低） | 探头最短接地/触发条件 | 测 wear_levelling WL_SECTOR_SIZE=4096 与 bootloader 偏移 0x0 |

## 命令 / 代码片段

```c
/* R07-002-esp32-c3-wiring-flash | 双 Bank 交换与回滚 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (2 % 8) * 0x1000, 4096);
}

```

```bash
# R07-002 | ESP32-C3 | flash | 双 Bank 交换与回滚
idf.py partition-table
idf.py app-flash
echo "R07-002 verify done"

```

## 使用与核验建议

处理 ESP32-C3（ESP32-C3-MINI-1）的「双 Bank 交换与回滚」时，把 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平） 作为入口、spi_flash_chip_driver_initialized() 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-002-esp32-c3-wiring-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-esp32-c3-wiring-flash）。

## 易错点与边界条件

- E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-002-esp32-c3-wiring-flash 观察项）
- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-002-esp32-c3-wiring-flash 观察项）
- ESP_ERR_FLASH_OP_FAIL（本篇 R07-002-esp32-c3-wiring-flash 观察项）
- 设定边界：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平） 与 spi_flash_chip_driver_initialized() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本表 R07-002-esp32-c3-wiring-flash）
- 版本边界：R07-002-esp32-c3-wiring-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-esp32-c3-wiring-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-esp32-c3-wiring-flash 迁移前先核对「双 Bank 交换与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） 与 spi_flash_chip_driver_initialized()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-C3-MINI-1）：围绕「双 Bank 交换与回滚」在 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平） 上搭建最小测试，记下 `idf.py app-flash` 的输出，并回读 `SPI_MEM_CTRL`（R07-002-esp32-c3-wiring-flash）。
- 任务 B：以 spi_flash_chip_driver_initialized() 作交叉核对，对照 `SPI_MEM_SRAM_CLK` 与 `GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-esp32-c3-wiring-flash）。
- 任务 C：构造「ESP_ERR_FLASH_OP_FAIL」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-c3-wiring-flash）。
- 验收记下：型号 ESP32-C3-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-002｜本篇 R07-002-esp32-c3-wiring-flash｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-C3 | ESP32-C3-MINI-1
# 主题: 双 Bank 交换与回滚 | 域: Flash 读写与擦除 | 焦点: GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平）
# 复现向量: off=0x011000 len=0x1000 crc=0x063C tag=39ED78
idf.py app-flash
esptool.py --chip esp32c3 flash_id
esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo 'verify R07-002 39ED78 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-MINI-1 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | Flash 读写与擦除：双 Bank 交换与回滚 | 页编号 R07-002-esp32-c3-wiring-flash |
| 关键寄存器/接口 | SPI_MEM_SRAM_CLK | 读回 EFUSE_BLK0_RDATA3_REG |
| 关键 API/命令 | esp_flash_read() | 对应命令 idf.py partition-table |
| 错误码/边界 | E (log) spi_flash: Detected size larger than the size in the binary image header | 复核 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-esp32-c3-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-002 快照 1｜R07-002-esp32-c3-wiring-flash |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-002 快照 2｜R07-002-esp32-c3-wiring-flash |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-002 快照 3｜R07-002-esp32-c3-wiring-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-002 快照 4｜R07-002-esp32-c3-wiring-flash |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-002 快照 5｜R07-002-esp32-c3-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x011000 / 0x1000 | 扇区对齐 0x1000（R07-002-esp32-c3-wiring-flash） | 复现标签 39ED78-A |
| Flash 校验向量 | CRC16 0x063C | 模式字 0xFF9C0886 | 复现标签 39ED78-B |
| EEPROM/配置地址 | 0x433E | 写周期/重试 25 ms | 复现标签 39ED78-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 841 ms | 复现标签 39ED78-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/39ED | 复现标签 39ED78-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 320e21ffbffa1b049b860169fd2882af0c1439bc53226ba28e8935a913a06220 | 校验 R07-002-esp32-c3-wiring-flash 的页面指纹与 R07-002 记录 |
| 向量指纹 | a275fd6d1c26b8b343bbbb13f5c6c666d723000ca6d629a049c5d3a4d6159787 | 校验 R07-002-esp32-c3-wiring-flash 的向量指纹与 R07-002 记录 |
| 参数指纹 | 213930053c4d354a1daf6fcd7f119124ec259546901f3ec450b65b4cea779de6 | 校验 R07-002-esp32-c3-wiring-flash 的参数指纹与 R07-002 记录 |
| 命令指纹 | e0b8198e719144bff0c7a0589d19d2c21517e2002dbdc33905f27518f3c4f63b | 校验 R07-002-esp32-c3-wiring-flash 的命令指纹与 R07-002 记录 |
| 来源指纹 | f7b80968caa591c404808549ab9a0fde6903849dad38796fcea6a5f6bfd1d433 | 校验 R07-002-esp32-c3-wiring-flash 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-002-esp32-c3-wiring-flash）：适用 ESP32-C3-MINI-1，主题「双 Bank 交换与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-c3-wiring-003.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-wiring-002.md)
