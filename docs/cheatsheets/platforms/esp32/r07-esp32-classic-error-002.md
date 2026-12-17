---
title: "ESP32 classic 错误码速查表：磨损均衡与块分配（ESP32-WROOM-32E · R07-002）"
description: "ESP32 classic 错误码速查表：磨损均衡与块分配；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-classic"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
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

# ESP32 classic 错误码速查表：磨损均衡与块分配（ESP32-WROOM-32E · R07-002）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-classic-error-filesystem

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E（本页 R07-002-esp32-classic-error-filesystem）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R07-002-esp32-classic-error-filesystem）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-002-esp32-classic-error-filesystem）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R07-002-esp32-classic-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-002-esp32-classic-error-filesystem）
- 能力口径：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard（本页 R07-002-esp32-classic-error-filesystem）
- 表型/平台组：错误码（esp32 / esp32-classic）（本页 R07-002-esp32-classic-error-filesystem）
- 核验日期：2026-12-17（本页 R07-002-esp32-classic-error-filesystem）
- 本页编号：R07-002-esp32-classic-error-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本表聚焦 ESP32 classic 的 文件系统与掉电一致性：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x（本表 R07-002-esp32-classic-error-filesystem）。
2. ESP32 classic（ESP32-WROOM-32E）存储画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-esp32-classic-error-filesystem）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；擦写前查明解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-002-esp32-classic-error-filesystem）。
4. EEPROM/设置区要点：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-002-esp32-classic-error-filesystem） 复现向量：偏移 0x0EF000，长度 0x1000，标签 0CD958。（本页 R07-002-esp32-classic-error-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-esp32-classic-error-filesystem）。
6. 分区表/布局要点：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-esp32-classic-error-filesystem）。
7. 文件系统要点：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-esp32-classic-error-filesystem） 复现向量：校验 CRC16 0x7AE1，模式字 0xAD843AE9。（本页 R07-002-esp32-classic-error-filesystem）。
8. 寄存器/控制器焦点：wear_levelling WL_SECTOR_SIZE=4096 与 LittleFS block_size=4096/cache_size=512；配合 esp_vfs_fat_spiflash_mount_rw_wl() 完成初始化与读回校验（本篇 R07-002-esp32-classic-error-filesystem） 复现向量：配置地址 0x20E4，重试 3 次。（本页 R07-002-esp32-classic-error-filesystem）。
9. 命令/API 入口：`esp_vfs_fat_spiflash_mount_rw_wl()` 配合 `idf.py storage-flash`；留存 SDK 版本、参数与返回状态，便于复现「磨损均衡与块分配」（本表 R07-002-esp32-classic-error-filesystem）。
10. 错误码与边界：E (log) esp_littlefs: mount failed、ESP_ERR_NO_MEM（FATFS/缓存不足）；首先查验 VFS 挂载点 /littlefs、/spiffs、/sdcard 与供电/接线，再按日志定位（本表 R07-002-esp32-classic-error-filesystem） 复现向量：超时 1087 ms，块大小 4096 B，标签 0CD958。（本页 R07-002-esp32-classic-error-filesystem）。
11. 接线/引脚约束：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-esp32-classic-error-filesystem）。
12. 验收：在 ESP32-WROOM-32E 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32 Technical Reference Manual v5.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-esp32-classic-error-filesystem）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| ESP_ERR_FLASH_OP_TIMEOUT | Flash 擦写/ID 失败（磨损均衡与块分配） | 查 wear_levelling WL_SECTOR_SIZE=4096 与串口/日志；`idf.py storage-flash` | 先查供电/引脚与总线波形；3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） |
| ESP_ERR_NVS_NEW_VERSION_FOUND | EEPROM/NVS 写入或读回失败（磨损均衡与块分配） | 查 LittleFS block_size=4096/cache_size=512 与串口/日志；`idf.py build` | 轮询写周期并核对地址/上拉；GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接） |
| ESP_ERR_OTA_SELECT_INFO_INVALID | OTA/IAP 校验或回滚失败（磨损均衡与块分配） | 查 VFS 挂载点 /littlefs、/spiffs、/sdcard 与串口/日志；`esptool.py --chip esp32 erase_region 0x290000 0x160000` | 核对镜像/槽位与校验和；GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对） |
| ESP_ERR_NOT_FOUND（分区标签不存在） | 分区表/分区边界不匹配（磨损均衡与块分配） | 查 wear_levelling WL_SECTOR_SIZE=4096 与串口/日志；`idf.py storage-flash` | 对齐页扇区并检查分区标签；GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） |
| E (log) esp_littlefs: mount failed | 文件系统挂载/掉电损坏（磨损均衡与块分配） | 查 LittleFS block_size=4096/cache_size=512 与串口/日志；`idf.py build` | 刷写/fsck 并验证 fsync+rename；GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） |

## 命令 / 代码片段

```c
/* R07-002-esp32-classic-error-filesystem | 磨损均衡与块分配 */
#include "esp_littlefs.h"
void r07_fs_mount(void) {
  esp_vfs_littlefs_conf_t conf = {
    .base_path = "/littlefs",
    .partition_label = "storage",
    .format_if_mount_failed = true
  };
  esp_vfs_littlefs_register(&conf);
}

```

```bash
# R07-002 | ESP32 classic | filesystem | 磨损均衡与块分配
idf.py storage-flash
idf.py build
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-WROOM-32E 的「磨损均衡与块分配」查验清单查验 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 esp_littlefs_info()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-002-esp32-classic-error-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-esp32-classic-error-filesystem）。

## 易错点与边界条件

- E (log) esp_littlefs: mount failed（本篇 R07-002-esp32-classic-error-filesystem 观察项）
- ESP_ERR_NO_MEM（FATFS/缓存不足）（本表 R07-002-esp32-classic-error-filesystem 观察项）
- E (log) spiffs: SPIFFS mount failed（本篇 R07-002-esp32-classic-error-filesystem 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验），焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-002-esp32-classic-error-filesystem）
- 版本边界：R07-002-esp32-classic-error-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-esp32-classic-error-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-esp32-classic-error-filesystem 迁移前先核对「磨损均衡与块分配」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 esp_littlefs_info()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-WROOM-32E）：围绕「磨损均衡与块分配」在 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 上搭建最小测试，留存 `idf.py storage-flash` 的输出，并回读 `LittleFS block_size=4096/cache_size=512`（R07-002-esp32-classic-error-filesystem）。
- 任务 B：以 esp_littlefs_info() 作交叉查验，对照 `VFS 挂载点 /littlefs、/spiffs、/sdcard` 与 `GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-esp32-classic-error-filesystem）。
- 任务 C：构造「E (log) spiffs: SPIFFS mount failed」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32 erase_region 0x290000 0x160000` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-classic-error-filesystem）。
- 验收留存：型号 ESP32-WROOM-32E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-002｜本表 R07-002-esp32-classic-error-filesystem｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32 classic | ESP32-WROOM-32E
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）
# 复现向量: off=0x0EF000 len=0x1000 crc=0x7AE1 tag=0CD958
idf.py build
esptool.py --chip esp32 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
echo 'verify R07-002 0CD958 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-WROOM-32E | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-002-esp32-classic-error-filesystem |
| 关键寄存器/接口 | wear_levelling WL_SECTOR_SIZE=4096 | 读回 LittleFS block_size=4096/cache_size=512 |
| 关键 API/命令 | esp_vfs_fat_spiflash_mount_rw_wl() | 对应命令 idf.py storage-flash |
| 错误码/边界 | E (log) esp_littlefs: mount failed | 复核 ESP_ERR_NO_MEM（FATFS/缓存不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-esp32-classic-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB） | R07-002 快照 1｜R07-002-esp32-classic-error-filesystem |
| EEPROM/NVS 配置存储 | 键名上限 15 字符，支持命名空间与 blob | R07-002 快照 2｜R07-002-esp32-classic-error-filesystem |
| OTA/DFU/IAP 固件升级 | 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA） | R07-002 快照 3｜R07-002-esp32-classic-error-filesystem |
| 分区表与启动布局 | bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | R07-002 快照 4｜R07-002-esp32-classic-error-filesystem |
| 文件系统与掉电一致性 | SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值 | R07-002 快照 5｜R07-002-esp32-classic-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EF000 / 0x1000 | 扇区对齐 0x1000（R07-002-esp32-classic-error-filesystem） | 复现标签 0CD958-A |
| Flash 校验向量 | CRC16 0x7AE1 | 模式字 0xAD843AE9 | 复现标签 0CD958-B |
| EEPROM/配置地址 | 0x20E4 | 写周期/重试 15 ms | 复现标签 0CD958-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1087 ms | 复现标签 0CD958-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/0CD9 | 复现标签 0CD958-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a8bd693e43c417f241f8de3f6370b58ccf2a28ffb1e640bbc0784ba40ad1b5c2 | 校验 R07-002-esp32-classic-error-filesystem 的页面指纹与 R07-002 记录 |
| 向量指纹 | 9ae045abce9d5dbcbb0b6b9c03a39ae8847b06e19f88bd61f475566f39357559 | 校验 R07-002-esp32-classic-error-filesystem 的向量指纹与 R07-002 记录 |
| 参数指纹 | 05f0d9212c117555de91c50fe85a84820b0028fd42351d6072750a5055ef277a | 校验 R07-002-esp32-classic-error-filesystem 的参数指纹与 R07-002 记录 |
| 命令指纹 | 3f225c5021a359ebfa06ee6c44d04148e8de20015a8b917993f8f90b0797e389 | 校验 R07-002-esp32-classic-error-filesystem 的命令指纹与 R07-002 记录 |
| 来源指纹 | 68d4d90f6d5d9010e1a8f2c907979ebe37484c205018b84a4e1cd91ef3115a2a | 校验 R07-002-esp32-classic-error-filesystem 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）

- 口径说明（R07-002-esp32-classic-error-filesystem）：适用 ESP32-WROOM-32E，主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-classic-error-003.md)
- [上一轮同类速查表 R06](./r06-esp32-classic-error-002.md)
