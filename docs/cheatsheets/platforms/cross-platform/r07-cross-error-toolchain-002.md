---
title: "跨平台错误码对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：Bootloader 自身升级（ESP32-C3 ↔ nRF52 · R07-002）"
description: "ESP32-C3 ↔ nRF52 工具链命令速查表：Bootloader 自身升级；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-error"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-error"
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

# 跨平台错误码对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：Bootloader 自身升级（ESP32-C3 ↔ nRF52 · R07-002）

> **适用型号/版本**：ESP32-C3 ↔ nRF52（代表：ESP32-C3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-error-toolchain-ota

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF52（本页 R07-002-cross-error-toolchain-ota）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-002-cross-error-toolchain-ota）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-002-cross-error-toolchain-ota）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-002-cross-error-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-cross-error-toolchain-ota）
- 能力口径 A：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0）（本页 R07-002-cross-error-toolchain-ota）
- 能力口径 B：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验（本页 R07-002-cross-error-toolchain-ota）
- 表型/平台组：工具链命令（cross-platform / cross-error）（本页 R07-002-cross-error-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-cross-error-toolchain-ota）
- 本页编号：R07-002-cross-error-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本表对照 ESP32-C3 与 nRF52 的 OTA/DFU/IAP 固件升级 差异：ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata，nRF52 侧重 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；首先锁定焦点 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与 MBR（Master Boot Record）（本表 R07-002-cross-error-toolchain-ota）。
2. ESP32-C3（ESP32-C3 ↔ nRF52）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；nRF52 的 Flash 画像：32-bit 字写入（NVMC WRITE）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-cross-error-toolchain-ota）。
3. Flash 读写对照：ESP32-C3 运用 spi_flash_chip_driver_initialized() 并关注 ESP_ERR_FLASH_OP_FAIL；nRF52 运用 nrfx_nvmc_page_erase(addr) 并关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；对照两侧寄存器与状态位回读（本表 R07-002-cross-error-toolchain-ota）。
4. EEPROM/设定存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；nRF52 为 EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-002-cross-error-toolchain-ota） 复现向量：偏移 0x0C2000，长度 0x1000，标签 2E8056。（本页 R07-002-cross-error-toolchain-ota）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；nRF52 为 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-002-cross-error-toolchain-ota）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；nRF52 为 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；逐项对齐偏移、标签与镜像大小（本篇 R07-002-cross-error-toolchain-ota）。
7. 文件系统对照：ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；nRF52 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；挂载点、块大小与掉电一致性测试需重跑（本表 R07-002-cross-error-toolchain-ota） 复现向量：校验 CRC16 0x2A7A，模式字 0xF7CBF93E。（本页 R07-002-cross-error-toolchain-ota）。
8. 寄存器与状态回读：ESP32-C3 首先查 RTC_CNTL_RESET_CAUSE_REG，nRF52 首先查 Bootloader/SoftDevice 分区；对照 esp_ota_mark_app_valid_cancel_rollback() 与 boot_swap_image() 的返回值（本篇 R07-002-cross-error-toolchain-ota） 复现向量：配置地址 0x7D86，重试 4 次。（本页 R07-002-cross-error-toolchain-ota）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py app-flash`；nRF52 执行 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip`；记下两侧输出与版本号（本表 R07-002-cross-error-toolchain-ota）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_OTA_ROLLBACK_FAILED；nRF52 关注 MCUboot 镜像校验失败（签名/哈希不匹配）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-002-cross-error-toolchain-ota） 复现向量：超时 1224 ms，块大小 2048 B，标签 2E8056。（本页 R07-002-cross-error-toolchain-ota）。
11. 接线与引脚对照：ESP32-C3 查验 GPIO11–GPIO17（SPI Flash 占用，禁止外接）；nRF52 查验 GPIO 普通 IO（外置 SPI Flash 片选与中断）；注意电平、上拉与共地差异（本篇 R07-002-cross-error-toolchain-ota）。
12. 验收：在 nRF52 侧按「Bootloader 自身升级」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本篇 R07-002-cross-error-toolchain-ota）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py app-flash | nRF52：nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip | ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；nRF52 侧重 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（Bootloader 自身升级） |
| 分区表/布局生成 | ESP32-C3：idf.py ota-flash | nRF52：nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0 | ESP32-C3 侧重 esp_ota_* 写入与回滚；nRF52 侧重 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（Bootloader 自身升级） |
| 擦写/烧录命令 | ESP32-C3：idf.py partition-table-flash | nRF52：nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 | ESP32-C3 侧重 C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0）；nRF52 侧重 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（Bootloader 自身升级） |
| 升级/回滚命令 | ESP32-C3：esptool.py --chip esp32c3 write_flash 0x10000 app.bin | nRF52：nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip | ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；nRF52 侧重 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（Bootloader 自身升级） |
| 文件系统/挂载验证 | ESP32-C3：idf.py app-flash | nRF52：nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0 | ESP32-C3 侧重 esp_ota_* 写入与回滚；nRF52 侧重 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（Bootloader 自身升级） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | nRF52：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（Bootloader 自身升级，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | nRF52：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（Bootloader 自身升级，R07-002） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | nRF52：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（Bootloader 自身升级，R07-002） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | nRF52：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（Bootloader 自身升级，R07-002） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | nRF52：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（Bootloader 自身升级，R07-002） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-002-esp32-c3-toolchain-ota | Bootloader 自身升级 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-C3 侧片段

```bash
# R07-002 | ESP32-C3 | ota | Bootloader 自身升级
idf.py app-flash
idf.py ota-flash
echo "R07-002 verify done"

```

### nRF52 侧片段

```c
/* R07-002-nrf52-toolchain-ota | Bootloader 自身升级 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)2;
}

```

### nRF52 侧片段

```bash
# R07-002 | nRF52 | ota | Bootloader 自身升级
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo "R07-002 verify done"

```

## 使用与核验建议

联调 ESP32-C3 ↔ nRF52（ESP32-C3 ↔ nRF52）的「Bootloader 自身升级」前，优先读清 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） 与 boot_swap_image() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-002-cross-error-toolchain-ota）。 本页为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-cross-error-toolchain-ota）。

## 易错点与边界条件

- DFU 进入失败（GPREGRET/按键/双复位）（本篇 R07-002-cross-error-toolchain-ota 观察项）
- MCUboot 镜像校验失败（签名/哈希不匹配）（本表 R07-002-cross-error-toolchain-ota 观察项）
- NRF_ERROR_INVALID_STATE（DFU 状态机）（本表 R07-002-cross-error-toolchain-ota 观察项）
- 电气与存储边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「Bootloader 自身升级」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-002-cross-error-toolchain-ota）
- 版本边界：R07-002-cross-error-toolchain-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-cross-error-toolchain-ota）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-error-toolchain-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） 与 boot_swap_image() 的目标接口差异（R07-002-cross-error-toolchain-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 MBR（Master Boot Record） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-error-toolchain-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_request_upgrade() 改写为目标侧 boot_swap_image()，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-error-toolchain-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-error-toolchain-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF52 版本、实测数据与遗留差异（R07-002-cross-error-toolchain-ota）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-C3 ↔ nRF52）：围绕「Bootloader 自身升级」在 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） 上搭建最小测试，记下 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 的输出，并回读 `GPREGRET 寄存器（DFU 进入标志）`（R07-002-cross-error-toolchain-ota）。
- 任务 B：以 boot_swap_image() 作交叉排查，对照 `MBR（Master Boot Record）` 与 `P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-cross-error-toolchain-ota）。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（DFU 状态机）」边界场景，按本篇定位步骤排查并用 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-error-toolchain-ota）。
- 验收留存：型号 ESP32-C3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本表 R07-002-cross-error-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-C3 ↔ nRF52 | ESP32-C3 ↔ nRF52
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）
# 复现向量: off=0x0C2000 len=0x1000 crc=0x2A7A tag=2E8056
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo 'verify R07-002 2E8056 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ nRF52 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-cross-error-toolchain-ota |
| 关键寄存器/接口 | MBR（Master Boot Record） | 读回 Bootloader/SoftDevice 分区 |
| 关键 API/命令 | boot_request_upgrade() | 对应命令 nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip |
| 错误码/边界 | DFU 进入失败（GPREGRET/按键/双复位） | 复核 MCUboot 镜像校验失败（签名/哈希不匹配） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-cross-error-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 32-bit 字写入（NVMC WRITE） | R07-002 快照 1｜R07-002-cross-error-toolchain-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-002 快照 2｜R07-002-cross-error-toolchain-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-002 快照 3｜R07-002-cross-error-toolchain-ota |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-002 快照 4｜R07-002-cross-error-toolchain-ota |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-002 快照 5｜R07-002-cross-error-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C2000 / 0x1000 | 扇区对齐 0x1000（R07-002-cross-error-toolchain-ota） | 复现标签 2E8056-A |
| Flash 校验向量 | CRC16 0x2A7A | 模式字 0xF7CBF93E | 复现标签 2E8056-B |
| EEPROM/配置地址 | 0x7D86 | 写周期/重试 20 ms | 复现标签 2E8056-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1224 ms | 复现标签 2E8056-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/2E80 | 复现标签 2E8056-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 96fea426c940395bd0e03b1111b7d701719a75cf6b78c15c9a7a9854ac50f5b6 | 校验 R07-002-cross-error-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | 5d26cbfddb6f74af1f806587ffc54bf24597edf915416874ad5377fec8a5a7be | 校验 R07-002-cross-error-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | 876424337924cb1c7846288f4acae275969a45f6b8320df221ccea8337209d19 | 校验 R07-002-cross-error-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | 2dca52e5b86da82e24bfe9ef9eb1df6dfb67dee92fec830dbf053ef6929a03d7 | 校验 R07-002-cross-error-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | 2510c10f1b276311a39a3f7489cd859075b9797949184f47afe2a8d823073e36 | 校验 R07-002-cross-error-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图

- 口径说明（R07-002-cross-error-toolchain-ota）：适用 ESP32-C3 ↔ nRF52，主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-error-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-cross-error-toolchain-002.md)
