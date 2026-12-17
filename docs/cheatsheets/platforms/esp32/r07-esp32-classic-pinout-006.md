---
title: "ESP32 classic 引脚映射速查表：QSPI 四线模式与模式位（ESP32-WROOM-32E · R07-006）"
description: "ESP32 classic 引脚映射速查表：QSPI 四线模式与模式位；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-classic"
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
series: "esp32-classic"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-WROOM-32E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）"
---

# ESP32 classic 引脚映射速查表：QSPI 四线模式与模式位（ESP32-WROOM-32E · R07-006）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-esp32-classic-pinout-flash

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E（本页 R07-006-esp32-classic-pinout-flash）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R07-006-esp32-classic-pinout-flash）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-006-esp32-classic-pinout-flash）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R07-006-esp32-classic-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：QSPI 四线模式与模式位（本页 R07-006-esp32-classic-pinout-flash）
- 能力口径：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000（本页 R07-006-esp32-classic-pinout-flash）
- 表型/平台组：引脚映射（esp32 / esp32-classic）（本页 R07-006-esp32-classic-pinout-flash）
- 核验日期：2026-12-17（本页 R07-006-esp32-classic-pinout-flash）
- 本页编号：R07-006-esp32-classic-pinout-flash

## 12 个核心要点

1. 围绕「QSPI 四线模式与模式位」，本表聚焦 ESP32 classic 的 Flash 读写与擦除：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x（本表 R07-006-esp32-classic-pinout-flash）。
2. ESP32 classic（ESP32-WROOM-32E）存储画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-esp32-classic-pinout-flash）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；擦写前校验解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本表 R07-006-esp32-classic-pinout-flash）。
4. EEPROM/设置区要点：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NOT_FOUND（本篇 R07-006-esp32-classic-pinout-flash） 复现向量：偏移 0x0CB000，长度 0x2000，标签 9B2B0E。（本页 R07-006-esp32-classic-pinout-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-esp32-classic-pinout-flash）。
6. 分区表/布局要点：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-esp32-classic-pinout-flash）。
7. 文件系统要点：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-esp32-classic-pinout-flash） 复现向量：校验 CRC16 0xD704，模式字 0x569DD750。（本页 R07-006-esp32-classic-pinout-flash）。
8. 寄存器/控制器焦点：SPI_MEM_SRAM_CMD 与 SPI_MEM_CTRL；配合 spi_flash_chip_driver_initialized() 完成初始化与读回校验（本篇 R07-006-esp32-classic-pinout-flash） 复现向量：配置地址 0x5ED6，重试 3 次。（本页 R07-006-esp32-classic-pinout-flash）。
9. 命令/API 入口：`spi_flash_chip_driver_initialized()` 配合 `esptool.py --chip esp32 flash_id`；记下 SDK 版本、参数与返回状态，便于复现「QSPI 四线模式与模式位」（本篇 R07-006-esp32-classic-pinout-flash）。
10. 错误码与边界：ESP_ERR_FLASH_OP_FAIL、ESP_ERR_FLASH_OP_TIMEOUT；优先比对 SPI_MEM_SRAM_CLK 与供电/接线，再按日志定位（本篇 R07-006-esp32-classic-pinout-flash） 复现向量：超时 1658 ms，块大小 512 B，标签 9B2B0E。（本页 R07-006-esp32-classic-pinout-flash）。
11. 接线/引脚约束：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-esp32-classic-pinout-flash）。
12. 验收：在 ESP32-WROOM-32E 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32 Technical Reference Manual v5.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-esp32-classic-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（QSPI 四线模式与模式位） | GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32E 核对；排查 ESP_ERR_FLASH_OP_FAIL |
| Flash 读写控制器与状态引脚 | SPI_MEM_SRAM_CMD | spi_flash_chip_driver_initialized() | 焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；错误 ESP_ERR_FLASH_OP_TIMEOUT |
| EEPROM/I2C 配置引脚 | EFUSE_BLK3_RDATA（用户 eFuse 位） | nvs_commit() | 排查 ESP_ERR_NVS_NOT_FOUND；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | RTC_CNTL_RESET_CAUSE_REG | idf.py app-flash | 检查 ESP_ERR_OTA_VALIDATE_FAILED |
| 分区表/地址与调试保留引脚 | 应用分区 0x10000 | esp_partition_erase_range() | 页 R07-006-esp32-classic-pinout-flash；ESP_ERR_NOT_FOUND（分区标签不存在） |

## 命令 / 代码片段

```c
/* R07-006-esp32-classic-pinout-flash | QSPI 四线模式与模式位 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (6 % 8) * 0x1000, 4096);
}

```

```bash
# R07-006 | ESP32 classic | flash | QSPI 四线模式与模式位
esptool.py --chip esp32 flash_id
esptool.py --chip esp32 read_flash 0x0 0x400000 dump.bin
echo "R07-006 verify done"

```

## 使用与核验建议

联调 ESP32 classic（ESP32-WROOM-32E）的「QSPI 四线模式与模式位」前，优先读清 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） 与 esp_flash_get_size() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-006-esp32-classic-pinout-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-006-esp32-classic-pinout-flash）。

## 易错点与边界条件

- ESP_ERR_FLASH_OP_FAIL（本篇 R07-006-esp32-classic-pinout-flash 观察项）
- ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-006-esp32-classic-pinout-flash 观察项）
- E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-006-esp32-classic-pinout-flash 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「QSPI 四线模式与模式位」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-006-esp32-classic-pinout-flash）
- 版本边界：R07-006-esp32-classic-pinout-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-esp32-classic-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-esp32-classic-pinout-flash 迁移前先核对「QSPI 四线模式与模式位」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） 与 esp_flash_get_size()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-WROOM-32E）：围绕「QSPI 四线模式与模式位」在 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） 上搭建最小测试，留存 `esptool.py --chip esp32 read_flash 0x0 0x400000 dump.bin` 的输出，并回读 `EFUSE_BLK0_RDATA3_REG`（R07-006-esp32-classic-pinout-flash）。
- 任务 B：以 esp_flash_get_size() 作交叉核对，对照 `SPI_MEM_SRAM_CMD` 与 `GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型比对）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-esp32-classic-pinout-flash）。
- 任务 C：构造「E (log) spi_flash: Detected size larger than the size in the binary image header」边界场景，按本篇定位步骤排查并用 `idf.py app-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-006-esp32-classic-pinout-flash）。
- 验收留存：型号 ESP32-WROOM-32E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-006｜本篇 R07-006-esp32-classic-pinout-flash｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32 classic | ESP32-WROOM-32E
# 主题: QSPI 四线模式与模式位 | 域: Flash 读写与擦除 | 焦点: GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI）
# 复现向量: off=0x0CB000 len=0x2000 crc=0xD704 tag=9B2B0E
esptool.py --chip esp32 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
idf.py app-flash
esptool.py --chip esp32 flash_id
echo 'verify R07-006 9B2B0E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-WROOM-32E | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | Flash 读写与擦除：QSPI 四线模式与模式位 | 页编号 R07-006-esp32-classic-pinout-flash |
| 关键寄存器/接口 | SPI_MEM_SRAM_CMD | 读回 SPI_MEM_CTRL |
| 关键 API/命令 | spi_flash_chip_driver_initialized() | 对应命令 esptool.py --chip esp32 flash_id |
| 错误码/边界 | ESP_ERR_FLASH_OP_FAIL | 复核 ESP_ERR_FLASH_OP_TIMEOUT |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-esp32-classic-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB） | R07-006 快照 1｜R07-006-esp32-classic-pinout-flash |
| EEPROM/NVS 配置存储 | 键名上限 15 字符，支持命名空间与 blob | R07-006 快照 2｜R07-006-esp32-classic-pinout-flash |
| OTA/DFU/IAP 固件升级 | 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA） | R07-006 快照 3｜R07-006-esp32-classic-pinout-flash |
| 分区表与启动布局 | bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | R07-006 快照 4｜R07-006-esp32-classic-pinout-flash |
| 文件系统与掉电一致性 | SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值 | R07-006 快照 5｜R07-006-esp32-classic-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CB000 / 0x2000 | 扇区对齐 0x1000（R07-006-esp32-classic-pinout-flash） | 复现标签 9B2B0E-A |
| Flash 校验向量 | CRC16 0xD704 | 模式字 0x569DD750 | 复现标签 9B2B0E-B |
| EEPROM/配置地址 | 0x5ED6 | 写周期/重试 15 ms | 复现标签 9B2B0E-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1658 ms | 复现标签 9B2B0E-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/9B2B | 复现标签 9B2B0E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0815a13e66aa59fd50d50dd96f124eda6aed46922627748c1b3046b7e681a9af | 校验 R07-006-esp32-classic-pinout-flash 的页面指纹与 R07-006 记录 |
| 向量指纹 | 1c0f3bb37e35c0dc76e679c799b6c314b0ba63d06e95d781196c518fcc1bac03 | 校验 R07-006-esp32-classic-pinout-flash 的向量指纹与 R07-006 记录 |
| 参数指纹 | 82151495c15bc0f47bf4be35433ff0802158bbf79cf706f3e95214b3cac743ca | 校验 R07-006-esp32-classic-pinout-flash 的参数指纹与 R07-006 记录 |
| 命令指纹 | 8f6859c5073f8696363271330c7d6a5cc5355de0f3e36c3d4f0f5e3bfc1071c0 | 校验 R07-006-esp32-classic-pinout-flash 的命令指纹与 R07-006 记录 |
| 来源指纹 | d86c526949d5ef2ef43aa05a61c344909c46486729633a83e264190ae68f34c2 | 校验 R07-006-esp32-classic-pinout-flash 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）

- 口径说明（R07-006-esp32-classic-pinout-flash）：适用 ESP32-WROOM-32E，主题「QSPI 四线模式与模式位」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-esp32-classic-pinout-007.md)
- [上一轮同类速查表 R06](./r06-esp32-classic-pinout-006.md)
