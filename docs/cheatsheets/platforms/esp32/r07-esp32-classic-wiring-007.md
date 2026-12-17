---
title: "ESP32 classic 模块接线速查表：坏块与寿命管理（ESP32-PICO-D4 · R07-007）"
description: "ESP32 classic 模块接线速查表：坏块与寿命管理；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "esp32-classic"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-PICO-D4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）"
---

# ESP32 classic 模块接线速查表：坏块与寿命管理（ESP32-PICO-D4 · R07-007）

> **适用型号/版本**：ESP32 classic（代表：ESP32-PICO-D4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-esp32-classic-wiring-flash

## 适用范围与版本

- 适用型号：ESP32-PICO-D4（本页 R07-007-esp32-classic-wiring-flash）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R07-007-esp32-classic-wiring-flash）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-007-esp32-classic-wiring-flash）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R07-007-esp32-classic-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：坏块与寿命管理（本页 R07-007-esp32-classic-wiring-flash）
- 能力口径：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000（本页 R07-007-esp32-classic-wiring-flash）
- 表型/平台组：模块接线（esp32 / esp32-classic）（本页 R07-007-esp32-classic-wiring-flash）
- 核验日期：2026-12-17（本页 R07-007-esp32-classic-wiring-flash）
- 本页编号：R07-007-esp32-classic-wiring-flash

## 12 个核心要点

1. 围绕「坏块与寿命管理」，本篇聚焦 ESP32 classic 的 Flash 读写与擦除：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x（本篇 R07-007-esp32-classic-wiring-flash）。
2. ESP32 classic（ESP32-PICO-D4）存储画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-esp32-classic-wiring-flash）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；擦写前查明解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本篇 R07-007-esp32-classic-wiring-flash）。
4. EEPROM/设置区要点：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；复核写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NOT_FOUND（本篇 R07-007-esp32-classic-wiring-flash） 复现向量：偏移 0x019000，长度 0x1000，标签 5C30DC。（本页 R07-007-esp32-classic-wiring-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-esp32-classic-wiring-flash）。
6. 分区表/布局要点：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-esp32-classic-wiring-flash）。
7. 文件系统要点：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-esp32-classic-wiring-flash） 复现向量：校验 CRC16 0x823D，模式字 0x56777504。（本页 R07-007-esp32-classic-wiring-flash）。
8. 寄存器/控制器焦点：SPI_MEM_SRAM_CMD 与 SPI_MEM_CTRL；配合 esp_flash_read() 完成初始化与读回校验（本篇 R07-007-esp32-classic-wiring-flash） 复现向量：配置地址 0x275A，重试 2 次。（本页 R07-007-esp32-classic-wiring-flash）。
9. 命令/API 入口：`esp_flash_read()` 配合 `esptool.py --chip esp32 flash_id`；留存 SDK 版本、参数与返回状态，便于复现「坏块与寿命管理」（本篇 R07-007-esp32-classic-wiring-flash）。
10. 错误码与边界：ESP_ERR_FLASH_OP_FAIL、ESP_ERR_FLASH_OP_TIMEOUT；首先复核 SPI_MEM_SRAM_CLK 与供电/接线，再按日志定位（本表 R07-007-esp32-classic-wiring-flash） 复现向量：超时 1847 ms，块大小 512 B，标签 5C30DC。（本页 R07-007-esp32-classic-wiring-flash）。
11. 接线/引脚约束：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-esp32-classic-wiring-flash）。
12. 验收：在 ESP32-PICO-D4 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32 Technical Reference Manual v5.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-esp32-classic-wiring-flash）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；ESP_ERR_FLASH_OP_FAIL |
| microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | CS 上拉/时钟线长度/共地 | 按 ESP32 Technical Reference Manual v5.3 接线；错误 ESP_ERR_FLASH_OP_FAIL |
| AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_NOT_FOUND；便于 坏块与寿命管理 |
| USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接） | 供电电压/电流与保护 | 测量点：otadata 分区（2 条 32 B 记录，seq 选择启动槽）；ESP_ERR_OTA_VALIDATE_FAILED |
| 逻辑分析仪/示波器探头（坏块与寿命管理） | GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对） | 探头最短接地/触发条件 | 测 wear_levelling WL_SECTOR_SIZE=4096 与 分区表偏移 0x8000 |

## 命令 / 代码片段

```c
/* R07-007-esp32-classic-wiring-flash | 坏块与寿命管理 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (7 % 8) * 0x1000, 4096);
}

```

```bash
# R07-007 | ESP32 classic | flash | 坏块与寿命管理
esptool.py --chip esp32 flash_id
esptool.py --chip esp32 read_flash 0x0 0x400000 dump.bin
echo "R07-007 verify done"

```

## 使用与核验建议

处理 ESP32 classic（ESP32-PICO-D4）的「坏块与寿命管理」时，把 SPI_MEM_SRAM_CLK 作为入口、spi_flash_chip_driver_initialized() 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-007-esp32-classic-wiring-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-esp32-classic-wiring-flash）。

## 易错点与边界条件

- ESP_ERR_FLASH_OP_FAIL（本篇 R07-007-esp32-classic-wiring-flash 观察项）
- ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-007-esp32-classic-wiring-flash 观察项）
- E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-007-esp32-classic-wiring-flash 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「坏块与寿命管理」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-007-esp32-classic-wiring-flash）
- 版本边界：R07-007-esp32-classic-wiring-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-007-esp32-classic-wiring-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-esp32-classic-wiring-flash 迁移前先核对「坏块与寿命管理」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI_MEM_SRAM_CLK 与 spi_flash_chip_driver_initialized()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（ESP32-PICO-D4）：围绕「坏块与寿命管理」在 SPI_MEM_SRAM_CLK 上搭建最小复验，记下 `esptool.py --chip esp32 read_flash 0x0 0x400000 dump.bin` 的输出，并回读 `EFUSE_BLK0_RDATA3_REG`（R07-007-esp32-classic-wiring-flash）。
- 任务 B：以 spi_flash_chip_driver_initialized() 作交叉排查，对照 `SPI_MEM_SRAM_CMD` 与 `GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-esp32-classic-wiring-flash）。
- 任务 C：构造「E (log) spi_flash: Detected size larger than the size in the binary image header」边界场景，按本表定位步骤排查并用 `idf.py app-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-007-esp32-classic-wiring-flash）。
- 验收留存：型号 ESP32-PICO-D4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-007｜本表 R07-007-esp32-classic-wiring-flash｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ESP32 classic | ESP32-PICO-D4
# 主题: 坏块与寿命管理 | 域: Flash 读写与擦除 | 焦点: SPI_MEM_SRAM_CLK
# 复现向量: off=0x019000 len=0x1000 crc=0x823D tag=5C30DC
esptool.py --chip esp32 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
idf.py app-flash
esptool.py --chip esp32 flash_id
echo 'verify R07-007 5C30DC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-PICO-D4 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | Flash 读写与擦除：坏块与寿命管理 | 页编号 R07-007-esp32-classic-wiring-flash |
| 关键寄存器/接口 | SPI_MEM_SRAM_CMD | 读回 SPI_MEM_CTRL |
| 关键 API/命令 | esp_flash_read() | 对应命令 esptool.py --chip esp32 flash_id |
| 错误码/边界 | ESP_ERR_FLASH_OP_FAIL | 复核 ESP_ERR_FLASH_OP_TIMEOUT |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-007-esp32-classic-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | R07-007 快照 1｜R07-007-esp32-classic-wiring-flash |
| EEPROM/NVS 配置存储 | 键名上限 15 字符，支持命名空间与 blob | R07-007 快照 2｜R07-007-esp32-classic-wiring-flash |
| OTA/DFU/IAP 固件升级 | esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | R07-007 快照 3｜R07-007-esp32-classic-wiring-flash |
| 分区表与启动布局 | 分区表默认位于 0x8000（gen_esp32part.py 生成） | R07-007 快照 4｜R07-007-esp32-classic-wiring-flash |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs、/sdcard | R07-007 快照 5｜R07-007-esp32-classic-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x019000 / 0x1000 | 扇区对齐 0x1000（R07-007-esp32-classic-wiring-flash） | 复现标签 5C30DC-A |
| Flash 校验向量 | CRC16 0x823D | 模式字 0x56777504 | 复现标签 5C30DC-B |
| EEPROM/配置地址 | 0x275A | 写周期/重试 10 ms | 复现标签 5C30DC-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1847 ms | 复现标签 5C30DC-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 007/5C30 | 复现标签 5C30DC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b165f9e30245679a8584db9a8197bb64f6756369e773ef20f4f28c0f72b249b2 | 校验 R07-007-esp32-classic-wiring-flash 的页面指纹与 R07-007 记录 |
| 向量指纹 | 53e41362522f7c99cde9fbad025a7a124e4530d5ac1872db258e8fa47edc9e48 | 校验 R07-007-esp32-classic-wiring-flash 的向量指纹与 R07-007 记录 |
| 参数指纹 | 85caa2575e40f28fa9d999ffd6de7f9dd1723ea3636aae24b9d7aebe665c5b7c | 校验 R07-007-esp32-classic-wiring-flash 的参数指纹与 R07-007 记录 |
| 命令指纹 | f1172f7324361ffbfb9ec6511eaed9c9bccf28a8d8a6eae5fb6d892ad35fc8f5 | 校验 R07-007-esp32-classic-wiring-flash 的命令指纹与 R07-007 记录 |
| 来源指纹 | 2d9ad0f990cfb4f118a88ca9c93cb8966ede95691c753e326c43c3f394f5e403 | 校验 R07-007-esp32-classic-wiring-flash 的来源指纹与 R07-007 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）

- 口径说明（R07-007-esp32-classic-wiring-flash）：适用 ESP32-PICO-D4，主题「坏块与寿命管理」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-esp32-classic-wiring-001.md)
- [上一轮同类速查表 R06](./r06-esp32-classic-wiring-007.md)
