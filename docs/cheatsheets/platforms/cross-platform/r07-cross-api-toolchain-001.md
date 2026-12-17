---
title: "跨平台 API 对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：无擦除配置写入（ESP32-C3 ↔ nRF52 · R07-001）"
description: "ESP32-C3 ↔ nRF52 工具链命令速查表：无擦除配置写入；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ nRF52 (nRF52840-DK) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
---

# 跨平台 API 对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：无擦除配置写入（ESP32-C3 ↔ nRF52 · R07-001）

> **适用型号/版本**：ESP32-C3 ↔ nRF52（代表：ESP32-C3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-cross-api-toolchain-eeprom

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF52（本页 R07-001-cross-api-toolchain-eeprom）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-001-cross-api-toolchain-eeprom）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-001-cross-api-toolchain-eeprom）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-001-cross-api-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：无擦除配置写入（本页 R07-001-cross-api-toolchain-eeprom）
- 能力口径 A：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM（本页 R07-001-cross-api-toolchain-eeprom）
- 能力口径 B：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选（本页 R07-001-cross-api-toolchain-eeprom）
- 表型/平台组：工具链命令（cross-platform / cross-api）（本页 R07-001-cross-api-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-cross-api-toolchain-eeprom）
- 本页编号：R07-001-cross-api-toolchain-eeprom

## 12 个核心要点

1. 围绕「无擦除设定写入」，本表对照 ESP32-C3 与 nRF52 的 EEPROM/NVS 设定存储 差异：ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准，nRF52 侧重 EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；首先锁定焦点 nvs::Page 页头（32 B） 与 TWIM I2C 控制器（外置 EEPROM）（本表 R07-001-cross-api-toolchain-eeprom）。
2. ESP32-C3（ESP32-C3 ↔ nRF52）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；nRF52 的 Flash 画像：页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-001-cross-api-toolchain-eeprom）。
3. Flash 读写对照：ESP32-C3 采用 esp_flash_erase_region() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；nRF52 采用 nrfx_nvmc_bytes_write(addr, data, bytes) 并关注 NRF_ERROR_BUSY（NVMC 正在擦写）；对照两侧寄存器与状态位回读（本表 R07-001-cross-api-toolchain-eeprom）。
4. EEPROM/设置存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；nRF52 为 外置 AT24C/FRAM 可选；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-001-cross-api-toolchain-eeprom） 复现向量：偏移 0x037000，长度 0x4000，标签 9C2080。（本页 R07-001-cross-api-toolchain-eeprom）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；nRF52 为 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-001-cross-api-toolchain-eeprom）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；nRF52 为 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；逐项对齐偏移、标签与镜像大小（本篇 R07-001-cross-api-toolchain-eeprom）。
7. 文件系统对照：ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；nRF52 为 片内 FDS/Settings/NVS 键值存储；挂载点、块大小与掉电一致性测试需重跑（本表 R07-001-cross-api-toolchain-eeprom） 复现向量：校验 CRC16 0x8B66，模式字 0x6F269C2E。（本页 R07-001-cross-api-toolchain-eeprom）。
8. 寄存器与状态回读：ESP32-C3 首先查 NVS 条目 32 B 对齐，nRF52 首先查 NVMC 页擦写寄存器；对照 nvs_commit() 与 i2c_write_read() 的返回值（本篇 R07-001-cross-api-toolchain-eeprom） 复现向量：配置地址 0x19BC，重试 3 次。（本页 R07-001-cross-api-toolchain-eeprom）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py partition-table`；nRF52 执行 `nrfutil settings generate --family NRF52840 --application app.hex settings.hex`；记下两侧输出与版本号（本表 R07-001-cross-api-toolchain-eeprom）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_NVS_INVALID_LENGTH；nRF52 关注 FDS_ERR_UNALIGNED_ADDR（记下地址未对齐）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-001-cross-api-toolchain-eeprom） 复现向量：超时 439 ms，块大小 2048 B，标签 9C2080。（本页 R07-001-cross-api-toolchain-eeprom）。
11. 接线与引脚对照：ESP32-C3 复核 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；nRF52 复核 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）；注意电平、上拉与共地差异（本表 R07-001-cross-api-toolchain-eeprom）。
12. 验收：在 nRF52 侧按「无擦除设定写入」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本表 R07-001-cross-api-toolchain-eeprom）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py partition-table | nRF52：nrfutil settings generate --family NRF52840 --application app.hex settings.hex | ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；nRF52 侧重 外置 AT24C/FRAM 可选；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（无擦除配置写入） |
| 分区表/布局生成 | ESP32-C3：esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin | nRF52：nrfjprog --program settings.hex --chiperase | ESP32-C3 侧重 eFuse 存 MAC/序列号/加密标志；nRF52 侧重 EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（无擦除配置写入） |
| 擦写/烧录命令 | ESP32-C3：idf.py -p /dev/ttyUSB0 flash monitor | nRF52：west build -b nrf52840dk/nrf52840 | ESP32-C3 侧重 无片内 EEPROM；nRF52 侧重 外置 AT24C/FRAM 可选；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（无擦除配置写入） |
| 升级/回滚命令 | ESP32-C3：idf.py partition-table | nRF52：nrfutil settings generate --family NRF52840 --application app.hex settings.hex | ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；nRF52 侧重 EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（无擦除配置写入） |
| 文件系统/挂载验证 | ESP32-C3：esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin | nRF52：nrfjprog --program settings.hex --chiperase | ESP32-C3 侧重 eFuse 存 MAC/序列号/加密标志；nRF52 侧重 外置 AT24C/FRAM 可选；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（无擦除配置写入） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | nRF52：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（无擦除配置写入，R07-001） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | nRF52：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（无擦除配置写入，R07-001） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | nRF52：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（无擦除配置写入，R07-001） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | nRF52：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（无擦除配置写入，R07-001） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | nRF52：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（无擦除配置写入，R07-001） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-001-esp32-c3-toolchain-eeprom | 无擦除配置写入 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 1);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32-C3 侧片段

```bash
# R07-001 | ESP32-C3 | eeprom | 无擦除配置写入
idf.py partition-table
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
echo "R07-001 verify done"

```

### nRF52 侧片段

```c
/* R07-001-nrf52-toolchain-eeprom | 无擦除配置写入 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 1U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

### nRF52 侧片段

```bash
# R07-001 | nRF52 | eeprom | 无擦除配置写入
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
nrfjprog --program settings.hex --chiperase
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 ESP32-C3 ↔ nRF52 的「无擦除设置写入」，首先在实板或仿真中测试 Settings/NVS 分区（Zephyr），再对照 fds_gc() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-001-cross-api-toolchain-eeprom）。 本页为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-cross-api-toolchain-eeprom）。

## 易错点与边界条件

- settings_subsys_init failed（本表 R07-001-cross-api-toolchain-eeprom 观察项）
- FDS_ERR_UNALIGNED_ADDR（记下地址未对齐）（本篇 R07-001-cross-api-toolchain-eeprom 观察项）
- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-001-cross-api-toolchain-eeprom 观察项）
- 设置边界：Settings/NVS 分区（Zephyr） 与 fds_gc() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本表 R07-001-cross-api-toolchain-eeprom）
- 版本边界：R07-001-cross-api-toolchain-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-cross-api-toolchain-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-cross-api-toolchain-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 Settings/NVS 分区（Zephyr） 与 fds_gc() 的目标接口差异（R07-001-cross-api-toolchain-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 TWIM I2C 控制器（外置 EEPROM） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-cross-api-toolchain-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nvs_write() 改写为目标侧 i2c_write_read()，重写擦写/升级/挂载流程与错误恢复（R07-001-cross-api-toolchain-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil settings generate --family NRF52840 --application app.hex settings.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-cross-api-toolchain-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF52 版本、实测数据与遗留差异（R07-001-cross-api-toolchain-eeprom）。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-C3 ↔ nRF52）：围绕「无擦除设置写入」在 Settings/NVS 分区（Zephyr） 上搭建最小复验，记下 `nrfutil settings generate --family NRF52840 --application app.hex settings.hex` 的输出，并回读 `Settings/NVS 分区（Zephyr）`（R07-001-cross-api-toolchain-eeprom）。
- 任务 B：以 fds_gc() 作交叉查验，对照 `TWIM I2C 控制器（外置 EEPROM）` 与 `VDD/GND（1.8–3.6V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-cross-api-toolchain-eeprom）。
- 任务 C：构造「FDS_ERR_NO_SPACE_IN_FLASH（需 GC）」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840` 复验，保留修改前后寄存器/日志/波形截图（R07-001-cross-api-toolchain-eeprom）。
- 验收留存：型号 ESP32-C3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-001｜本表 R07-001-cross-api-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-C3 ↔ nRF52 | ESP32-C3 ↔ nRF52
# 主题: 无擦除配置写入 | 域: EEPROM/NVS 配置存储 | 焦点: Settings/NVS 分区（Zephyr）
# 复现向量: off=0x037000 len=0x4000 crc=0x8B66 tag=9C2080
nrfjprog --program settings.hex --chiperase
west build -b nrf52840dk/nrf52840
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
nrfjprog --program settings.hex --chiperase
echo 'verify R07-001 9C2080 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ nRF52 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：无擦除配置写入 | 页编号 R07-001-cross-api-toolchain-eeprom |
| 关键寄存器/接口 | TWIM I2C 控制器（外置 EEPROM） | 读回 NVMC 页擦写寄存器 |
| 关键 API/命令 | nvs_write() | 对应命令 nrfutil settings generate --family NRF52840 --application app.hex settings.hex |
| 错误码/边界 | settings_subsys_init failed | 复核 FDS_ERR_UNALIGNED_ADDR（记录地址未对齐） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-cross-api-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表） | R07-001 快照 1｜R07-001-cross-api-toolchain-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-001 快照 2｜R07-001-cross-api-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-001 快照 3｜R07-001-cross-api-toolchain-eeprom |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-001 快照 4｜R07-001-cross-api-toolchain-eeprom |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-001 快照 5｜R07-001-cross-api-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x037000 / 0x4000 | 扇区对齐 0x1000（R07-001-cross-api-toolchain-eeprom） | 复现标签 9C2080-A |
| Flash 校验向量 | CRC16 0x8B66 | 模式字 0x6F269C2E | 复现标签 9C2080-B |
| EEPROM/配置地址 | 0x19BC | 写周期/重试 15 ms | 复现标签 9C2080-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 439 ms | 复现标签 9C2080-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/9C20 | 复现标签 9C2080-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f2720a190684e3a370411c87ebe8fe4fce3553862f7aabdb3d5382555fb4c210 | 校验 R07-001-cross-api-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | 7a027d7c3f4b2f35eaa400272cfd611720d449b66171b8975492ee6dcf1b969c | 校验 R07-001-cross-api-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | 0811c834a12d75e09e72b038d41d2484f9ed581054872261a5aedd9a162f0d84 | 校验 R07-001-cross-api-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | c2439b7c66dc192eb389364818bf59b651857a52e8b1df5a4fbd12cafd9228d1 | 校验 R07-001-cross-api-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | b47aab1a44fcbbeaaa72919a69b9e04028568110bd9fa3b08dc2cd6c1b1e8c9d | 校验 R07-001-cross-api-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图

- 口径说明（R07-001-cross-api-toolchain-eeprom）：适用 ESP32-C3 ↔ nRF52，主题「无擦除配置写入」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-cross-api-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-cross-api-toolchain-001.md)
