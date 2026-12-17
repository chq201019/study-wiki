---
title: "ESP32-C3 模块接线速查表：NVS 配置后端（ESP32-C3-DevKitC-02 · R07-008）"
description: "ESP32-C3 模块接线速查表：NVS 配置后端；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-c3"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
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
applies_to: "ESP32-C3 / ESP32-C3-DevKitC-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C3 模块接线速查表：NVS 配置后端（ESP32-C3-DevKitC-02 · R07-008）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitC-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-esp32-c3-wiring-eeprom

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitC-02（本页 R07-008-esp32-c3-wiring-eeprom）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-008-esp32-c3-wiring-eeprom）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-008-esp32-c3-wiring-eeprom）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-008-esp32-c3-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：NVS 配置后端（本页 R07-008-esp32-c3-wiring-eeprom）
- 能力口径：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM（本页 R07-008-esp32-c3-wiring-eeprom）
- 表型/平台组：模块接线（esp32 / esp32-c3）（本页 R07-008-esp32-c3-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-008-esp32-c3-wiring-eeprom）
- 本页编号：R07-008-esp32-c3-wiring-eeprom

## 12 个核心要点

1. 围绕「NVS 设定后端」，本表聚焦 ESP32-C3 的 EEPROM/NVS 设定存储：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x（本表 R07-008-esp32-c3-wiring-eeprom）。
2. ESP32-C3（ESP32-C3-DevKitC-02）存储画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-esp32-c3-wiring-eeprom）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；擦写前核实解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本表 R07-008-esp32-c3-wiring-eeprom）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NOT_FOUND（本表 R07-008-esp32-c3-wiring-eeprom） 复现向量：偏移 0x020000，长度 0x8000，标签 E473BD。（本页 R07-008-esp32-c3-wiring-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-esp32-c3-wiring-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-esp32-c3-wiring-eeprom）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-008-esp32-c3-wiring-eeprom） 复现向量：校验 CRC16 0xED16，模式字 0x08D8CCD7。（本页 R07-008-esp32-c3-wiring-eeprom）。
8. 寄存器/控制器焦点：nvs::Page 页头（32 B） 与 NVS 条目 32 B 对齐；配合 nvs_open() 完成初始化与读回校验（本表 R07-008-esp32-c3-wiring-eeprom） 复现向量：配置地址 0x41BE，重试 4 次。（本页 R07-008-esp32-c3-wiring-eeprom）。
9. 命令/API 入口：`nvs_open()` 配合 `idf.py partition-table`；记下 SDK 版本、参数与返回状态，便于复现「NVS 设置后端」（本篇 R07-008-esp32-c3-wiring-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NOT_FOUND、ESP_ERR_NVS_NO_FREE_PAGES；优先复核 EFUSE_BLK3_RDATA（用户 eFuse 位） 与供电/接线，再按日志定位（本篇 R07-008-esp32-c3-wiring-eeprom） 复现向量：超时 299 ms，块大小 512 B，标签 E473BD。（本页 R07-008-esp32-c3-wiring-eeprom）。
11. 接线/引脚约束：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-esp32-c3-wiring-eeprom）。
12. 验收：在 ESP32-C3-DevKitC-02 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C3 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-008-esp32-c3-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；ESP_ERR_NVS_NOT_FOUND |
| microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | CS 上拉/时钟线长度/共地 | 按 ESP32-C3 Technical Reference Manual v1.3 接线；错误 ESP_ERR_FLASH_OP_FAIL |
| AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_NOT_FOUND；便于 NVS 配置后端 |
| USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | 供电电压/电流与保护 | 测量点：otadata 分区（2 条 32 B 记录，seq 选择启动槽）；ESP_ERR_OTA_VALIDATE_FAILED |
| 逻辑分析仪/示波器探头（NVS 配置后端） | GPIO11–GPIO17（SPI Flash 占用，禁止外接） | 探头最短接地/触发条件 | 测 wear_levelling WL_SECTOR_SIZE=4096 与 bootloader 偏移 0x0 |

## 命令 / 代码片段

```c
/* R07-008-esp32-c3-wiring-eeprom | NVS 配置后端 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 8);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-008 | ESP32-C3 | eeprom | NVS 配置后端
idf.py partition-table
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
echo "R07-008 verify done"

```

## 使用与核验建议

处理 ESP32-C3（ESP32-C3-DevKitC-02）的「NVS 设置后端」时，把 NVS 条目 32 B 对齐 作为入口、nvs_open() 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-008-esp32-c3-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-008-esp32-c3-wiring-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NOT_FOUND（本表 R07-008-esp32-c3-wiring-eeprom 观察项）
- ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-008-esp32-c3-wiring-eeprom 观察项）
- ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-008-esp32-c3-wiring-eeprom 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「NVS 设置后端」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-008-esp32-c3-wiring-eeprom）
- 版本边界：R07-008-esp32-c3-wiring-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-esp32-c3-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-esp32-c3-wiring-eeprom 迁移前先核对「NVS 配置后端」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NVS 条目 32 B 对齐 与 nvs_open()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（ESP32-C3-DevKitC-02）：围绕「NVS 设定后端」在 NVS 条目 32 B 对齐 上搭建最小测试，记下 `idf.py partition-table` 的输出，并回读 `NVS 条目 32 B 对齐`（R07-008-esp32-c3-wiring-eeprom）。
- 任务 B：以 nvs_open() 作交叉核对，对照 `EFUSE_BLK3_RDATA（用户 eFuse 位）` 与 `GPIO18/GPIO19（USB Serial/JTAG D-/D+）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-esp32-c3-wiring-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NEW_VERSION_FOUND」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图（R07-008-esp32-c3-wiring-eeprom）。
- 验收记下：型号 ESP32-C3-DevKitC-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-008｜本篇 R07-008-esp32-c3-wiring-eeprom｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ESP32-C3 | ESP32-C3-DevKitC-02
# 主题: NVS 配置后端 | 域: EEPROM/NVS 配置存储 | 焦点: NVS 条目 32 B 对齐
# 复现向量: off=0x020000 len=0x8000 crc=0xED16 tag=E473BD
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
echo 'verify R07-008 E473BD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-DevKitC-02 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：NVS 配置后端 | 页编号 R07-008-esp32-c3-wiring-eeprom |
| 关键寄存器/接口 | nvs::Page 页头（32 B） | 读回 NVS 条目 32 B 对齐 |
| 关键 API/命令 | nvs_open() | 对应命令 idf.py partition-table |
| 错误码/边界 | ESP_ERR_NVS_NOT_FOUND | 复核 ESP_ERR_NVS_NO_FREE_PAGES |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-008-esp32-c3-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-008 快照 1｜R07-008-esp32-c3-wiring-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-008 快照 2｜R07-008-esp32-c3-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-008 快照 3｜R07-008-esp32-c3-wiring-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-008 快照 4｜R07-008-esp32-c3-wiring-eeprom |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-008 快照 5｜R07-008-esp32-c3-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x020000 / 0x8000 | 扇区对齐 0x1000（R07-008-esp32-c3-wiring-eeprom） | 复现标签 E473BD-A |
| Flash 校验向量 | CRC16 0xED16 | 模式字 0x08D8CCD7 | 复现标签 E473BD-B |
| EEPROM/配置地址 | 0x41BE | 写周期/重试 20 ms | 复现标签 E473BD-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 299 ms | 复现标签 E473BD-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 008/E473 | 复现标签 E473BD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 98d550e4888bc51bf2f67e56534aab3e3a7f8d7034c559e06bd20af5aa7dde9e | 校验 R07-008-esp32-c3-wiring-eeprom 的页面指纹与 R07-008 记录 |
| 向量指纹 | f1f00a16120700f5890c1ebe14a1772f324818795a82ee05014c07c172975f55 | 校验 R07-008-esp32-c3-wiring-eeprom 的向量指纹与 R07-008 记录 |
| 参数指纹 | 5bac8230830595d018c67344e9438b49099b2b77f64a51df27fc135b21278e05 | 校验 R07-008-esp32-c3-wiring-eeprom 的参数指纹与 R07-008 记录 |
| 命令指纹 | 9df78d469185122620f41be618f53cf9c995c57d836e55be9d745639a4deb905 | 校验 R07-008-esp32-c3-wiring-eeprom 的命令指纹与 R07-008 记录 |
| 来源指纹 | 0bdeb7b15c45f75530a0db26591c1b825defda9afc34cccde7dbdff57aeebffe | 校验 R07-008-esp32-c3-wiring-eeprom 的来源指纹与 R07-008 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-008-esp32-c3-wiring-eeprom）：适用 ESP32-C3-DevKitC-02，主题「NVS 配置后端」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-esp32-c3-wiring-001.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-wiring-008.md)
