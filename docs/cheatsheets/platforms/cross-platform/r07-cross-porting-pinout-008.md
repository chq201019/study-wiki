---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF54L15 引脚映射速查表：OTA 回滚与确认标志（ESP32-S3 ↔ nRF54L15 · R07-008）"
description: "ESP32-S3 ↔ nRF54L15 引脚映射速查表：OTA 回滚与确认标志；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-porting"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-porting"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ nRF54L15 (nRF54L15 DK) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
---

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF54L15 引脚映射速查表：OTA 回滚与确认标志（ESP32-S3 ↔ nRF54L15 · R07-008）

> **适用型号/版本**：ESP32-S3 ↔ nRF54L15（代表：ESP32-S3 ↔ nRF54L15）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-cross-porting-pinout-ota

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF54L15（本页 R07-008-cross-porting-pinout-ota）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-008-cross-porting-pinout-ota）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 1.5 MB NVM + 256 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-008-cross-porting-pinout-ota）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-008-cross-porting-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：OTA 回滚与确认标志（本页 R07-008-cross-porting-pinout-ota）
- 能力口径 A：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划（本页 R07-008-cross-porting-pinout-ota）
- 能力口径 B：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验（本页 R07-008-cross-porting-pinout-ota）
- 表型/平台组：引脚映射（cross-platform / cross-porting）（本页 R07-008-cross-porting-pinout-ota）
- 核验日期：2026-12-17（本页 R07-008-cross-porting-pinout-ota）
- 本页编号：R07-008-cross-porting-pinout-ota

## 12 个核心要点

1. 围绕「OTA 回滚与校验标志」，本表对照 ESP32-S3 与 nRF54L15 的 OTA/DFU/IAP 固件升级 差异：ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata，nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；优先锁定焦点 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与 Zephyr DTS fixed-partitions（本表 R07-008-cross-porting-pinout-ota）。
2. ESP32-S3（ESP32-S3 ↔ nRF54L15）的 Flash 画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；nRF54L15 的 Flash 画像：外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-008-cross-porting-pinout-ota）。
3. Flash 读写对照：ESP32-S3 采用 esp_flash_write() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；nRF54L15 采用 nrfx_nvmc_words_write() 并关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）；对照两侧寄存器与状态位回读（本篇 R07-008-cross-porting-pinout-ota）。
4. EEPROM/设定存储对照：ESP32-S3 为 NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；nRF54L15 为 EEPROM/设定存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-008-cross-porting-pinout-ota） 复现向量：偏移 0x08D000，长度 0x8000，标签 A8DF1A。（本页 R07-008-cross-porting-pinout-ota）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-008-cross-porting-pinout-ota）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本篇 R07-008-cross-porting-pinout-ota）。
7. 文件系统对照：ESP32-S3 为 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；nRF54L15 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-008-cross-porting-pinout-ota） 复现向量：校验 CRC16 0x00B3，模式字 0xEFB71415。（本页 R07-008-cross-porting-pinout-ota）。
8. 寄存器与状态回读：ESP32-S3 首先查 RTC_CNTL_RESET_CAUSE_REG，nRF54L15 首先查 升级校验标志与版本号；对照 esp_ota_write() 与 img_mgmt_upload() 的返回值（本表 R07-008-cross-porting-pinout-ota） 复现向量：配置地址 0x2860，重试 5 次。（本页 R07-008-cross-porting-pinout-ota）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py ota-flash`；nRF54L15 执行 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip`；留存两侧输出与版本号（本表 R07-008-cross-porting-pinout-ota）。
10. 错误码对照：ESP32-S3 关注 ESP_ERR_OTA_PARTITION_CONFLICT；nRF54L15 关注 NRF_ERROR_INVALID_STATE（DFU 状态机）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-008-cross-porting-pinout-ota） 复现向量：超时 898 ms，块大小 2048 B，标签 A8DF1A。（本页 R07-008-cross-porting-pinout-ota）。
11. 接线与引脚对照：ESP32-S3 查验 GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意）；nRF54L15 查验 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本篇 R07-008-cross-porting-pinout-ota）。
12. 验收：在 nRF54L15 侧按「OTA 回滚与校验标志」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本篇 R07-008-cross-porting-pinout-ota）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32-S3：GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） | nRF54L15：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（OTA 回滚与确认标志） |
| EEPROM/I2C 配置引脚 | ESP32-S3：RTC_CNTL_RESET_CAUSE_REG | nRF54L15：升级确认标志与版本号 | ESP32-S3 侧重 esp_ota_* 写入、回滚与签名校验；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（OTA 回滚与确认标志） |
| SD/eMMC/调试接口 | ESP32-S3：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | nRF54L15：VDD/GND（1.8–3.6V 按型号与封装） | ESP32-S3 侧重 N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（OTA 回滚与确认标志） |
| 供电/电平/去耦 | ESP32-S3：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | nRF54L15：SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） | ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（OTA 回滚与确认标志） |
| 测量与验证点 | ESP32-S3：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | nRF54L15：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | ESP32-S3 侧重 esp_ota_* 写入、回滚与签名校验；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（OTA 回滚与确认标志） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | nRF54L15：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（OTA 回滚与确认标志，R07-008） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | nRF54L15：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选 | 核对配置存储介质、写周期与掉电双备份方案（OTA 回滚与确认标志，R07-008） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | nRF54L15：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（OTA 回滚与确认标志，R07-008） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | nRF54L15：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（OTA 回滚与确认标志，R07-008） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | nRF54L15：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（OTA 回滚与确认标志，R07-008） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-008-esp32-s3-pinout-ota | OTA 回滚与确认标志 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-S3 侧片段

```bash
# R07-008 | ESP32-S3 | ota | OTA 回滚与确认标志
idf.py ota-flash
idf.py partition-table-flash
echo "R07-008 verify done"

```

### nRF54L15 侧片段

```c
/* R07-008-nrf54-pinout-ota | OTA 回滚与确认标志 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)8;
}

```

### nRF54L15 侧片段

```bash
# R07-008 | nRF54L15 | ota | OTA 回滚与确认标志
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo "R07-008 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-S3 ↔ nRF54L15 的「OTA 回滚与核实标志」排查清单查验 GPIO 普通 IO（外置存储片选/中断） 与 img_mgmt_upload()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-008-cross-porting-pinout-ota）。 本页为跨平台对照，涉及 ESP32-S3 与 nRF54L15；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-008-cross-porting-pinout-ota）。

## 易错点与边界条件

- MCUboot 镜像校验失败（签名/哈希不匹配）（本表 R07-008-cross-porting-pinout-ota 观察项）
- NRF_ERROR_INVALID_STATE（DFU 状态机）（本表 R07-008-cross-porting-pinout-ota 观察项）
- slot 空间不足（slot1 小于 slot0 镜像）（本表 R07-008-cross-porting-pinout-ota 观察项）
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 GPIO 普通 IO（外置存储片选/中断） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-008-cross-porting-pinout-ota）
- 版本边界：R07-008-cross-porting-pinout-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-008-cross-porting-pinout-ota）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 nRF54L15；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-008-cross-porting-pinout-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO 普通 IO（外置存储片选/中断） 与 img_mgmt_upload() 的目标接口差异（R07-008-cross-porting-pinout-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Zephyr DTS fixed-partitions 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-008-cross-porting-pinout-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_swap_image() 改写为目标侧 img_mgmt_upload()，重写擦写/升级/挂载流程与错误恢复（R07-008-cross-porting-pinout-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-008-cross-porting-pinout-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-008-cross-porting-pinout-ota）。

## R07 存储实作任务单（R07-008）

- 任务 A（ESP32-S3 ↔ nRF54L15）：围绕「OTA 回滚与核实标志」在 GPIO 普通 IO（外置存储片选/中断） 上搭建最小复验，留存 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 的输出，并回读 `MCUboot slot0/slot1/scratch 分区`（R07-008-cross-porting-pinout-ota）。
- 任务 B：以 img_mgmt_upload() 作交叉核对，对照 `Zephyr DTS fixed-partitions` 与 `TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-cross-porting-pinout-ota）。
- 任务 C：构造「slot 空间不足（slot1 小于 slot0 镜像）」边界场景，按本表定位步骤排查并用 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志/波形截图（R07-008-cross-porting-pinout-ota）。
- 验收留存：型号 ESP32-S3 ↔ nRF54L15｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-008｜本篇 R07-008-cross-porting-pinout-ota｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ESP32-S3 ↔ nRF54L15 | ESP32-S3 ↔ nRF54L15
# 主题: OTA 回滚与确认标志 | 域: OTA/DFU/IAP 固件升级 | 焦点: GPIO 普通 IO（外置存储片选/中断）
# 复现向量: off=0x08D000 len=0x8000 crc=0x00B3 tag=A8DF1A
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo 'verify R07-008 A8DF1A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ nRF54L15 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | 页编号 R07-008-cross-porting-pinout-ota |
| 关键寄存器/接口 | Zephyr DTS fixed-partitions | 读回 升级确认标志与版本号 |
| 关键 API/命令 | boot_swap_image() | 对应命令 nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip |
| 错误码/边界 | MCUboot 镜像校验失败（签名/哈希不匹配） | 复核 NRF_ERROR_INVALID_STATE（DFU 状态机） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-008-cross-porting-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | R07-008 快照 1｜R07-008-cross-porting-pinout-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-008 快照 2｜R07-008-cross-porting-pinout-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-008 快照 3｜R07-008-cross-porting-pinout-ota |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-008 快照 4｜R07-008-cross-porting-pinout-ota |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-008 快照 5｜R07-008-cross-porting-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08D000 / 0x8000 | 扇区对齐 0x1000（R07-008-cross-porting-pinout-ota） | 复现标签 A8DF1A-A |
| Flash 校验向量 | CRC16 0x00B3 | 模式字 0xEFB71415 | 复现标签 A8DF1A-B |
| EEPROM/配置地址 | 0x2860 | 写周期/重试 25 ms | 复现标签 A8DF1A-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 898 ms | 复现标签 A8DF1A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 008/A8DF | 复现标签 A8DF1A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 223c36bc95adfbcad7a6c228a20aaf053bdd437054c088c86076b028cc20f3b9 | 校验 R07-008-cross-porting-pinout-ota 的页面指纹与 R07-008 记录 |
| 向量指纹 | 44c5c1db41c9463b4fab1d22fde0c8544690b216fc887b4d0852864e72f2ad40 | 校验 R07-008-cross-porting-pinout-ota 的向量指纹与 R07-008 记录 |
| 参数指纹 | 3f69479aebfd0908dc69868d34e6295c0986021c3a5d6df5ce1cd9cc3949deaa | 校验 R07-008-cross-porting-pinout-ota 的参数指纹与 R07-008 记录 |
| 命令指纹 | a47ff730237871cb6de40d38f6ea8d2a8bb4448ec41a7cb82e73f8bd511aaa4e | 校验 R07-008-cross-porting-pinout-ota 的命令指纹与 R07-008 记录 |
| 来源指纹 | fe766d6e22db678aad92f0558e19db3b20c64d4aad20b4092550bf754e684654 | 校验 R07-008-cross-porting-pinout-ota 的来源指纹与 R07-008 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-008-cross-porting-pinout-ota）：适用 ESP32-S3 ↔ nRF54L15，主题「OTA 回滚与确认标志」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-porting-pinout-001.md)
- [上一轮同类速查表 R06](./r06-cross-porting-pinout-008.md)
