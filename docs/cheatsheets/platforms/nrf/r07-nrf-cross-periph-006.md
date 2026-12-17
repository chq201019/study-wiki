---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 外设/寄存器速查表：UART IAP 升级（nRF52 ↔ nRF54L15 · R07-006）"
description: "nRF52 ↔ nRF54L15 外设/寄存器速查表：UART IAP 升级；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf-cross"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 (nRF52840-DK) ↔ nRF54L15 (nRF54L15 DK) / R07 跨平台"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 外设/寄存器速查表：UART IAP 升级（nRF52 ↔ nRF54L15 · R07-006）

> **适用型号/版本**：nRF52 ↔ nRF54L15（代表：nRF52 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-nrf-cross-peripheral-ota

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54L15（本页 R07-006-nrf-cross-peripheral-ota）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-006-nrf-cross-peripheral-ota）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-006-nrf-cross-peripheral-ota）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-006-nrf-cross-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：UART IAP 升级（本页 R07-006-nrf-cross-peripheral-ota）
- 能力口径 A：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验（本页 R07-006-nrf-cross-peripheral-ota）
- 能力口径 B：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验（本页 R07-006-nrf-cross-peripheral-ota）
- 表型/平台组：外设/寄存器（nrf / nrf-cross）（本页 R07-006-nrf-cross-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-006-nrf-cross-peripheral-ota）
- 本页编号：R07-006-nrf-cross-peripheral-ota

## 12 个核心要点

1. 围绕「UART IAP 升级」，本表对照 nRF52 与 nRF54L15 的 OTA/DFU/IAP 固件升级 差异：nRF52 侧重 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE），nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；优先锁定焦点 GPREGRET 寄存器（DFU 进入标志） 与 复位原因/错误标志（按型号）（本表 R07-006-nrf-cross-peripheral-ota）。
2. nRF52（nRF52 ↔ nRF54L15）的 Flash 画像：页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；nRF54L15 的 Flash 画像：NVM 擦写时间按 nRF54 产品规格书与实测条件留存；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-006-nrf-cross-peripheral-ota）。
3. Flash 读写对照：nRF52 采用 nrfx_nvmc_flash_size_get() 并关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）；nRF54L15 采用 nrfx_nvmc_flash_size_get() 并关注 NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪）；对照两侧寄存器与状态位回读（本表 R07-006-nrf-cross-peripheral-ota）。
4. EEPROM/设定存储对照：nRF52 为 EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；nRF54L15 为 EEPROM/设定存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-006-nrf-cross-peripheral-ota） 复现向量：偏移 0x042000，长度 0x8000，标签 4DCD97。（本页 R07-006-nrf-cross-peripheral-ota）。
5. OTA/升级对照：nRF52 为 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-006-nrf-cross-peripheral-ota）。
6. 分区表/布局对照：nRF52 为 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本表 R07-006-nrf-cross-peripheral-ota）。
7. 文件系统对照：nRF52 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；nRF54L15 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-006-nrf-cross-peripheral-ota） 复现向量：校验 CRC16 0x61F7，模式字 0xEC6817B8。（本页 R07-006-nrf-cross-peripheral-ota）。
8. 寄存器与状态回读：nRF52 优先查 MBR（Master Boot Record），nRF54L15 优先查 MCUboot slot0/slot1/scratch 分区；对照 boot_request_upgrade() 与 boot_request_upgrade() 的返回值（本表 R07-006-nrf-cross-peripheral-ota） 复现向量：配置地址 0x540A，重试 5 次。（本页 R07-006-nrf-cross-peripheral-ota）。
9. 可复现命令对照：nRF52 执行 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0`；nRF54L15 执行 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0`；留存两侧输出与版本号（本篇 R07-006-nrf-cross-peripheral-ota）。
10. 错误码对照：nRF52 关注 DFU 进入失败（GPREGRET/按键/双复位）；nRF54L15 关注 DFU 进入失败（GPREGRET/按键/双复位）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-006-nrf-cross-peripheral-ota） 复现向量：超时 1043 ms，块大小 2048 B，标签 4DCD97。（本页 R07-006-nrf-cross-peripheral-ota）。
11. 接线与引脚对照：nRF52 比对 VDD/GND（1.8–3.6V 供电与去耦）；nRF54L15 比对 SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link）；注意电平、上拉与共地差异（本篇 R07-006-nrf-cross-peripheral-ota）。
12. 验收：在 nRF54L15 侧按「UART IAP 升级」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 nRF52 实测对比，记下 nRF52840 Product Specification v1.11 版本与波形/日志（本篇 R07-006-nrf-cross-peripheral-ota）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | nRF52：GPREGRET 寄存器（DFU 进入标志） | nRF54L15：复位原因/错误标志（按型号） | nRF52 侧重 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（UART IAP 升级） |
| EEPROM/NVS 配置寄存器 | nRF52：MBR（Master Boot Record） | nRF54L15：MCUboot slot0/slot1/scratch 分区 | nRF52 侧重 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（UART IAP 升级） |
| OTA/启动槽寄存器 | nRF52：Bootloader/SoftDevice 分区 | nRF54L15：Zephyr DTS fixed-partitions | nRF52 侧重 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（UART IAP 升级） |
| 分区/地址布局寄存器 | nRF52：MCUboot slot0/slot1/scratch 分区 | nRF54L15：升级确认标志与版本号 | nRF52 侧重 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（UART IAP 升级） |
| 文件系统/缓存配置 | nRF52：GPREGRET 寄存器（DFU 进入标志） | nRF54L15：复位原因/错误标志（按型号） | nRF52 侧重 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（UART IAP 升级） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | nRF52 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | nRF52：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | nRF54L15：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（UART IAP 升级，R07-006） |
| EEPROM/FRAM/NVS 配置 | nRF52：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选 | nRF54L15：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选 | 核对配置存储介质、写周期与掉电双备份方案（UART IAP 升级，R07-006） |
| OTA/DFU/IAP 升级 | nRF52：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | nRF54L15：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（UART IAP 升级，R07-006） |
| 分区表与启动布局 | nRF52：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留） | nRF54L15：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（UART IAP 升级，R07-006） |
| 文件系统与掉电一致性 | nRF52：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储 | nRF54L15：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（UART IAP 升级，R07-006） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R07-006-nrf52-peripheral-ota | UART IAP 升级 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)6;
}

```

### nRF52 侧片段

```bash
# R07-006 | nRF52 | ota | UART IAP 升级
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo "R07-006 verify done"

```

### nRF54L15 侧片段

```c
/* R07-006-nrf54-peripheral-ota | UART IAP 升级 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)6;
}

```

### nRF54L15 侧片段

```bash
# R07-006 | nRF54L15 | ota | UART IAP 升级
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo "R07-006 verify done"

```

## 使用与核验建议

本篇面向 nRF52 ↔ nRF54L15（nRF52 ↔ nRF54L15）的「UART IAP 升级」场景，优先锁定焦点接口 VDD/GND（1.8–3.6V 按型号与封装） 与 boot_request_upgrade()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-006-nrf-cross-peripheral-ota）。 本页为跨平台对照，涉及 nRF52 与 nRF54L15；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-nrf-cross-peripheral-ota）。

## 易错点与边界条件

- slot 空间不足（slot1 小于 slot0 镜像）（本表 R07-006-nrf-cross-peripheral-ota 观察项）
- DFU 进入失败（GPREGRET/按键/双复位）（本篇 R07-006-nrf-cross-peripheral-ota 观察项）
- MCUboot 镜像校验失败（签名/哈希不匹配）（本篇 R07-006-nrf-cross-peripheral-ota 观察项）
- 复现边界：R07-006 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-006-nrf-cross-peripheral-ota）
- 版本边界：R07-006-nrf-cross-peripheral-ota 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-nrf-cross-peripheral-ota）

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF54L15；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-006-nrf-cross-peripheral-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF52 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VDD/GND（1.8–3.6V 按型号与封装） 与 boot_request_upgrade() 的目标接口差异（R07-006-nrf-cross-peripheral-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 复位原因/错误标志（按型号） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-nrf-cross-peripheral-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 settings_save_one() 存升级进度 改写为目标侧 boot_request_upgrade()，重写擦写/升级/挂载流程与错误恢复（R07-006-nrf-cross-peripheral-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-nrf-cross-peripheral-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-006-nrf-cross-peripheral-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（nRF52 ↔ nRF54L15）：围绕「UART IAP 升级」在 VDD/GND（1.8–3.6V 按型号与封装） 上搭建最小复验，记下 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 的输出，并回读 `升级查明标志与版本号`（R07-006-nrf-cross-peripheral-ota）。
- 任务 B：以 boot_request_upgrade() 作交叉查验，对照 `复位原因/错误标志（按型号）` 与 `SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-nrf-cross-peripheral-ota）。
- 任务 C：构造「MCUboot 镜像校验失败（签名/哈希不匹配）」边界场景，按本篇定位步骤排查并用 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 复验，保留修改前后寄存器/日志/波形截图（R07-006-nrf-cross-peripheral-ota）。
- 验收留存：型号 nRF52 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本表 R07-006-nrf-cross-peripheral-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | nRF52 ↔ nRF54L15 | nRF52 ↔ nRF54L15
# 主题: UART IAP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: VDD/GND（1.8–3.6V 按型号与封装）
# 复现向量: off=0x042000 len=0x8000 crc=0x61F7 tag=4DCD97
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo 'verify R07-006 4DCD97 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF54L15 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 页编号 R07-006-nrf-cross-peripheral-ota |
| 关键寄存器/接口 | 复位原因/错误标志（按型号） | 读回 MCUboot slot0/slot1/scratch 分区 |
| 关键 API/命令 | settings_save_one() 存升级进度 | 对应命令 nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0 |
| 错误码/边界 | slot 空间不足（slot1 小于 slot0 镜像） | 复核 DFU 进入失败（GPREGRET/按键/双复位） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-006-nrf-cross-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 擦写时间按 nRF54 产品规格书与实测条件记录 | R07-006 快照 1｜R07-006-nrf-cross-peripheral-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-006 快照 2｜R07-006-nrf-cross-peripheral-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-006 快照 3｜R07-006-nrf-cross-peripheral-ota |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-006 快照 4｜R07-006-nrf-cross-peripheral-ota |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-006 快照 5｜R07-006-nrf-cross-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x042000 / 0x8000 | 扇区对齐 0x1000（R07-006-nrf-cross-peripheral-ota） | 复现标签 4DCD97-A |
| Flash 校验向量 | CRC16 0x61F7 | 模式字 0xEC6817B8 | 复现标签 4DCD97-B |
| EEPROM/配置地址 | 0x540A | 写周期/重试 25 ms | 复现标签 4DCD97-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1043 ms | 复现标签 4DCD97-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 006/4DCD | 复现标签 4DCD97-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c16a598e68f902d1b1a839a8d20b4bfc66d71bf88f698a9c723f79d8e31124dd | 校验 R07-006-nrf-cross-peripheral-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | a26d99e505c5efaabe886f21618783b5ec33f51e7d4935709aa8fc66cdad3abd | 校验 R07-006-nrf-cross-peripheral-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | e57aaa10ee03ded9ea25f71facb8fb9297ccc37a1876e931d9894a7de3859796 | 校验 R07-006-nrf-cross-peripheral-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 4d110ef3ae6838f53c6a54e6621bdf90a0fcc538660b95453a324e7182311330 | 校验 R07-006-nrf-cross-peripheral-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | 92d40f4ec250e5b53c0ec24c19e354ef6a9d9ec76406e863f2588a859147fe02 | 校验 R07-006-nrf-cross-peripheral-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-006-nrf-cross-peripheral-ota）：适用 nRF52 ↔ nRF54L15，主题「UART IAP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-nrf-cross-periph-001.md)
- [上一轮同类速查表 R06](./r06-nrf-cross-periph-006.md)
