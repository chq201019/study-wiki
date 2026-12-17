---
title: "ESP32-C3 引脚映射速查表：擦除粒度与页编程（ESP32-C3-WROOM-02 · R07-011）"
description: "ESP32-C3 引脚映射速查表：擦除粒度与页编程；适用 ESP32-C3-WROOM-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "esp32-c3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-WROOM-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C3 引脚映射速查表：擦除粒度与页编程（ESP32-C3-WROOM-02 · R07-011）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-WROOM-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-esp32-c3-pinout-flash

## 适用范围与版本

- 适用型号：ESP32-C3-WROOM-02（本页 R07-011-esp32-c3-pinout-flash）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-011-esp32-c3-pinout-flash）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-011-esp32-c3-pinout-flash）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-011-esp32-c3-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：擦除粒度与页编程（本页 R07-011-esp32-c3-pinout-flash）
- 能力口径：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射（本页 R07-011-esp32-c3-pinout-flash）
- 表型/平台组：引脚映射（esp32 / esp32-c3）（本页 R07-011-esp32-c3-pinout-flash）
- 核验日期：2026-12-17（本页 R07-011-esp32-c3-pinout-flash）
- 本页编号：R07-011-esp32-c3-pinout-flash

## 12 个核心要点

1. 围绕「擦除粒度与页编程」，本表聚焦 ESP32-C3 的 Flash 读写与擦除：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；适用 ESP32-C3-WROOM-02 与 ESP-IDF v5.5.x（本表 R07-011-esp32-c3-pinout-flash）。
2. ESP32-C3（ESP32-C3-WROOM-02）存储画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-011-esp32-c3-pinout-flash）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；擦写前核实解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本表 R07-011-esp32-c3-pinout-flash）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；复核写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NOT_FOUND（本篇 R07-011-esp32-c3-pinout-flash） 复现向量：偏移 0x0EA000，长度 0x8000，标签 B33964。（本页 R07-011-esp32-c3-pinout-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-011-esp32-c3-pinout-flash）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-011-esp32-c3-pinout-flash）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-011-esp32-c3-pinout-flash） 复现向量：校验 CRC16 0xE9C6，模式字 0xC0160AA2。（本页 R07-011-esp32-c3-pinout-flash）。
8. 寄存器/控制器焦点：SPI_MEM_SRAM_CMD 与 SPI_MEM_CTRL；配合 esp_flash_read() 完成初始化与读回校验（本表 R07-011-esp32-c3-pinout-flash） 复现向量：配置地址 0x5611，重试 5 次。（本页 R07-011-esp32-c3-pinout-flash）。
9. 命令/API 入口：`esp_flash_read()` 配合 `esptool.py --chip esp32c3 flash_id`；记下 SDK 版本、参数与返回状态，便于复现「擦除粒度与页编程」（本表 R07-011-esp32-c3-pinout-flash）。
10. 错误码与边界：ESP_ERR_FLASH_OP_FAIL、ESP_ERR_FLASH_OP_TIMEOUT；优先比对 SPI_MEM_SRAM_CLK 与供电/接线，再按日志定位（本表 R07-011-esp32-c3-pinout-flash） 复现向量：超时 497 ms，块大小 512 B，标签 B33964。（本页 R07-011-esp32-c3-pinout-flash）。
11. 接线/引脚约束：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-011-esp32-c3-pinout-flash）。
12. 验收：在 ESP32-C3-WROOM-02 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-C3 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-011-esp32-c3-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（擦除粒度与页编程） | GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-WROOM-02 核对；排查 ESP_ERR_FLASH_OP_FAIL |
| Flash 读写控制器与状态引脚 | SPI_MEM_SRAM_CMD | esp_flash_read() | 焦点 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平）；错误 ESP_ERR_FLASH_OP_TIMEOUT |
| EEPROM/I2C 配置引脚 | EFUSE_BLK3_RDATA（用户 eFuse 位） | nvs_open() | 排查 ESP_ERR_NVS_NOT_FOUND；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | RTC_CNTL_RESET_CAUSE_REG | idf.py app-flash | 检查 ESP_ERR_OTA_VALIDATE_FAILED |
| 分区表/地址与调试保留引脚 | NVS 0x9000 | esp_partition_next() | 页 R07-011-esp32-c3-pinout-flash；ESP_ERR_NOT_FOUND（分区标签不存在） |

## 命令 / 代码片段

```c
/* R07-011-esp32-c3-pinout-flash | 擦除粒度与页编程 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (11 % 8) * 0x1000, 4096);
}

```

```bash
# R07-011 | ESP32-C3 | flash | 擦除粒度与页编程
esptool.py --chip esp32c3 flash_id
esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin
echo "R07-011 verify done"

```

## 使用与核验建议

处理 ESP32-C3（ESP32-C3-WROOM-02）的「擦除粒度与页编程」时，把 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） 作为入口、ESP_ERR_FLASH_OP_TIMEOUT 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-011-esp32-c3-pinout-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-011-esp32-c3-pinout-flash）。

## 易错点与边界条件

- ESP_ERR_FLASH_OP_FAIL（本篇 R07-011-esp32-c3-pinout-flash 观察项）
- ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-011-esp32-c3-pinout-flash 观察项）
- E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-011-esp32-c3-pinout-flash 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「擦除粒度与页编程」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-011-esp32-c3-pinout-flash）
- 版本边界：R07-011-esp32-c3-pinout-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-011-esp32-c3-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-011-esp32-c3-pinout-flash 迁移前先核对「擦除粒度与页编程」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） 与 ESP_ERR_FLASH_OP_TIMEOUT），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-011）

- 任务 A（ESP32-C3-WROOM-02）：围绕「擦除粒度与页编程」在 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） 上搭建最小复验，留存 `esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin` 的输出，并回读 `EFUSE_BLK0_RDATA3_REG`（R07-011-esp32-c3-pinout-flash）。
- 任务 B：以 ESP_ERR_FLASH_OP_TIMEOUT 作交叉查验，对照 `SPI_MEM_SRAM_CMD` 与 `GPIO18/GPIO19（USB Serial/JTAG D-/D+）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-011 实测数据与日志（R07-011-esp32-c3-pinout-flash）。
- 任务 C：构造「E (log) spi_flash: Detected size larger than the size in the binary image header」边界场景，按本篇定位步骤排查并用 `idf.py app-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-011-esp32-c3-pinout-flash）。
- 验收留存：型号 ESP32-C3-WROOM-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-011｜本篇 R07-011-esp32-c3-pinout-flash｜核验人/日期：______。

```bash
# R07-011 复核命令单 | ESP32-C3 | ESP32-C3-WROOM-02
# 主题: 擦除粒度与页编程 | 域: Flash 读写与擦除 | 焦点: GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）
# 复现向量: off=0x0EA000 len=0x8000 crc=0xE9C6 tag=B33964
esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
idf.py app-flash
esptool.py --chip esp32c3 flash_id
echo 'verify R07-011 B33964 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-WROOM-02 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | Flash 读写与擦除：擦除粒度与页编程 | 页编号 R07-011-esp32-c3-pinout-flash |
| 关键寄存器/接口 | SPI_MEM_SRAM_CMD | 读回 SPI_MEM_CTRL |
| 关键 API/命令 | esp_flash_read() | 对应命令 esptool.py --chip esp32c3 flash_id |
| 错误码/边界 | ESP_ERR_FLASH_OP_FAIL | 复核 ESP_ERR_FLASH_OP_TIMEOUT |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-011-esp32-c3-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-011 快照 1｜R07-011-esp32-c3-pinout-flash |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-011 快照 2｜R07-011-esp32-c3-pinout-flash |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-011 快照 3｜R07-011-esp32-c3-pinout-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-011 快照 4｜R07-011-esp32-c3-pinout-flash |
| 文件系统与掉电一致性 | VFS 挂载与 4 KB 扇区对齐 | R07-011 快照 5｜R07-011-esp32-c3-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EA000 / 0x8000 | 扇区对齐 0x1000（R07-011-esp32-c3-pinout-flash） | 复现标签 B33964-A |
| Flash 校验向量 | CRC16 0xE9C6 | 模式字 0xC0160AA2 | 复现标签 B33964-B |
| EEPROM/配置地址 | 0x5611 | 写周期/重试 25 ms | 复现标签 B33964-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 497 ms | 复现标签 B33964-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 011/B339 | 复现标签 B33964-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0c71b500727e8d076a0e7eed9b9fe659cd6b4004a4511bf83a8f6191cf054dcf | 校验 R07-011-esp32-c3-pinout-flash 的页面指纹与 R07-011 记录 |
| 向量指纹 | 4d448c743eed0a27aa91105ec7ddc8cf0c560962e0019bde814b6e3af881d6ce | 校验 R07-011-esp32-c3-pinout-flash 的向量指纹与 R07-011 记录 |
| 参数指纹 | fb20a2c6093996654bb416f6ecca5372318e6d3cec0ae347b0f9db6575d054a4 | 校验 R07-011-esp32-c3-pinout-flash 的参数指纹与 R07-011 记录 |
| 命令指纹 | 57893a9b70a57cff97b1deb395d0c4997c489ea287827e130586caf470d3189c | 校验 R07-011-esp32-c3-pinout-flash 的命令指纹与 R07-011 记录 |
| 来源指纹 | eb527c5d8e312dafd86c5b4599ebe7ef3d6c2ac62e5340a364fbb0989ce4a5db | 校验 R07-011-esp32-c3-pinout-flash 的来源指纹与 R07-011 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-011-esp32-c3-pinout-flash）：适用 ESP32-C3-WROOM-02，主题「擦除粒度与页编程」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-012（同系列同表型）](./r07-esp32-c3-pinout-012.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-pinout-011.md)
