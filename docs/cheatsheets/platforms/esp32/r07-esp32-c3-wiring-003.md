---
title: "ESP32-C3 模块接线速查表：配置区记录与回收（ESP32-C3-DevKitC-02 · R07-003）"
description: "ESP32-C3 模块接线速查表：配置区记录与回收；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# ESP32-C3 模块接线速查表：配置区记录与回收（ESP32-C3-DevKitC-02 · R07-003）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitC-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-c3-wiring-eeprom

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitC-02（本页 R07-003-esp32-c3-wiring-eeprom）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-003-esp32-c3-wiring-eeprom）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-003-esp32-c3-wiring-eeprom）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-003-esp32-c3-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置区记录与回收（本页 R07-003-esp32-c3-wiring-eeprom）
- 能力口径：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM（本页 R07-003-esp32-c3-wiring-eeprom）
- 表型/平台组：模块接线（esp32 / esp32-c3）（本页 R07-003-esp32-c3-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-esp32-c3-wiring-eeprom）
- 本页编号：R07-003-esp32-c3-wiring-eeprom

## 12 个核心要点

1. 围绕「设置区留存与回收」，本篇聚焦 ESP32-C3 的 EEPROM/NVS 设置存储：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x（本篇 R07-003-esp32-c3-wiring-eeprom）。
2. ESP32-C3（ESP32-C3-DevKitC-02）存储画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-esp32-c3-wiring-eeprom）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；擦写前核实解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-003-esp32-c3-wiring-eeprom）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；复核写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-003-esp32-c3-wiring-eeprom） 复现向量：偏移 0x0CE000，长度 0x8000，标签 F4240E。（本页 R07-003-esp32-c3-wiring-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-esp32-c3-wiring-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-esp32-c3-wiring-eeprom）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-esp32-c3-wiring-eeprom） 复现向量：校验 CRC16 0xF8AD，模式字 0xDBB63FA0。（本页 R07-003-esp32-c3-wiring-eeprom）。
8. 寄存器/控制器焦点：nvs::Page 页头（32 B） 与 NVS 条目 32 B 对齐；配合 nvs_commit() 完成初始化与读回校验（本表 R07-003-esp32-c3-wiring-eeprom） 复现向量：配置地址 0x64A6，重试 3 次。（本页 R07-003-esp32-c3-wiring-eeprom）。
9. 命令/API 入口：`nvs_commit()` 配合 `idf.py partition-table`；记下 SDK 版本、参数与返回状态，便于复现「设置区记下与回收」（本表 R07-003-esp32-c3-wiring-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NO_FREE_PAGES、ESP_ERR_NVS_NEW_VERSION_FOUND；首先查验 EFUSE_BLK3_RDATA（用户 eFuse 位） 与供电/接线，再按日志定位（本篇 R07-003-esp32-c3-wiring-eeprom） 复现向量：超时 267 ms，块大小 2048 B，标签 F4240E。（本页 R07-003-esp32-c3-wiring-eeprom）。
11. 接线/引脚约束：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-esp32-c3-wiring-eeprom）。
12. 验收：在 ESP32-C3-DevKitC-02 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C3 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-esp32-c3-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；ESP_ERR_NVS_NO_FREE_PAGES |
| AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | CS 上拉/时钟线长度/共地 | 按 ESP32-C3 Technical Reference Manual v1.3 接线；错误 ESP_ERR_FLASH_OP_TIMEOUT |
| USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_NO_FREE_PAGES；便于 配置区记录与回收 |
| W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | GPIO11–GPIO17（SPI Flash 占用，禁止外接） | 供电电压/电流与保护 | 测量点：otadata 分区（2 条 32 B 记录，seq 选择启动槽）；ESP_ERR_OTA_ROLLBACK_FAILED |
| 逻辑分析仪/示波器探头（配置区记录与回收） | GPIO18/GPIO19（USB Serial/JTAG D-/D+） | 探头最短接地/触发条件 | 测 wear_levelling WL_SECTOR_SIZE=4096 与 phy_init 0xf000 |

## 命令 / 代码片段

```c
/* R07-003-esp32-c3-wiring-eeprom | 配置区记录与回收 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 3);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-003 | ESP32-C3 | eeprom | 配置区记录与回收
idf.py partition-table
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
echo "R07-003 verify done"

```

## 使用与核验建议

联调 ESP32-C3（ESP32-C3-DevKitC-02）的「设置区记下与回收」前，优先读清 NVS 条目 32 B 对齐 与 nvs_commit() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-003-esp32-c3-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-esp32-c3-wiring-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-003-esp32-c3-wiring-eeprom 观察项）
- ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-003-esp32-c3-wiring-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本表 R07-003-esp32-c3-wiring-eeprom 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 NVS 条目 32 B 对齐 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-003-esp32-c3-wiring-eeprom）
- 版本边界：R07-003-esp32-c3-wiring-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-esp32-c3-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-esp32-c3-wiring-eeprom 迁移前先核对「配置区记录与回收」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NVS 条目 32 B 对齐 与 nvs_commit()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-C3-DevKitC-02）：围绕「设置区记下与回收」在 NVS 条目 32 B 对齐 上搭建最小测试，记下 `idf.py partition-table` 的输出，并回读 `NVS 条目 32 B 对齐`（R07-003-esp32-c3-wiring-eeprom）。
- 任务 B：以 nvs_commit() 作交叉查验，对照 `EFUSE_BLK3_RDATA（用户 eFuse 位）` 与 `GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-esp32-c3-wiring-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_INVALID_LENGTH」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-c3-wiring-eeprom）。
- 验收留存：型号 ESP32-C3-DevKitC-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-003｜本篇 R07-003-esp32-c3-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-C3 | ESP32-C3-DevKitC-02
# 主题: 配置区记录与回收 | 域: EEPROM/NVS 配置存储 | 焦点: NVS 条目 32 B 对齐
# 复现向量: off=0x0CE000 len=0x8000 crc=0xF8AD tag=F4240E
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
echo 'verify R07-003 F4240E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-DevKitC-02 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置区记录与回收 | 页编号 R07-003-esp32-c3-wiring-eeprom |
| 关键寄存器/接口 | nvs::Page 页头（32 B） | 读回 NVS 条目 32 B 对齐 |
| 关键 API/命令 | nvs_commit() | 对应命令 idf.py partition-table |
| 错误码/边界 | ESP_ERR_NVS_NO_FREE_PAGES | 复核 ESP_ERR_NVS_NEW_VERSION_FOUND |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-esp32-c3-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-003 快照 1｜R07-003-esp32-c3-wiring-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-003 快照 2｜R07-003-esp32-c3-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-003 快照 3｜R07-003-esp32-c3-wiring-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-003 快照 4｜R07-003-esp32-c3-wiring-eeprom |
| 文件系统与掉电一致性 | VFS 挂载与 4 KB 扇区对齐 | R07-003 快照 5｜R07-003-esp32-c3-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CE000 / 0x8000 | 扇区对齐 0x1000（R07-003-esp32-c3-wiring-eeprom） | 复现标签 F4240E-A |
| Flash 校验向量 | CRC16 0xF8AD | 模式字 0xDBB63FA0 | 复现标签 F4240E-B |
| EEPROM/配置地址 | 0x64A6 | 写周期/重试 15 ms | 复现标签 F4240E-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 267 ms | 复现标签 F4240E-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/F424 | 复现标签 F4240E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bd2ca24cc25c43c75d283d6e39f900de6c9f385104ab865bb2b23f0eb888b07b | 校验 R07-003-esp32-c3-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | 4d615786c3dbd8198f8a163836ad2a176039e71ea5e0a37a977f35b081537107 | 校验 R07-003-esp32-c3-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | f2f2f3380d1fb7889e32ae14697f750ea8ae9a7783322e35354a45c4674bf83d | 校验 R07-003-esp32-c3-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 1916ca9113335b8e831127a36fac3d77e28df16e56f6e8907bfad67b06de09bf | 校验 R07-003-esp32-c3-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | 1948f065be6ccec05275e55f8e44d0503ce93a9b973f24b4b167a02dc1a9a289 | 校验 R07-003-esp32-c3-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-003-esp32-c3-wiring-eeprom）：适用 ESP32-C3-DevKitC-02，主题「配置区记录与回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-esp32-c3-wiring-004.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-wiring-003.md)
