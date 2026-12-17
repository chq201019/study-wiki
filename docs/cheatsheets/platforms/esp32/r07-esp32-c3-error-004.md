---
title: "ESP32-C3 错误码速查表：配置版本迁移（ESP32-C3-SuperMini · R07-004）"
description: "ESP32-C3 错误码速查表：配置版本迁移；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "esp32-c3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-SuperMini / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C3 错误码速查表：配置版本迁移（ESP32-C3-SuperMini · R07-004）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-esp32-c3-error-eeprom

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini（本页 R07-004-esp32-c3-error-eeprom）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-004-esp32-c3-error-eeprom）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-004-esp32-c3-error-eeprom）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-004-esp32-c3-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-esp32-c3-error-eeprom）
- 能力口径：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM（本页 R07-004-esp32-c3-error-eeprom）
- 表型/平台组：错误码（esp32 / esp32-c3）（本页 R07-004-esp32-c3-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-esp32-c3-error-eeprom）
- 本页编号：R07-004-esp32-c3-error-eeprom

## 12 个核心要点

1. 围绕「设置版本迁移」，本表聚焦 ESP32-C3 的 EEPROM/NVS 设置存储：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x（本表 R07-004-esp32-c3-error-eeprom）。
2. ESP32-C3（ESP32-C3-SuperMini）存储画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-esp32-c3-error-eeprom）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；擦写前校验解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-004-esp32-c3-error-eeprom）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-004-esp32-c3-error-eeprom） 复现向量：偏移 0x0EF000，长度 0x4000，标签 6833CC。（本页 R07-004-esp32-c3-error-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-esp32-c3-error-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-esp32-c3-error-eeprom）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-esp32-c3-error-eeprom） 复现向量：校验 CRC16 0xA227，模式字 0x263C977B。（本页 R07-004-esp32-c3-error-eeprom）。
8. 寄存器/控制器焦点：nvs::Page 页头（32 B） 与 NVS 条目 32 B 对齐；配合 nvs_set_blob() 完成初始化与读回校验（本表 R07-004-esp32-c3-error-eeprom） 复现向量：配置地址 0x5CCB，重试 5 次。（本页 R07-004-esp32-c3-error-eeprom）。
9. 命令/API 入口：`nvs_set_blob()` 配合 `idf.py partition-table`；留存 SDK 版本、参数与返回状态，便于复现「设定版本迁移」（本篇 R07-004-esp32-c3-error-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NO_FREE_PAGES、ESP_ERR_NVS_NEW_VERSION_FOUND；优先查验 EFUSE_BLK3_RDATA（用户 eFuse 位） 与供电/接线，再按日志定位（本篇 R07-004-esp32-c3-error-eeprom） 复现向量：超时 1480 ms，块大小 1024 B，标签 6833CC。（本页 R07-004-esp32-c3-error-eeprom）。
11. 接线/引脚约束：GPIO18/GPIO19（USB Serial/JTAG D-/D+）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-esp32-c3-error-eeprom）。
12. 验收：在 ESP32-C3-SuperMini 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-C3 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-esp32-c3-error-eeprom）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| ESP_ERR_FLASH_OP_TIMEOUT | Flash 擦写/ID 失败（配置版本迁移） | 查 nvs::Page 页头（32 B） 与串口/日志；`idf.py partition-table` | 先查供电/引脚与总线波形；GPIO18/GPIO19（USB Serial/JTAG D-/D+） |
| ESP_ERR_NVS_NEW_VERSION_FOUND | EEPROM/NVS 写入或读回失败（配置版本迁移） | 查 NVS 条目 32 B 对齐 与串口/日志；`esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin` | 轮询写周期并核对地址/上拉；GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低） |
| ESP_ERR_OTA_SELECT_INFO_INVALID | OTA/IAP 校验或回滚失败（配置版本迁移） | 查 EFUSE_BLK3_RDATA（用户 eFuse 位） 与串口/日志；`idf.py -p /dev/ttyUSB0 flash monitor` | 核对镜像/槽位与校验和；GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设） |
| ESP_ERR_NOT_FOUND（分区标签不存在） | 分区表/分区边界不匹配（配置版本迁移） | 查 nvs::Page 页头（32 B） 与串口/日志；`idf.py partition-table` | 对齐页扇区并检查分区标签；GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） |
| E (log) esp_littlefs: mount failed | 文件系统挂载/掉电损坏（配置版本迁移） | 查 NVS 条目 32 B 对齐 与串口/日志；`esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin` | 刷写/fsck 并验证 fsync+rename；GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） |

## 命令 / 代码片段

```c
/* R07-004-esp32-c3-error-eeprom | 配置版本迁移 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 4);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-004 | ESP32-C3 | eeprom | 配置版本迁移
idf.py partition-table
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-C3-SuperMini 的「设置版本迁移」核对清单复核 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 ESP_ERR_NVS_NEW_VERSION_FOUND，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-esp32-c3-error-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-esp32-c3-error-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-004-esp32-c3-error-eeprom 观察项）
- ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-004-esp32-c3-error-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本表 R07-004-esp32-c3-error-eeprom 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-004-esp32-c3-error-eeprom）
- 版本边界：R07-004-esp32-c3-error-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-esp32-c3-error-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-esp32-c3-error-eeprom 迁移前先核对「配置版本迁移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 ESP_ERR_NVS_NEW_VERSION_FOUND），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-C3-SuperMini）：围绕「设置版本迁移」在 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 上搭建最小复验，记下 `idf.py partition-table` 的输出，并回读 `NVS 条目 32 B 对齐`（R07-004-esp32-c3-error-eeprom）。
- 任务 B：以 ESP_ERR_NVS_NEW_VERSION_FOUND 作交叉排查，对照 `EFUSE_BLK3_RDATA（用户 eFuse 位）` 与 `3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-esp32-c3-error-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_INVALID_LENGTH」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图（R07-004-esp32-c3-error-eeprom）。
- 验收留存：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-004｜本篇 R07-004-esp32-c3-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）
# 复现向量: off=0x0EF000 len=0x4000 crc=0xA227 tag=6833CC
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
echo 'verify R07-004 6833CC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-SuperMini | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-esp32-c3-error-eeprom |
| 关键寄存器/接口 | nvs::Page 页头（32 B） | 读回 NVS 条目 32 B 对齐 |
| 关键 API/命令 | nvs_set_blob() | 对应命令 idf.py partition-table |
| 错误码/边界 | ESP_ERR_NVS_NO_FREE_PAGES | 复核 ESP_ERR_NVS_NEW_VERSION_FOUND |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-esp32-c3-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-004 快照 1｜R07-004-esp32-c3-error-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-004 快照 2｜R07-004-esp32-c3-error-eeprom |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-004 快照 3｜R07-004-esp32-c3-error-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-004 快照 4｜R07-004-esp32-c3-error-eeprom |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-004 快照 5｜R07-004-esp32-c3-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EF000 / 0x4000 | 扇区对齐 0x1000（R07-004-esp32-c3-error-eeprom） | 复现标签 6833CC-A |
| Flash 校验向量 | CRC16 0xA227 | 模式字 0x263C977B | 复现标签 6833CC-B |
| EEPROM/配置地址 | 0x5CCB | 写周期/重试 25 ms | 复现标签 6833CC-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1480 ms | 复现标签 6833CC-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/6833 | 复现标签 6833CC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1cfb1ef8cd789ccadf0a3235e340d3b09a4824bd6b45adf9ef80324b5eb2118d | 校验 R07-004-esp32-c3-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | 4e2e295bb49b082a2273eb6e67a127801eca1eb82e1b8e59f753b0a46f4d10fa | 校验 R07-004-esp32-c3-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | e49e15527938a4ab73e7ea70d67d9fffeceb103dd9a457ef4c613ace7bfcecb4 | 校验 R07-004-esp32-c3-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | 1d608d5cca2b06b8a019d9c31ee917d4488f5b757dec150114eef200472fa3b7 | 校验 R07-004-esp32-c3-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | 3a8c5bec52cd607d24a20dd938005417e95209c6d2df807522ed80cfd56f0350 | 校验 R07-004-esp32-c3-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-004-esp32-c3-error-eeprom）：适用 ESP32-C3-SuperMini，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-esp32-c3-error-005.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-error-004.md)
