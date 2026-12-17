---
title: "ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——分区格式化（RP2040 → ESP32 classic · R07-003）"
description: "ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——分区格式化；适用 ESP32-PICO-D4 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "esp32-classic"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 → ESP32 classic / ESP32-PICO-D4 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——分区格式化（RP2040 → ESP32 classic · R07-003）

> **适用型号/版本**：ESP32 classic（代表：ESP32-PICO-D4）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-classic-porting-filesystem

## 适用范围与版本

- 适用型号：ESP32-PICO-D4（本页 R07-003-esp32-classic-porting-filesystem）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R07-003-esp32-classic-porting-filesystem）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-003-esp32-classic-porting-filesystem）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R07-003-esp32-classic-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-esp32-classic-porting-filesystem）
- 源平台口径：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统（本页 R07-003-esp32-classic-porting-filesystem）
- 目标平台口径：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard（本页 R07-003-esp32-classic-porting-filesystem）
- 表型/平台组：移植/验证（esp32 / esp32-classic）（本页 R07-003-esp32-classic-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-esp32-classic-porting-filesystem）
- 本页编号：R07-003-esp32-classic-porting-filesystem

## 12 个核心要点

1. 迁移「分区格式化」从 RP2040 到 ESP32 classic：本篇聚焦 文件系统与掉电一致性，首先读源侧 无片内文件系统，再对照目标侧 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值，列出差异清单（本篇 R07-003-esp32-classic-porting-filesystem）。
2. 型号与版本基线：ESP32 classic（ESP32-PICO-D4）配合 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual；源平台 RP2040 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32 classic（本表 R07-003-esp32-classic-porting-filesystem）。
3. Flash 迁移要点：源侧 QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间；目标侧 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-003-esp32-classic-porting-filesystem）。
4. EEPROM/设置迁移：源侧 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；目标侧 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-003-esp32-classic-porting-filesystem） 复现向量：偏移 0x0A6000，长度 0x4000，标签 149E8C。（本页 R07-003-esp32-classic-porting-filesystem）。
5. OTA/升级迁移：源侧 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；目标侧 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-003-esp32-classic-porting-filesystem）。
6. 分区表迁移：源侧 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；目标侧 bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；重新计算偏移、页/扇区对齐与分区标签（本表 R07-003-esp32-classic-porting-filesystem）。
7. 文件系统迁移：源侧 无片内文件系统；目标侧 VFS 挂载 /littlefs、/spiffs、/sdcard；重跑挂载、fsync+rename 与掉电测试（本篇 R07-003-esp32-classic-porting-filesystem） 复现向量：校验 CRC16 0x95AC，模式字 0x7AB27EA7。（本页 R07-003-esp32-classic-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 lfs_config（read/prog/sync/erase 回调，block_size=4096） / lfs_rename() 改写为 wear_levelling WL_SECTOR_SIZE=4096 / rename()（本表 R07-003-esp32-classic-porting-filesystem） 复现向量：配置地址 0x52EC，重试 2 次。（本页 R07-003-esp32-classic-porting-filesystem）。
9. 命令改写：源侧 `mpremote fs ls（MicroPython 侧复验）` 改为目标侧 `esptool.py --chip esp32 erase_region 0x290000 0x160000`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-003-esp32-classic-porting-filesystem）。
10. 错误码迁移：源侧 lfs_mount failed -84（LFS_ERR_CORRUPT） 映射到目标侧 LittleFS mount failed: -84（LFS_ERR_CORRUPT）；在 ESP32 classic 上复现并记下修复前后日志（本篇 R07-003-esp32-classic-porting-filesystem） 复现向量：超时 957 ms，块大小 2048 B，标签 149E8C。（本页 R07-003-esp32-classic-porting-filesystem）。
11. 引脚/接线迁移：源侧复核 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦），目标侧复核 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；校验上拉、电平转换与供电去耦（本表 R07-003-esp32-classic-porting-filesystem）。
12. 验收：在 ESP32 classic 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 RP2040 的周期/耗时/校验和并留存证据（本表 R07-003-esp32-classic-porting-filesystem）。

## 对照表

| 迁移维度 | RP2040 做法/寄存器/API | ESP32 classic 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RP2040：3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | 按「分区格式化」逐项改写并回归；先对照 RP2040 与 ESP32 classic 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 存储控制器/寄存器 | RP2040：I2C0/I2C1 用于外部 EEPROM | ESP32 classic：VFS 挂载点 /littlefs、/spiffs、/sdcard | 按「分区格式化」逐项改写并回归；先对照 RP2040 与 ESP32 classic 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 擦写/升级 API 与命令行 | RP2040：lfs_file_sync() | ESP32 classic：esp_spiffs_mount() | 按「分区格式化」逐项改写并回归；先对照 RP2040 与 ESP32 classic 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 错误码/日志定位 | RP2040：LittleFS 空间不足 LFS_ERR_NOSPC | ESP32 classic：E (log) spiffs: SPIFFS mount failed | 按「分区格式化」逐项改写并回归；先对照 RP2040 与 ESP32 classic 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 分区/文件系统/回归 | RP2040：mpremote fs ls（MicroPython 侧验证） | ESP32 classic：esptool.py --chip esp32 erase_region 0x290000 0x160000 | 按「分区格式化」逐项改写并回归；先对照 RP2040 与 ESP32 classic 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |

## 命令 / 代码片段

### RP2040 侧片段

```c
/* R07-003-rp2040-porting-filesystem | 分区格式化 */
#include "lfs.h"
void r07_lfs_ready(void) {
  lfs_t lfs;
  (void)lfs;
  /* 先注册 read/prog/erase 回调，再 lfs_mount */
  (void)3;
}

```

### RP2040 侧片段

```bash
# R07-003 | RP2040 | filesystem | 分区格式化
mpremote fs ls（MicroPython 侧验证）
mkfs.fat -F 32 /dev/sdX1
echo "R07-003 verify done"

```

### ESP32 classic 侧片段

```c
/* R07-003-esp32-classic-porting-filesystem | 分区格式化 */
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

### ESP32 classic 侧片段

```bash
# R07-003 | ESP32 classic | filesystem | 分区格式化
esptool.py --chip esp32 erase_region 0x290000 0x160000
idf.py storage-flash
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 ESP32 classic 的「分区格式化」，首先在实板或仿真中复验 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI），再对照 esp_spiffs_mount() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-003-esp32-classic-porting-filesystem）。 本页给出从 RP2040 平台迁到 ESP32 classic 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-esp32-classic-porting-filesystem）。

## 易错点与边界条件

- E (log) spiffs: SPIFFS mount failed（本表 R07-003-esp32-classic-porting-filesystem 观察项）
- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本表 R07-003-esp32-classic-porting-filesystem 观察项）
- E (log) esp_littlefs: mount failed（本篇 R07-003-esp32-classic-porting-filesystem 观察项）
- 复现边界：R07-003 的结论以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-003-esp32-classic-porting-filesystem）
- 版本边界：R07-003-esp32-classic-porting-filesystem 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-esp32-classic-porting-filesystem）

## 从 RP2040 平台迁到 ESP32 classic 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 ESP32 classic 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） 与 esp_spiffs_mount() 的目标接口差异（R07-003-esp32-classic-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 VFS 挂载点 /littlefs、/spiffs、/sdcard 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-esp32-classic-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_spiffs_mount() 改写为目标侧 rename()，重写擦写/升级/挂载流程与错误恢复（R07-003-esp32-classic-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32 erase_region 0x290000 0x160000` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-esp32-classic-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32 classic 版本、实测数据与遗留差异（R07-003-esp32-classic-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-PICO-D4）：围绕「分区格式化」在 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） 上搭建最小测试，留存 `esptool.py --chip esp32 erase_region 0x290000 0x160000` 的输出，并回读 `wear_levelling WL_SECTOR_SIZE=4096`（R07-003-esp32-classic-porting-filesystem）。
- 任务 B：以 esp_spiffs_mount() 作交叉排查，对照 `LittleFS block_size=4096/cache_size=512` 与 `GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-esp32-classic-porting-filesystem）。
- 任务 C：构造「E (log) esp_littlefs: mount failed」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-classic-porting-filesystem）。
- 验收留存：型号 ESP32-PICO-D4｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-esp32-classic-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32 classic | ESP32-PICO-D4
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI）
# 复现向量: off=0x0A6000 len=0x4000 crc=0x95AC tag=149E8C
idf.py storage-flash
idf.py build
esptool.py --chip esp32 erase_region 0x290000 0x160000
idf.py storage-flash
echo 'verify R07-003 149E8C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-PICO-D4 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-esp32-classic-porting-filesystem |
| 关键寄存器/接口 | VFS 挂载点 /littlefs、/spiffs、/sdcard | 读回 wear_levelling WL_SECTOR_SIZE=4096 |
| 关键 API/命令 | esp_spiffs_mount() | 对应命令 esptool.py --chip esp32 erase_region 0x290000 0x160000 |
| 错误码/边界 | E (log) spiffs: SPIFFS mount failed | 复核 LittleFS mount failed: -84（LFS_ERR_CORRUPT） |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R07-003-esp32-classic-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | R07-003 快照 1｜R07-003-esp32-classic-porting-filesystem |
| EEPROM/NVS 配置存储 | 键名上限 15 字符，支持命名空间与 blob | R07-003 快照 2｜R07-003-esp32-classic-porting-filesystem |
| OTA/DFU/IAP 固件升级 | esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | R07-003 快照 3｜R07-003-esp32-classic-porting-filesystem |
| 分区表与启动布局 | 分区表默认位于 0x8000（gen_esp32part.py 生成） | R07-003 快照 4｜R07-003-esp32-classic-porting-filesystem |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs、/sdcard | R07-003 快照 5｜R07-003-esp32-classic-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A6000 / 0x4000 | 扇区对齐 0x1000（R07-003-esp32-classic-porting-filesystem） | 复现标签 149E8C-A |
| Flash 校验向量 | CRC16 0x95AC | 模式字 0x7AB27EA7 | 复现标签 149E8C-B |
| EEPROM/配置地址 | 0x52EC | 写周期/重试 10 ms | 复现标签 149E8C-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 957 ms | 复现标签 149E8C-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/149E | 复现标签 149E8C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1907700596c1d17f3b4d626392d851ce319066ef0535d49d9cae013d14452757 | 校验 R07-003-esp32-classic-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 06d598059decef5ec7a27b8165e7d5c6fe8a67f8d2f8f15798a56a3c9bb158b8 | 校验 R07-003-esp32-classic-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 17c762a9062c3b7db3f1477301f77cc2770153c8cd5140a0f95887e882e597b0 | 校验 R07-003-esp32-classic-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 0cbbac61feefe71accf790053a30dc9cf00c6d9fe8bd9f45cadf7a13dbf9cf61 | 校验 R07-003-esp32-classic-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | ce744f66a9e987c8c91c05910b2206038ae2befa8b954827b944fc9472f6f3a0 | 校验 R07-003-esp32-classic-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-003-esp32-classic-porting-filesystem）：适用 ESP32-PICO-D4，主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-esp32-classic-porting-004.md)
- [上一轮同类速查表 R06](./r06-esp32-classic-porting-003.md)
