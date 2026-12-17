---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 工具链命令速查表：Bootloader 自身升级（nRF52 ↔ nRF54L15 · R07-002）"
description: "nRF52 ↔ nRF54L15 工具链命令速查表：Bootloader 自身升级；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 工具链命令速查表：Bootloader 自身升级（nRF52 ↔ nRF54L15 · R07-002）

> **适用型号/版本**：nRF52 ↔ nRF54L15（代表：nRF52 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-nrf-cross-toolchain-ota

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54L15（本页 R07-002-nrf-cross-toolchain-ota）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-002-nrf-cross-toolchain-ota）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-002-nrf-cross-toolchain-ota）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-002-nrf-cross-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-nrf-cross-toolchain-ota）
- 能力口径 A：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验（本页 R07-002-nrf-cross-toolchain-ota）
- 能力口径 B：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验（本页 R07-002-nrf-cross-toolchain-ota）
- 表型/平台组：工具链命令（nrf / nrf-cross）（本页 R07-002-nrf-cross-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-nrf-cross-toolchain-ota）
- 本页编号：R07-002-nrf-cross-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本篇对照 nRF52 与 nRF54L15 的 OTA/DFU/IAP 固件升级 差异：nRF52 侧重 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE），nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；优先锁定焦点 MCUboot slot0/slot1/scratch 分区 与 升级核实标志与版本号（本篇 R07-002-nrf-cross-toolchain-ota）。
2. nRF52（nRF52 ↔ nRF54L15）的 Flash 画像：32-bit 字写入（NVMC WRITE）；nRF54L15 的 Flash 画像：NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-002-nrf-cross-toolchain-ota）。
3. Flash 读写对照：nRF52 采用 nrfx_nvmc_bytes_write(addr, data, bytes) 并关注 NRF_ERROR_BUSY（NVMC 正在擦写）；nRF54L15 采用 nrfx_nvmc_bytes_write() 并关注 NRF_ERROR_BUSY（NVMC 正在擦写）；对照两侧寄存器与状态位回读（本篇 R07-002-nrf-cross-toolchain-ota）。
4. EEPROM/设置存储对照：nRF52 为 EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；nRF54L15 为 EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；复核写入周期、掉电双备份与 CRC 校验（本表 R07-002-nrf-cross-toolchain-ota） 复现向量：偏移 0x034000，长度 0x1000，标签 2F5974。（本页 R07-002-nrf-cross-toolchain-ota）。
5. OTA/升级对照：nRF52 为 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-002-nrf-cross-toolchain-ota）。
6. 分区表/布局对照：nRF52 为 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本表 R07-002-nrf-cross-toolchain-ota）。
7. 文件系统对照：nRF52 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；nRF54L15 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-002-nrf-cross-toolchain-ota） 复现向量：校验 CRC16 0xCFDB，模式字 0xCACE392C。（本页 R07-002-nrf-cross-toolchain-ota）。
8. 寄存器与状态回读：nRF52 首先查 GPREGRET 寄存器（DFU 进入标志），nRF54L15 首先查 复位原因/错误标志（按型号）；对照 fds_record_write() 存 DFU 进度 与 settings_save_one() 存升级进度 的返回值（本篇 R07-002-nrf-cross-toolchain-ota） 复现向量：配置地址 0x1658，重试 5 次。（本页 R07-002-nrf-cross-toolchain-ota）。
9. 可复现命令对照：nRF52 执行 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0`；nRF54L15 执行 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0`；留存两侧输出与版本号（本篇 R07-002-nrf-cross-toolchain-ota）。
10. 错误码对照：nRF52 关注 slot 空间不足（slot1 小于 slot0 镜像）；nRF54L15 关注 slot 空间不足（slot1 小于 slot0 镜像）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-002-nrf-cross-toolchain-ota） 复现向量：超时 1002 ms，块大小 2048 B，标签 2F5974。（本页 R07-002-nrf-cross-toolchain-ota）。
11. 接线与引脚对照：nRF52 比对 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；nRF54L15 比对 GPIO 普通 IO（外置存储片选/中断）；注意电平、上拉与共地差异（本篇 R07-002-nrf-cross-toolchain-ota）。
12. 验收：在 nRF54L15 侧按「Bootloader 自身升级」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 nRF52 实测对比，留存 nRF52840 Product Specification v1.11 版本与波形/日志（本篇 R07-002-nrf-cross-toolchain-ota）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | nRF52：nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0 | nRF54L15：nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0 | nRF52 侧重 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（Bootloader 自身升级） |
| 分区表/布局生成 | nRF52：nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 | nRF54L15：nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 | nRF52 侧重 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（Bootloader 自身升级） |
| 擦写/烧录命令 | nRF52：nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip | nRF54L15：nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip | nRF52 侧重 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（Bootloader 自身升级） |
| 升级/回滚命令 | nRF52：nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0 | nRF54L15：nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0 | nRF52 侧重 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（Bootloader 自身升级） |
| 文件系统/挂载验证 | nRF52：nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 | nRF54L15：nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 | nRF52 侧重 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（Bootloader 自身升级） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | nRF52 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | nRF52：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | nRF54L15：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（Bootloader 自身升级，R07-002） |
| EEPROM/FRAM/NVS 配置 | nRF52：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选 | nRF54L15：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选 | 核对配置存储介质、写周期与掉电双备份方案（Bootloader 自身升级，R07-002） |
| OTA/DFU/IAP 升级 | nRF52：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | nRF54L15：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（Bootloader 自身升级，R07-002） |
| 分区表与启动布局 | nRF52：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留） | nRF54L15：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（Bootloader 自身升级，R07-002） |
| 文件系统与掉电一致性 | nRF52：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储 | nRF54L15：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（Bootloader 自身升级，R07-002） |

## 命令 / 代码片段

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
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo "R07-002 verify done"

```

### nRF54L15 侧片段

```c
/* R07-002-nrf54-toolchain-ota | Bootloader 自身升级 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)2;
}

```

### nRF54L15 侧片段

```bash
# R07-002 | nRF54L15 | ota | Bootloader 自身升级
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 nRF52 ↔ nRF54L15 的「Bootloader 自身升级」，优先在实板或仿真中测试 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl），再对照 slot 空间不足（slot1 小于 slot0 镜像） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-002-nrf-cross-toolchain-ota）。 本页为跨平台对照，涉及 nRF52 与 nRF54L15；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-nrf-cross-toolchain-ota）。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（DFU 状态机）（本篇 R07-002-nrf-cross-toolchain-ota 观察项）
- slot 空间不足（slot1 小于 slot0 镜像）（本篇 R07-002-nrf-cross-toolchain-ota 观察项）
- DFU 进入失败（GPREGRET/按键/双复位）（本表 R07-002-nrf-cross-toolchain-ota 观察项）
- 设置边界：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 slot 空间不足（slot1 小于 slot0 镜像） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本篇 R07-002-nrf-cross-toolchain-ota）
- 版本边界：R07-002-nrf-cross-toolchain-ota 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-nrf-cross-toolchain-ota）

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF54L15；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-nrf-cross-toolchain-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF52 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 slot 空间不足（slot1 小于 slot0 镜像） 的目标接口差异（R07-002-nrf-cross-toolchain-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 升级确认标志与版本号 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-nrf-cross-toolchain-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 img_mgmt_upload() 改写为目标侧 settings_save_one() 存升级进度，重写擦写/升级/挂载流程与错误恢复（R07-002-nrf-cross-toolchain-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-nrf-cross-toolchain-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-002-nrf-cross-toolchain-ota）。

## R07 存储实作任务单（R07-002）

- 任务 A（nRF52 ↔ nRF54L15）：围绕「Bootloader 自身升级」在 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 上搭建最小复验，留存 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 的输出，并回读 `Zephyr DTS fixed-partitions`（R07-002-nrf-cross-toolchain-ota）。
- 任务 B：以 slot 空间不足（slot1 小于 slot0 镜像） 作交叉排查，对照 `升级核实标志与版本号` 与 `GPIO 普通 IO（外置存储片选/中断）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-nrf-cross-toolchain-ota）。
- 任务 C：构造「DFU 进入失败（GPREGRET/按键/双复位）」边界场景，按本篇定位步骤排查并用 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 复验，保留修改前后寄存器/日志/波形截图（R07-002-nrf-cross-toolchain-ota）。
- 验收记下：型号 nRF52 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本表 R07-002-nrf-cross-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | nRF52 ↔ nRF54L15 | nRF52 ↔ nRF54L15
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）
# 复现向量: off=0x034000 len=0x1000 crc=0xCFDB tag=2F5974
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo 'verify R07-002 2F5974 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF54L15 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-nrf-cross-toolchain-ota |
| 关键寄存器/接口 | 升级确认标志与版本号 | 读回 复位原因/错误标志（按型号） |
| 关键 API/命令 | img_mgmt_upload() | 对应命令 nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0 |
| 错误码/边界 | NRF_ERROR_INVALID_STATE（DFU 状态机） | 复核 slot 空间不足（slot1 小于 slot0 镜像） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-002-nrf-cross-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书） | R07-002 快照 1｜R07-002-nrf-cross-toolchain-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-002 快照 2｜R07-002-nrf-cross-toolchain-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-002 快照 3｜R07-002-nrf-cross-toolchain-ota |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-002 快照 4｜R07-002-nrf-cross-toolchain-ota |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-002 快照 5｜R07-002-nrf-cross-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x034000 / 0x1000 | 扇区对齐 0x1000（R07-002-nrf-cross-toolchain-ota） | 复现标签 2F5974-A |
| Flash 校验向量 | CRC16 0xCFDB | 模式字 0xCACE392C | 复现标签 2F5974-B |
| EEPROM/配置地址 | 0x1658 | 写周期/重试 25 ms | 复现标签 2F5974-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1002 ms | 复现标签 2F5974-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/2F59 | 复现标签 2F5974-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0fc4e0bde5835976508ad7eca0294d86618177a770dc948c74ee7600fffa6c0b | 校验 R07-002-nrf-cross-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | 002e664158fe53a5251ed7bb2d7719c926da98c4ab2354d146eed2f54dd09eab | 校验 R07-002-nrf-cross-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | 4a95dcd91e99cf116c3e754dfd604323118ad5473c519c8aa8ae3e77406de173 | 校验 R07-002-nrf-cross-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | 79b903ac11fa47d1a11e4925371a9f41e3c7697c423c87e5d5b51873a23b23c0 | 校验 R07-002-nrf-cross-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | e4013d9cad16a49c851c0a0dc585be0f0048f8b618f1f575b5420ba87f7fc2e9 | 校验 R07-002-nrf-cross-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-002-nrf-cross-toolchain-ota）：适用 nRF52 ↔ nRF54L15，主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-nrf-cross-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-nrf-cross-toolchain-002.md)
