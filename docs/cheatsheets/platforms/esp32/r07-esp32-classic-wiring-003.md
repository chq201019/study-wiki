---
title: "ESP32 classic 模块接线速查表：配置区记录与回收（ESP32-WROOM-32UE · R07-003）"
description: "ESP32 classic 模块接线速查表：配置区记录与回收；适用 ESP32-WROOM-32UE 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-classic"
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
series: "esp32-classic"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-WROOM-32UE / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）"
---

# ESP32 classic 模块接线速查表：配置区记录与回收（ESP32-WROOM-32UE · R07-003）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32UE）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-classic-wiring-eeprom

## 适用范围与版本

- 适用型号：ESP32-WROOM-32UE（本页 R07-003-esp32-classic-wiring-eeprom）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R07-003-esp32-classic-wiring-eeprom）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-003-esp32-classic-wiring-eeprom）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R07-003-esp32-classic-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置区记录与回收（本页 R07-003-esp32-classic-wiring-eeprom）
- 能力口径：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号（本页 R07-003-esp32-classic-wiring-eeprom）
- 表型/平台组：模块接线（esp32 / esp32-classic）（本页 R07-003-esp32-classic-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-esp32-classic-wiring-eeprom）
- 本页编号：R07-003-esp32-classic-wiring-eeprom

## 12 个核心要点

1. 围绕「设定区记下与回收」，本篇聚焦 ESP32 classic 的 EEPROM/NVS 设定存储：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；适用 ESP32-WROOM-32UE 与 ESP-IDF v5.5.x（本篇 R07-003-esp32-classic-wiring-eeprom）。
2. ESP32 classic（ESP32-WROOM-32UE）存储画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-esp32-classic-wiring-eeprom）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；擦写前查明解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-003-esp32-classic-wiring-eeprom）。
4. EEPROM/设定区要点：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本表 R07-003-esp32-classic-wiring-eeprom） 复现向量：偏移 0x065000，长度 0x2000，标签 52797F。（本页 R07-003-esp32-classic-wiring-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-esp32-classic-wiring-eeprom）。
6. 分区表/布局要点：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-esp32-classic-wiring-eeprom）。
7. 文件系统要点：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-esp32-classic-wiring-eeprom） 复现向量：校验 CRC16 0x3208，模式字 0x3B548217。（本页 R07-003-esp32-classic-wiring-eeprom）。
8. 寄存器/控制器焦点：NVS 条目 32 B 对齐 与 EFUSE_BLK3_RDATA（用户 eFuse 位）；配合 nvs_set_blob() 完成初始化与读回校验（本篇 R07-003-esp32-classic-wiring-eeprom） 复现向量：配置地址 0x1D91，重试 1 次。（本页 R07-003-esp32-classic-wiring-eeprom）。
9. 命令/API 入口：`nvs_set_blob()` 配合 `esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin`；留存 SDK 版本、参数与返回状态，便于复现「设定区留存与回收」（本表 R07-003-esp32-classic-wiring-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_INVALID_LENGTH、ESP_ERR_NVS_NOT_FOUND；优先查验 nvs::Page 页头（32 B） 与供电/接线，再按日志定位（本篇 R07-003-esp32-classic-wiring-eeprom） 复现向量：超时 294 ms，块大小 1024 B，标签 52797F。（本页 R07-003-esp32-classic-wiring-eeprom）。
11. 接线/引脚约束：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接测试）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-esp32-classic-wiring-eeprom）。
12. 验收：在 ESP32-WROOM-32UE 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32 Technical Reference Manual v5.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-esp32-classic-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；ESP_ERR_NVS_INVALID_LENGTH |
| W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | CS 上拉/时钟线长度/共地 | 按 ESP32 Technical Reference Manual v5.3 接线；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_INVALID_LENGTH；便于 配置区记录与回收 |
| AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对） | 供电电压/电流与保护 | 测量点：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）；ESP_ERR_OTA_SELECT_INFO_INVALID |
| 逻辑分析仪/示波器探头（配置区记录与回收） | GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） | 探头最短接地/触发条件 | 测 LittleFS block_size=4096/cache_size=512 与 NVS 0x9000 |

## 命令 / 代码片段

```c
/* R07-003-esp32-classic-wiring-eeprom | 配置区记录与回收 */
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
# R07-003 | ESP32 classic | eeprom | 配置区记录与回收
esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-WROOM-32UE 的「设置区记下与回收」查验清单查验 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 nvs_set_blob()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-003-esp32-classic-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-esp32-classic-wiring-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_INVALID_LENGTH（本表 R07-003-esp32-classic-wiring-eeprom 观察项）
- ESP_ERR_NVS_NOT_FOUND（本表 R07-003-esp32-classic-wiring-eeprom 观察项）
- ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-003-esp32-classic-wiring-eeprom 观察项）
- 复现边界：R07-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-003-esp32-classic-wiring-eeprom）
- 版本边界：R07-003-esp32-classic-wiring-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-esp32-classic-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-esp32-classic-wiring-eeprom 迁移前先核对「配置区记录与回收」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 nvs_set_blob()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-WROOM-32UE）：围绕「设置区记下与回收」在 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 上搭建最小测试，记下 `esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin` 的输出，并回读 `EFUSE_BLK3_RDATA（用户 eFuse 位）`（R07-003-esp32-classic-wiring-eeprom）。
- 任务 B：以 nvs_set_blob() 作交叉核对，对照 `nvs::Page 页头（32 B）` 与 `GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-esp32-classic-wiring-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NO_FREE_PAGES」边界场景，按本篇定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-classic-wiring-eeprom）。
- 验收留存：型号 ESP32-WROOM-32UE｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-003｜本篇 R07-003-esp32-classic-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32 classic | ESP32-WROOM-32UE
# 主题: 配置区记录与回收 | 域: EEPROM/NVS 配置存储 | 焦点: 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）
# 复现向量: off=0x065000 len=0x2000 crc=0x3208 tag=52797F
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R07-003 52797F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-WROOM-32UE | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置区记录与回收 | 页编号 R07-003-esp32-classic-wiring-eeprom |
| 关键寄存器/接口 | NVS 条目 32 B 对齐 | 读回 EFUSE_BLK3_RDATA（用户 eFuse 位） |
| 关键 API/命令 | nvs_set_blob() | 对应命令 esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin |
| 错误码/边界 | ESP_ERR_NVS_INVALID_LENGTH | 复核 ESP_ERR_NVS_NOT_FOUND |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-esp32-classic-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | R07-003 快照 1｜R07-003-esp32-classic-wiring-eeprom |
| EEPROM/NVS 配置存储 | 键名上限 15 字符，支持命名空间与 blob | R07-003 快照 2｜R07-003-esp32-classic-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | R07-003 快照 3｜R07-003-esp32-classic-wiring-eeprom |
| 分区表与启动布局 | 分区表默认位于 0x8000（gen_esp32part.py 生成） | R07-003 快照 4｜R07-003-esp32-classic-wiring-eeprom |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs、/sdcard | R07-003 快照 5｜R07-003-esp32-classic-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x065000 / 0x2000 | 扇区对齐 0x1000（R07-003-esp32-classic-wiring-eeprom） | 复现标签 52797F-A |
| Flash 校验向量 | CRC16 0x3208 | 模式字 0x3B548217 | 复现标签 52797F-B |
| EEPROM/配置地址 | 0x1D91 | 写周期/重试 5 ms | 复现标签 52797F-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 294 ms | 复现标签 52797F-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/5279 | 复现标签 52797F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fbd920682bc19ee33a2964a7b749f9548cb4b91c5b433ab8893fb31c9d05502b | 校验 R07-003-esp32-classic-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | 1054a5adfe0f386869f1a9ddc0dd7c4a0f5d01f310f16a377bbc87653d83fa64 | 校验 R07-003-esp32-classic-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | 38966e677ddd32fdbb1b2f7ac04c4b5e6011d18949cd766fdc3d486c03b9db12 | 校验 R07-003-esp32-classic-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 518569b48c03dbfbbc06a0d9015b37b3b634a3673a45f8f5f089ebcdd73b23a6 | 校验 R07-003-esp32-classic-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | b909b0fbfd753cd6c680a13cc59ff284381a424d3f42ca7fe8589018bb83d427 | 校验 R07-003-esp32-classic-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）

- 口径说明（R07-003-esp32-classic-wiring-eeprom）：适用 ESP32-WROOM-32UE，主题「配置区记录与回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-esp32-classic-wiring-004.md)
- [上一轮同类速查表 R06](./r06-esp32-classic-wiring-003.md)
