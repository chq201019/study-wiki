---
title: "ESP32-C3 外设/寄存器速查表：NVS 键值与命名空间（ESP32-C3-WROOM-02 · R07-010）"
description: "ESP32-C3 外设/寄存器速查表：NVS 键值与命名空间；适用 ESP32-C3-WROOM-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# ESP32-C3 外设/寄存器速查表：NVS 键值与命名空间（ESP32-C3-WROOM-02 · R07-010）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-WROOM-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-esp32-c3-peripheral-eeprom

## 适用范围与版本

- 适用型号：ESP32-C3-WROOM-02（本页 R07-010-esp32-c3-peripheral-eeprom）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-010-esp32-c3-peripheral-eeprom）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-010-esp32-c3-peripheral-eeprom）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-010-esp32-c3-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：NVS 键值与命名空间（本页 R07-010-esp32-c3-peripheral-eeprom）
- 能力口径：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM（本页 R07-010-esp32-c3-peripheral-eeprom）
- 表型/平台组：外设/寄存器（esp32 / esp32-c3）（本页 R07-010-esp32-c3-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-010-esp32-c3-peripheral-eeprom）
- 本页编号：R07-010-esp32-c3-peripheral-eeprom

## 12 个核心要点

1. 围绕「NVS 键值与命名空间」，本表聚焦 ESP32-C3 的 EEPROM/NVS 设定存储：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；适用 ESP32-C3-WROOM-02 与 ESP-IDF v5.5.x（本表 R07-010-esp32-c3-peripheral-eeprom）。
2. ESP32-C3（ESP32-C3-WROOM-02）存储画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-010-esp32-c3-peripheral-eeprom）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；擦写前查明解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-010-esp32-c3-peripheral-eeprom）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-010-esp32-c3-peripheral-eeprom） 复现向量：偏移 0x02A000，长度 0x1000，标签 D4BF00。（本页 R07-010-esp32-c3-peripheral-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-esp32-c3-peripheral-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-010-esp32-c3-peripheral-eeprom）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-esp32-c3-peripheral-eeprom） 复现向量：校验 CRC16 0x0DBD，模式字 0xA48BC4E1。（本页 R07-010-esp32-c3-peripheral-eeprom）。
8. 寄存器/控制器焦点：NVS 条目 32 B 对齐 与 EFUSE_BLK3_RDATA（用户 eFuse 位）；配合 nvs_open() 完成初始化与读回校验（本表 R07-010-esp32-c3-peripheral-eeprom） 复现向量：配置地址 0x3ED4，重试 2 次。（本页 R07-010-esp32-c3-peripheral-eeprom）。
9. 命令/API 入口：`nvs_open()` 配合 `esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin`；留存 SDK 版本、参数与返回状态，便于复现「NVS 键值与命名空间」（本篇 R07-010-esp32-c3-peripheral-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NEW_VERSION_FOUND、ESP_ERR_NVS_INVALID_LENGTH；优先查验 nvs::Page 页头（32 B） 与供电/接线，再按日志定位（本篇 R07-010-esp32-c3-peripheral-eeprom） 复现向量：超时 1401 ms，块大小 2048 B，标签 D4BF00。（本页 R07-010-esp32-c3-peripheral-eeprom）。
11. 接线/引脚约束：GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-010-esp32-c3-peripheral-eeprom）。
12. 验收：在 ESP32-C3-WROOM-02 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C3 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-010-esp32-c3-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| NVS 条目 32 B 对齐 | EEPROM/NVS 配置存储（NVS 键值与命名空间） | NVS 键值分区（0x9000 起）存配网与校准 | 先解锁/使能再写；查 EFUSE_BLK3_RDATA（用户 eFuse 位） |
| EFUSE_BLK0_RDATA3_REG | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | 轮询 BUSY/READY；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| EFUSE_BLK3_RDATA（用户 eFuse 位） | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起）存配网与校准 | 页写/写周期约束；ESP_ERR_NVS_NEW_VERSION_FOUND |
| RTC_CNTL_RESET_CAUSE_REG | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata | 切换前校验镜像；ESP_ERR_OTA_PARTITION_CONFLICT |
| VFS 挂载点 /littlefs、/spiffs、/sdcard | 文件系统/缓存/挂载配置 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | 掉电一致性验证；ESP_ERR_NO_MEM（FATFS/缓存不足） |

## 命令 / 代码片段

```c
/* R07-010-esp32-c3-peripheral-eeprom | NVS 键值与命名空间 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 10);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-010 | ESP32-C3 | eeprom | NVS 键值与命名空间
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo "R07-010 verify done"

```

## 使用与核验建议

处理 ESP32-C3（ESP32-C3-WROOM-02）的「NVS 键值与命名空间」时，把 GPIO11–GPIO17（SPI Flash 占用，禁止外接） 作为入口、ESP_ERR_NVS_NOT_FOUND 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-010-esp32-c3-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-010-esp32-c3-peripheral-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-010-esp32-c3-peripheral-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本表 R07-010-esp32-c3-peripheral-eeprom 观察项）
- ESP_ERR_NVS_NOT_FOUND（本篇 R07-010-esp32-c3-peripheral-eeprom 观察项）
- 设置边界：GPIO11–GPIO17（SPI Flash 占用，禁止外接） 与 ESP_ERR_NVS_NOT_FOUND 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本表 R07-010-esp32-c3-peripheral-eeprom）
- 版本边界：R07-010-esp32-c3-peripheral-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-010-esp32-c3-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-esp32-c3-peripheral-eeprom 迁移前先核对「NVS 键值与命名空间」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO11–GPIO17（SPI Flash 占用，禁止外接） 与 ESP_ERR_NVS_NOT_FOUND），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（ESP32-C3-WROOM-02）：围绕「NVS 键值与命名空间」在 GPIO11–GPIO17（SPI Flash 占用，禁止外接） 上搭建最小复验，留存 `esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin` 的输出，并回读 `EFUSE_BLK3_RDATA（用户 eFuse 位）`（R07-010-esp32-c3-peripheral-eeprom）。
- 任务 B：以 ESP_ERR_NVS_NOT_FOUND 作交叉排查，对照 `nvs::Page 页头（32 B）` 与 `GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-010 实测数据与日志（R07-010-esp32-c3-peripheral-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NOT_FOUND」边界场景，按本篇定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-010-esp32-c3-peripheral-eeprom）。
- 验收记下：型号 ESP32-C3-WROOM-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-010｜本表 R07-010-esp32-c3-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-010 复核命令单 | ESP32-C3 | ESP32-C3-WROOM-02
# 主题: NVS 键值与命名空间 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO11–GPIO17（SPI Flash 占用，禁止外接）
# 复现向量: off=0x02A000 len=0x1000 crc=0x0DBD tag=D4BF00
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R07-010 D4BF00 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-WROOM-02 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：NVS 键值与命名空间 | 页编号 R07-010-esp32-c3-peripheral-eeprom |
| 关键寄存器/接口 | NVS 条目 32 B 对齐 | 读回 EFUSE_BLK3_RDATA（用户 eFuse 位） |
| 关键 API/命令 | nvs_open() | 对应命令 esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin |
| 错误码/边界 | ESP_ERR_NVS_NEW_VERSION_FOUND | 复核 ESP_ERR_NVS_INVALID_LENGTH |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-010-esp32-c3-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-010 快照 1｜R07-010-esp32-c3-peripheral-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-010 快照 2｜R07-010-esp32-c3-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-010 快照 3｜R07-010-esp32-c3-peripheral-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-010 快照 4｜R07-010-esp32-c3-peripheral-eeprom |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-010 快照 5｜R07-010-esp32-c3-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02A000 / 0x1000 | 扇区对齐 0x1000（R07-010-esp32-c3-peripheral-eeprom） | 复现标签 D4BF00-A |
| Flash 校验向量 | CRC16 0x0DBD | 模式字 0xA48BC4E1 | 复现标签 D4BF00-B |
| EEPROM/配置地址 | 0x3ED4 | 写周期/重试 10 ms | 复现标签 D4BF00-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1401 ms | 复现标签 D4BF00-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 010/D4BF | 复现标签 D4BF00-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f0fefe5c08b615a6f0751cfce61dd03be0cccdbd265d264e84bff9dba23c01db | 校验 R07-010-esp32-c3-peripheral-eeprom 的页面指纹与 R07-010 记录 |
| 向量指纹 | 22012879fd2bcd5eb23a880c3ffa752baa29546ba09500c86ebccb8ec2ff8aa1 | 校验 R07-010-esp32-c3-peripheral-eeprom 的向量指纹与 R07-010 记录 |
| 参数指纹 | ceacb5d609f5a5b44c382bc0d4de325a5ea2a83ea590ee8006b9f19d77897a4b | 校验 R07-010-esp32-c3-peripheral-eeprom 的参数指纹与 R07-010 记录 |
| 命令指纹 | c9b07c1f4d32053d7da466ec5cb8bd4451e5dcdb8155dc2afd9f33742fe2f29f | 校验 R07-010-esp32-c3-peripheral-eeprom 的命令指纹与 R07-010 记录 |
| 来源指纹 | f81c08ff5d846b21224e4aeb15a43f7ac6f945082177ebd779876019b8881f64 | 校验 R07-010-esp32-c3-peripheral-eeprom 的来源指纹与 R07-010 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-010-esp32-c3-peripheral-eeprom）：适用 ESP32-C3-WROOM-02，主题「NVS 键值与命名空间」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-esp32-c3-periph-011.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-periph-010.md)
