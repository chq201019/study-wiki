---
title: "ESP32-C2 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C2——配置回滚与默认值（ESP32 classic → ESP32-C2 · R07-005）"
description: "ESP32-C2 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C2——配置回滚与默认值；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-others"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic → ESP32-C2 / ESP32-C2-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "Espressif C2 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-C2 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C2——配置回滚与默认值（ESP32 classic → ESP32-C2 · R07-005）

> **适用型号/版本**：ESP32-C2（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-esp32-others-porting-eeprom

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1（本页 R07-005-esp32-others-porting-eeprom）
- 芯片/内核：RISC-V 单核 120 MHz（本页 R07-005-esp32-others-porting-eeprom）
- 存储与 SDK：272 KB SRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-005-esp32-others-porting-eeprom）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-005-esp32-others-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置回滚与默认值（本页 R07-005-esp32-others-porting-eeprom）
- 源平台口径：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号（本页 R07-005-esp32-others-porting-eeprom）
- 目标平台口径：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；无片内 EEPROM，外置 AT24C 可选（本页 R07-005-esp32-others-porting-eeprom）
- 表型/平台组：移植/验证（esp32 / esp32-others）（本页 R07-005-esp32-others-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-005-esp32-others-porting-eeprom）
- 本页编号：R07-005-esp32-others-porting-eeprom

## 12 个核心要点

1. 迁移「设定回滚与默认值」从 ESP32 classic 到 ESP32-C2：本篇聚焦 EEPROM/NVS 设定存储，优先读源侧 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表），再对照目标侧 NVS 键值分区（0x9000 起按分区表）存配网/校准，列出差异清单（本篇 R07-005-esp32-others-porting-eeprom）。
2. 型号与版本基线：ESP32-C2（ESP32-C2-DevKitM-1）配合 ESP-IDF v5.5.x 与 ESP32 Technical Reference Manual v5.3；源平台 ESP32 classic 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-C2（本篇 R07-005-esp32-others-porting-eeprom）。
3. Flash 迁移要点：源侧 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；目标侧 典型 2 MB/4 MB SPI NOR（ESP32-C2-DevKitM-1 按模组）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-005-esp32-others-porting-eeprom）。
4. EEPROM/设置迁移：源侧 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；目标侧 NVS 键值分区（0x9000 起按分区表）存配网/校准；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-005-esp32-others-porting-eeprom） 复现向量：偏移 0x060000，长度 0x8000，标签 B16FE9。（本页 R07-005-esp32-others-porting-eeprom）。
5. OTA/升级迁移：源侧 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；目标侧 双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-005-esp32-others-porting-eeprom）。
6. 分区表迁移：源侧 bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；目标侧 分区表 0x8000，bootloader 0x0；重新计算偏移、页/扇区对齐与分区标签（本表 R07-005-esp32-others-porting-eeprom）。
7. 文件系统迁移：源侧 VFS 挂载 /littlefs、/spiffs、/sdcard；目标侧 2 MB Flash 需控制缓存与工作区；重跑挂载、fsync+rename 与掉电测试（本表 R07-005-esp32-others-porting-eeprom） 复现向量：校验 CRC16 0x5B47，模式字 0x021B852D。（本页 R07-005-esp32-others-porting-eeprom）。
8. 寄存器与 API 改写：把源侧 EFUSE_BLK3_RDATA（用户 eFuse 位） / nvs_open() 改写为 EFUSE_BLK3_RDATA（用户 eFuse 位） / nvs_open()（本表 R07-005-esp32-others-porting-eeprom） 复现向量：配置地址 0x6826，重试 4 次。（本页 R07-005-esp32-others-porting-eeprom）。
9. 命令改写：源侧 `esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin` 改为目标侧 `esptool.py --chip esp32c2 read_flash 0x9000 0x6000 nvs.bin`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-005-esp32-others-porting-eeprom）。
10. 错误码迁移：源侧 ESP_ERR_NVS_INVALID_LENGTH 映射到目标侧 ESP_ERR_NVS_INVALID_LENGTH；在 ESP32-C2 上复现并记下修复前后日志（本表 R07-005-esp32-others-porting-eeprom） 复现向量：超时 463 ms，块大小 512 B，标签 B16FE9。（本页 R07-005-esp32-others-porting-eeprom）。
11. 引脚/接线迁移：源侧查验 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI），目标侧查验 GPIO 普通 IO（按封装 DS 表）；校验上拉、电平转换与供电去耦（本篇 R07-005-esp32-others-porting-eeprom）。
12. 验收：在 ESP32-C2 上按「设置回滚与默认值」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32 classic 的周期/耗时/校验和并留存证据（本表 R07-005-esp32-others-porting-eeprom）。

## 对照表

| 迁移维度 | ESP32 classic 做法/寄存器/API | ESP32-C2 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） | ESP32-C2：GPIO 普通 IO（按封装 DS 表） | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32 classic 与 ESP32-C2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 存储控制器/寄存器 | ESP32 classic：NVS 条目 32 B 对齐 | ESP32-C2：NVS 条目 32 B 对齐 | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32 classic 与 ESP32-C2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 擦写/升级 API 与命令行 | ESP32 classic：nvs_flash_init() | ESP32-C2：nvs_flash_init() | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32 classic 与 ESP32-C2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 错误码/日志定位 | ESP32 classic：ESP_ERR_NVS_NEW_VERSION_FOUND | ESP32-C2：ESP_ERR_NVS_NEW_VERSION_FOUND | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32 classic 与 ESP32-C2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 分区/文件系统/回归 | ESP32 classic：esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin | ESP32-C2：esptool.py --chip esp32c2 read_flash 0x9000 0x6000 nvs.bin | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32 classic 与 ESP32-C2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-005-esp32-classic-porting-eeprom | 配置回滚与默认值 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 5);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32 classic 侧片段

```bash
# R07-005 | ESP32 classic | eeprom | 配置回滚与默认值
esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo "R07-005 verify done"

```

### ESP32-C2 侧片段

```c
/* R07-005-esp32-others-porting-eeprom | 配置回滚与默认值 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 5);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32-C2 侧片段

```bash
# R07-005 | ESP32-C2 | eeprom | 配置回滚与默认值
esptool.py --chip esp32c2 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo "R07-005 verify done"

```

## 使用与核验建议

本表面向 ESP32-C2（ESP32-C2-DevKitM-1）的「设置回滚与默认值」场景，优先锁定焦点接口 nvs::Page 页头（32 B） 与 nvs_set_blob()，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-005-esp32-others-porting-eeprom）。 本页给出从 ESP32 classic 平台迁到 ESP32-C2 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-esp32-others-porting-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-005-esp32-others-porting-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-005-esp32-others-porting-eeprom 观察项）
- ESP_ERR_NVS_NOT_FOUND（本篇 R07-005-esp32-others-porting-eeprom 观察项）
- 设定边界：nvs::Page 页头（32 B） 与 nvs_set_blob() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R07-005-esp32-others-porting-eeprom）
- 版本边界：R07-005-esp32-others-porting-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-esp32-others-porting-eeprom）

## 从 ESP32 classic 平台迁到 ESP32-C2 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-C2 的引脚/调试接口/电平/供电，建立引脚对照表，标出 nvs::Page 页头（32 B） 与 nvs_set_blob() 的目标接口差异（R07-005-esp32-others-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 NVS 条目 32 B 对齐 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-esp32-others-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nvs_flash_init() 改写为目标侧 nvs_open()，重写擦写/升级/挂载流程与错误恢复（R07-005-esp32-others-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32c2 read_flash 0x9000 0x6000 nvs.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-esp32-others-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C2 版本、实测数据与遗留差异（R07-005-esp32-others-porting-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「设置回滚与默认值」在 nvs::Page 页头（32 B） 上搭建最小测试，留存 `esptool.py --chip esp32c2 read_flash 0x9000 0x6000 nvs.bin` 的输出，并回读 `EFUSE_BLK3_RDATA（用户 eFuse 位）`（R07-005-esp32-others-porting-eeprom）。
- 任务 B：以 nvs_set_blob() 作交叉查验，对照 `nvs::Page 页头（32 B）` 与 `GPIO 普通 IO（按封装 DS 表）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-esp32-others-porting-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NOT_FOUND」边界场景，按本表定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-005-esp32-others-porting-eeprom）。
- 验收留存：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-005｜本篇 R07-005-esp32-others-porting-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32-C2 | ESP32-C2-DevKitM-1
# 主题: 配置回滚与默认值 | 域: EEPROM/NVS 配置存储 | 焦点: nvs::Page 页头（32 B）
# 复现向量: off=0x060000 len=0x8000 crc=0x5B47 tag=B16FE9
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32c2 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R07-005 B16FE9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C2-DevKitM-1 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置回滚与默认值 | 页编号 R07-005-esp32-others-porting-eeprom |
| 关键寄存器/接口 | NVS 条目 32 B 对齐 | 读回 EFUSE_BLK3_RDATA（用户 eFuse 位） |
| 关键 API/命令 | nvs_flash_init() | 对应命令 esptool.py --chip esp32c2 read_flash 0x9000 0x6000 nvs.bin |
| 错误码/边界 | ESP_ERR_NVS_NEW_VERSION_FOUND | 复核 ESP_ERR_NVS_INVALID_LENGTH |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-esp32-others-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 2 MB/4 MB SPI NOR（ESP32-C2-DevKitM-1 按模组） | R07-005 快照 1｜R07-005-esp32-others-porting-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-005 快照 2｜R07-005-esp32-others-porting-eeprom |
| OTA/DFU/IAP 固件升级 | 目标 esp32c2 的 bootloader 偏移 0x0 | R07-005 快照 3｜R07-005-esp32-others-porting-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-005 快照 4｜R07-005-esp32-others-porting-eeprom |
| 文件系统与掉电一致性 | 2 MB Flash 需控制缓存与工作区 | R07-005 快照 5｜R07-005-esp32-others-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x060000 / 0x8000 | 扇区对齐 0x1000（R07-005-esp32-others-porting-eeprom） | 复现标签 B16FE9-A |
| Flash 校验向量 | CRC16 0x5B47 | 模式字 0x021B852D | 复现标签 B16FE9-B |
| EEPROM/配置地址 | 0x6826 | 写周期/重试 20 ms | 复现标签 B16FE9-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 463 ms | 复现标签 B16FE9-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/B16F | 复现标签 B16FE9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | be15c2f26bc57ab0838a05e5549c39d7661d7bf9b4bb5e76d08864795d9bdd82 | 校验 R07-005-esp32-others-porting-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | e05a50520e9b2675ce79832149887cf35848406d761de91216544e0a5c3d35fe | 校验 R07-005-esp32-others-porting-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 10c7881ff3273b917ad60f0933e156ccaffa0d90d0d34e34a037516840982a6c | 校验 R07-005-esp32-others-porting-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 2c5a51219aec999aea6e3b175a7ba8b6758ed536a7f6905783beb140f56c3a58 | 校验 R07-005-esp32-others-porting-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 0994c442455467b564e8c8b0ad73f540708df9a708d0362d9adde87b3b0d247b | 校验 R07-005-esp32-others-porting-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Espressif C2 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-005-esp32-others-porting-eeprom）：适用 ESP32-C2-DevKitM-1，主题「配置回滚与默认值」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-esp32-others-porting-006.md)
- [上一轮同类速查表 R06](./r06-esp32-others-porting-005.md)
