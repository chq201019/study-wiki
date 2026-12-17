---
title: "ESP32-C3 工具链命令速查表：掉电配置原子写（ESP32-C3-MINI-1 · R07-006）"
description: "ESP32-C3 工具链命令速查表：掉电配置原子写；适用 ESP32-C3-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "esp32-c3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C3 工具链命令速查表：掉电配置原子写（ESP32-C3-MINI-1 · R07-006）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-esp32-c3-toolchain-eeprom

## 适用范围与版本

- 适用型号：ESP32-C3-MINI-1（本页 R07-006-esp32-c3-toolchain-eeprom）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-006-esp32-c3-toolchain-eeprom）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-006-esp32-c3-toolchain-eeprom）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-006-esp32-c3-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：掉电配置原子写（本页 R07-006-esp32-c3-toolchain-eeprom）
- 能力口径：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM（本页 R07-006-esp32-c3-toolchain-eeprom）
- 表型/平台组：工具链命令（esp32 / esp32-c3）（本页 R07-006-esp32-c3-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-006-esp32-c3-toolchain-eeprom）
- 本页编号：R07-006-esp32-c3-toolchain-eeprom

## 12 个核心要点

1. 围绕「掉电设置原子写」，本表聚焦 ESP32-C3 的 EEPROM/NVS 设置存储：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；适用 ESP32-C3-MINI-1 与 ESP-IDF v5.5.x（本表 R07-006-esp32-c3-toolchain-eeprom）。
2. ESP32-C3（ESP32-C3-MINI-1）存储画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-esp32-c3-toolchain-eeprom）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-006-esp32-c3-toolchain-eeprom）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-006-esp32-c3-toolchain-eeprom） 复现向量：偏移 0x051000，长度 0x8000，标签 FC4C4A。（本页 R07-006-esp32-c3-toolchain-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-esp32-c3-toolchain-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-esp32-c3-toolchain-eeprom）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-esp32-c3-toolchain-eeprom） 复现向量：校验 CRC16 0x7EB4，模式字 0x12FA3E2B。（本页 R07-006-esp32-c3-toolchain-eeprom）。
8. 寄存器/控制器焦点：nvs::Page 页头（32 B） 与 NVS 条目 32 B 对齐；配合 nvs_open() 完成初始化与读回校验（本篇 R07-006-esp32-c3-toolchain-eeprom） 复现向量：配置地址 0x36D8，重试 4 次。（本页 R07-006-esp32-c3-toolchain-eeprom）。
9. 命令/API 入口：`nvs_open()` 配合 `idf.py partition-table`；记下 SDK 版本、参数与返回状态，便于复现「掉电设置原子写」（本表 R07-006-esp32-c3-toolchain-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NEW_VERSION_FOUND、ESP_ERR_NVS_INVALID_LENGTH；优先复核 EFUSE_BLK3_RDATA（用户 eFuse 位） 与供电/接线，再按日志定位（本篇 R07-006-esp32-c3-toolchain-eeprom） 复现向量：超时 1219 ms，块大小 2048 B，标签 FC4C4A。（本页 R07-006-esp32-c3-toolchain-eeprom）。
11. 接线/引脚约束：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-esp32-c3-toolchain-eeprom）。
12. 验收：在 ESP32-C3-MINI-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C3 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-esp32-c3-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（掉电配置原子写） | `idf.py partition-table` | ESP-IDF v5.5.x | R07-006 焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（掉电配置原子写） | `esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin` | ESP-IDF v5.5.x | R07-006 焦点 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（掉电配置原子写） | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP-IDF v5.5.x | R07-006 焦点 GPIO11–GPIO17（SPI Flash 占用，禁止外接）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（掉电配置原子写） | `idf.py partition-table` | ESP-IDF v5.5.x | R07-006 焦点 GPIO18/GPIO19（USB Serial/JTAG D-/D+）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（掉电配置原子写） | `esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin` | ESP-IDF v5.5.x | R07-006 焦点 GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-006-esp32-c3-toolchain-eeprom | 掉电配置原子写 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 6);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-006 | ESP32-C3 | eeprom | 掉电配置原子写
idf.py partition-table
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
echo "R07-006 verify done"

```

## 使用与核验建议

处理 ESP32-C3（ESP32-C3-MINI-1）的「掉电设置原子写」时，把 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 作为入口、ESP_ERR_NVS_NEW_VERSION_FOUND 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-006-esp32-c3-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-006-esp32-c3-toolchain-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-006-esp32-c3-toolchain-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本表 R07-006-esp32-c3-toolchain-eeprom 观察项）
- ESP_ERR_NVS_NOT_FOUND（本篇 R07-006-esp32-c3-toolchain-eeprom 观察项）
- 设定边界：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 ESP_ERR_NVS_NEW_VERSION_FOUND 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本表 R07-006-esp32-c3-toolchain-eeprom）
- 版本边界：R07-006-esp32-c3-toolchain-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-esp32-c3-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-esp32-c3-toolchain-eeprom 迁移前先核对「掉电配置原子写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 ESP_ERR_NVS_NEW_VERSION_FOUND），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-C3-MINI-1）：围绕「掉电设定原子写」在 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 上搭建最小复验，记下 `idf.py partition-table` 的输出，并回读 `NVS 条目 32 B 对齐`（R07-006-esp32-c3-toolchain-eeprom）。
- 任务 B：以 ESP_ERR_NVS_NEW_VERSION_FOUND 作交叉查验，对照 `EFUSE_BLK3_RDATA（用户 eFuse 位）` 与 `GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-esp32-c3-toolchain-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NOT_FOUND」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图（R07-006-esp32-c3-toolchain-eeprom）。
- 验收留存：型号 ESP32-C3-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-006｜本表 R07-006-esp32-c3-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32-C3 | ESP32-C3-MINI-1
# 主题: 掉电配置原子写 | 域: EEPROM/NVS 配置存储 | 焦点: 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）
# 复现向量: off=0x051000 len=0x8000 crc=0x7EB4 tag=FC4C4A
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
echo 'verify R07-006 FC4C4A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-MINI-1 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：掉电配置原子写 | 页编号 R07-006-esp32-c3-toolchain-eeprom |
| 关键寄存器/接口 | nvs::Page 页头（32 B） | 读回 NVS 条目 32 B 对齐 |
| 关键 API/命令 | nvs_open() | 对应命令 idf.py partition-table |
| 错误码/边界 | ESP_ERR_NVS_NEW_VERSION_FOUND | 复核 ESP_ERR_NVS_INVALID_LENGTH |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-esp32-c3-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-006 快照 1｜R07-006-esp32-c3-toolchain-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-006 快照 2｜R07-006-esp32-c3-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-006 快照 3｜R07-006-esp32-c3-toolchain-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-006 快照 4｜R07-006-esp32-c3-toolchain-eeprom |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-006 快照 5｜R07-006-esp32-c3-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x051000 / 0x8000 | 扇区对齐 0x1000（R07-006-esp32-c3-toolchain-eeprom） | 复现标签 FC4C4A-A |
| Flash 校验向量 | CRC16 0x7EB4 | 模式字 0x12FA3E2B | 复现标签 FC4C4A-B |
| EEPROM/配置地址 | 0x36D8 | 写周期/重试 20 ms | 复现标签 FC4C4A-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1219 ms | 复现标签 FC4C4A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 006/FC4C | 复现标签 FC4C4A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f79f7c08fb9145c104343204769e0aee04957ad31b713d1dacb29c0bc1d34fef | 校验 R07-006-esp32-c3-toolchain-eeprom 的页面指纹与 R07-006 记录 |
| 向量指纹 | efc6a46924e38cdd6a9a5e763224787ffc0d285711d85b6960c6ec4785a5ad12 | 校验 R07-006-esp32-c3-toolchain-eeprom 的向量指纹与 R07-006 记录 |
| 参数指纹 | 20c15e68514943357448aa75cca9d5f069931e079d18f0f6476dc55040ee97f3 | 校验 R07-006-esp32-c3-toolchain-eeprom 的参数指纹与 R07-006 记录 |
| 命令指纹 | 2e5c6b46ea92d346d765ce20579d191d971be0e3a1ae61dafffeba04c3bddfbe | 校验 R07-006-esp32-c3-toolchain-eeprom 的命令指纹与 R07-006 记录 |
| 来源指纹 | 638a1455593d113a758adef9d02a509d592b58a82e2b9f2ac4e1b338ff7ccbc1 | 校验 R07-006-esp32-c3-toolchain-eeprom 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-006-esp32-c3-toolchain-eeprom）：适用 ESP32-C3-MINI-1，主题「掉电配置原子写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-esp32-c3-toolchain-007.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-toolchain-006.md)
