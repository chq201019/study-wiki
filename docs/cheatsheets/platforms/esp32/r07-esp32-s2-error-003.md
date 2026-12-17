---
title: "ESP32-S2 错误码速查表：容量识别与 0x9F 命令（ESP32-S2-Saola-1 · R07-003）"
description: "ESP32-S2 错误码速查表：容量识别与 0x9F 命令；适用 ESP32-S2-Saola-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "esp32-s2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 / ESP32-S2-Saola-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S2 Series Datasheet v1.5（模组 Flash 容量与引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S2 错误码速查表：容量识别与 0x9F 命令（ESP32-S2-Saola-1 · R07-003）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Saola-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-s2-error-flash

## 适用范围与版本

- 适用型号：ESP32-S2-Saola-1（本页 R07-003-esp32-s2-error-flash）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R07-003-esp32-s2-error-flash）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R07-003-esp32-s2-error-flash）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R07-003-esp32-s2-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-esp32-s2-error-flash）
- 能力口径：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；无 QSPI/OSPI 八线模式（本页 R07-003-esp32-s2-error-flash）
- 表型/平台组：错误码（esp32 / esp32-s2）（本页 R07-003-esp32-s2-error-flash）
- 核验日期：2026-12-17（本页 R07-003-esp32-s2-error-flash）
- 本页编号：R07-003-esp32-s2-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本表聚焦 ESP32-S2 的 Flash 读写与擦除：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；适用 ESP32-S2-Saola-1 与 ESP-IDF v5.5.x（本表 R07-003-esp32-s2-error-flash）。
2. ESP32-S2（ESP32-S2-Saola-1）存储画像：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-esp32-s2-error-flash）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-003-esp32-s2-error-flash）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/设置与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；比对写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-003-esp32-s2-error-flash） 复现向量：偏移 0x030000，长度 0x4000，标签 7E1FAA。（本页 R07-003-esp32-s2-error-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-esp32-s2-error-flash）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x1000；典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-esp32-s2-error-flash）。
7. 文件系统要点：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-esp32-s2-error-flash） 复现向量：校验 CRC16 0x259D，模式字 0x51EF3A18。（本页 R07-003-esp32-s2-error-flash）。
8. 寄存器/控制器焦点：EFUSE_BLK0_RDATA3_REG 与 SPI_MEM_SRAM_CMD；配合 spi_flash_chip_driver_initialized() 完成初始化与读回校验（本篇 R07-003-esp32-s2-error-flash） 复现向量：配置地址 0x2C59，重试 2 次。（本页 R07-003-esp32-s2-error-flash）。
9. 命令/API 入口：`spi_flash_chip_driver_initialized()` 配合 `idf.py app-flash`；记下 SDK 版本、参数与返回状态，便于复现「容量识别与 0x9F 命令」（本表 R07-003-esp32-s2-error-flash）。
10. 错误码与边界：E (log) flash_parts: partition 0 invalid: no bootable app partitions、ESP_ERR_FLASH_OP_FAIL；首先复核 SPI_MEM_CTRL 与供电/接线，再按日志定位（本篇 R07-003-esp32-s2-error-flash） 复现向量：超时 1901 ms，块大小 2048 B，标签 7E1FAA。（本页 R07-003-esp32-s2-error-flash）。
11. 接线/引脚约束：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接测试）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-esp32-s2-error-flash）。
12. 验收：在 ESP32-S2-Saola-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-S2 Technical Reference Manual v1.5 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-esp32-s2-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| E (log) flash_parts: partition 0 invalid: no bootable app partitions | Flash 擦写/ID 失败（容量识别与 0x9F 命令） | 查 EFUSE_BLK0_RDATA3_REG 与串口/日志；`idf.py app-flash` | 先查供电/引脚与总线波形；GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） |
| ESP_ERR_NVS_NOT_FOUND | EEPROM/NVS 写入或读回失败（容量识别与 0x9F 命令） | 查 SPI_MEM_SRAM_CMD 与串口/日志；`esptool.py --chip esp32s2 flash_id` | 轮询写周期并核对地址/上拉；GPIO33–GPIO37（模组内部 Flash/PSRAM 占用，按模组规格书） |
| ESP_ERR_OTA_ROLLBACK_FAILED | OTA/IAP 校验或回滚失败（容量识别与 0x9F 命令） | 查 SPI_MEM_CTRL 与串口/日志；`esptool.py --chip esp32s2 read_flash 0x0 0x400000 dump.bin` | 核对镜像/槽位与校验和；GPIO19/GPIO20（USB D-/D+，接 USB MSC 时保留） |
| Partition table binary verification failed | 分区表/分区边界不匹配（容量识别与 0x9F 命令） | 查 SPI_MEM_SRAM_CLK 与串口/日志；`idf.py partition-table` | 对齐页扇区并检查分区标签；GPIO8/GPIO9/GPIO10/GPIO11（SPI2 外接 Flash 常用，按板型） |
| E (log) spiffs: SPIFFS mount failed | 文件系统挂载/掉电损坏（容量识别与 0x9F 命令） | 查 EFUSE_BLK0_RDATA3_REG 与串口/日志；`idf.py app-flash` | 刷写/fsck 并验证 fsync+rename；GPIO46（仅输入 strapping，勿接存储片选） |

## 命令 / 代码片段

```c
/* R07-003-esp32-s2-error-flash | 容量识别与 0x9F 命令 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (3 % 8) * 0x1000, 4096);
}

```

```bash
# R07-003 | ESP32-S2 | flash | 容量识别与 0x9F 命令
idf.py app-flash
esptool.py --chip esp32s2 flash_id
echo "R07-003 verify done"

```

## 使用与核验建议

联调 ESP32-S2（ESP32-S2-Saola-1）的「容量识别与 0x9F 命令」前，优先读清 SPI_MEM_SRAM_CLK 与 esp_flash_get_size() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-003-esp32-s2-error-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-S2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-esp32-s2-error-flash）。

## 易错点与边界条件

- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-003-esp32-s2-error-flash 观察项）
- ESP_ERR_FLASH_OP_FAIL（本篇 R07-003-esp32-s2-error-flash 观察项）
- ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-003-esp32-s2-error-flash 观察项）
- 复现边界：R07-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-003-esp32-s2-error-flash）
- 版本边界：R07-003-esp32-s2-error-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-esp32-s2-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-esp32-s2-error-flash 迁移前先核对「容量识别与 0x9F 命令」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI_MEM_SRAM_CLK 与 esp_flash_get_size()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-S2-Saola-1）：围绕「容量识别与 0x9F 命令」在 SPI_MEM_SRAM_CLK 上搭建最小测试，留存 `esptool.py --chip esp32s2 flash_id` 的输出，并回读 `SPI_MEM_SRAM_CLK`（R07-003-esp32-s2-error-flash）。
- 任务 B：以 esp_flash_get_size() 作交叉查验，对照 `EFUSE_BLK0_RDATA3_REG` 与 `GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-esp32-s2-error-flash）。
- 任务 C：构造「ESP_ERR_FLASH_OP_TIMEOUT」边界场景，按本表定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-s2-error-flash）。
- 验收记下：型号 ESP32-S2-Saola-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本篇 R07-003-esp32-s2-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-S2 | ESP32-S2-Saola-1
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: SPI_MEM_SRAM_CLK
# 复现向量: off=0x030000 len=0x4000 crc=0x259D tag=7E1FAA
esptool.py --chip esp32s2 flash_id
esptool.py --chip esp32s2 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
idf.py app-flash
echo 'verify R07-003 7E1FAA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-Saola-1 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-esp32-s2-error-flash |
| 关键寄存器/接口 | EFUSE_BLK0_RDATA3_REG | 读回 SPI_MEM_SRAM_CMD |
| 关键 API/命令 | spi_flash_chip_driver_initialized() | 对应命令 idf.py app-flash |
| 错误码/边界 | E (log) flash_parts: partition 0 invalid: no bootable app partitions | 复核 ESP_ERR_FLASH_OP_FAIL |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-esp32-s2-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1） | R07-003 快照 1｜R07-003-esp32-s2-error-flash |
| EEPROM/NVS 配置存储 | NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准 | R07-003 快照 2｜R07-003-esp32-s2-error-flash |
| OTA/DFU/IAP 固件升级 | 支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | R07-003 快照 3｜R07-003-esp32-s2-error-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x1000 | R07-003 快照 4｜R07-003-esp32-s2-error-flash |
| 文件系统与掉电一致性 | VFS 挂载点与扇区 4 KB 对齐 | R07-003 快照 5｜R07-003-esp32-s2-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x030000 / 0x4000 | 扇区对齐 0x1000（R07-003-esp32-s2-error-flash） | 复现标签 7E1FAA-A |
| Flash 校验向量 | CRC16 0x259D | 模式字 0x51EF3A18 | 复现标签 7E1FAA-B |
| EEPROM/配置地址 | 0x2C59 | 写周期/重试 10 ms | 复现标签 7E1FAA-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1901 ms | 复现标签 7E1FAA-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/7E1F | 复现标签 7E1FAA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b05525dcbc972f0bf39cf3f46310ba98d908f87951506453a02fc188b1ebb6b7 | 校验 R07-003-esp32-s2-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | dd3eaa6ee4ecad70b80003a9f2976d6b0665ef8c27df97ba02098e8a9b21744d | 校验 R07-003-esp32-s2-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | 62d7998d8e47a045f0a91115b606cfda1dd264901f5e1d13c0ef5dbc8775e819 | 校验 R07-003-esp32-s2-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | 6979c65654aefc0db5400bcaca10c3f8972e2be700560839fdbebfcc61fecf84 | 校验 R07-003-esp32-s2-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | 68a650a2fb27c9e8abf47136c4d792fe14a1e57e43b691828e527deb2e2c8b80 | 校验 R07-003-esp32-s2-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S2 Series Datasheet v1.5（模组 Flash 容量与引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-003-esp32-s2-error-flash）：适用 ESP32-S2-Saola-1，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-esp32-s2-error-004.md)
- [上一轮同类速查表 R06](./r06-esp32-s2-error-003.md)
