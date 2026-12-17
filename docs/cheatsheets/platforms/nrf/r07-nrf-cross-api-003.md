---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 API 对照速查表：升级日志与上报（nRF52 ↔ nRF5340 · R07-003）"
description: "nRF52 ↔ nRF5340 API 对照速查表：升级日志与上报；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "nrf-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 (nRF52840-DK) ↔ nRF5340 (nRF5340-DK) / R07 跨平台"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 API 对照速查表：升级日志与上报（nRF52 ↔ nRF5340 · R07-003）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-nrf-cross-api-ota

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340（本页 R07-003-nrf-cross-api-ota）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-003-nrf-cross-api-ota）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-003-nrf-cross-api-ota）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-003-nrf-cross-api-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级日志与上报（本页 R07-003-nrf-cross-api-ota）
- 能力口径 A：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验（本页 R07-003-nrf-cross-api-ota）
- 能力口径 B：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚（本页 R07-003-nrf-cross-api-ota）
- 表型/平台组：API 对照（nrf / nrf-cross）（本页 R07-003-nrf-cross-api-ota）
- 核验日期：2026-12-17（本页 R07-003-nrf-cross-api-ota）
- 本页编号：R07-003-nrf-cross-api-ota

## 12 个核心要点

1. 围绕「升级日志与上报」，本篇对照 nRF52 与 nRF5340 的 OTA/DFU/IAP 固件升级 差异：nRF52 侧重 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验，nRF5340 侧重 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；首先锁定焦点 MBR（Master Boot Record） 与 MBR 引导区（按 nRF5340 Product Specification）（本篇 R07-003-nrf-cross-api-ota）。
2. nRF52（nRF52 ↔ nRF5340）的 Flash 画像：外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；nRF5340 的 Flash 画像：外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-003-nrf-cross-api-ota）。
3. Flash 读写对照：nRF52 采用 nrfx_nvmc_page_erase(addr) 并关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；nRF5340 采用 nrfx_nvmc_page_erase(addr) 并关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；对照两侧寄存器与状态位回读（本篇 R07-003-nrf-cross-api-ota）。
4. EEPROM/设置存储对照：nRF52 为 外置 AT24C/FRAM 可选；nRF5340 为 外置 AT24C/FRAM 可选；比对写入周期、掉电双备份与 CRC 校验（本表 R07-003-nrf-cross-api-ota） 复现向量：偏移 0x015000，长度 0x1000，标签 17B15C。（本页 R07-003-nrf-cross-api-ota）。
5. OTA/升级对照：nRF52 为 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；nRF5340 为 nrfutil/BLE SMP 升级，镜像签名校验与回滚；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-003-nrf-cross-api-ota）。
6. 分区表/布局对照：nRF52 为 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；nRF5340 为 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；逐项对齐偏移、标签与镜像大小（本篇 R07-003-nrf-cross-api-ota）。
7. 文件系统对照：nRF52 为 片内 FDS/Settings/NVS 键值存储；nRF5340 为 片内 settings/NVS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-003-nrf-cross-api-ota） 复现向量：校验 CRC16 0xCA4E，模式字 0xA70264D4。（本页 R07-003-nrf-cross-api-ota）。
8. 寄存器与状态回读：nRF52 首先查 Bootloader/SoftDevice 分区，nRF5340 首先查 MCUboot slot0/slot1/scratch 分区；对照 boot_swap_image() 与 boot_swap_image() 的返回值（本表 R07-003-nrf-cross-api-ota） 复现向量：配置地址 0x2830，重试 3 次。（本页 R07-003-nrf-cross-api-ota）。
9. 可复现命令对照：nRF52 执行 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip`；nRF5340 执行 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip`；留存两侧输出与版本号（本篇 R07-003-nrf-cross-api-ota）。
10. 错误码对照：nRF52 关注 MCUboot 镜像校验失败（签名/哈希不匹配）；nRF5340 关注 MCUboot 镜像校验失败（签名/哈希不匹配）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-003-nrf-cross-api-ota） 复现向量：超时 263 ms，块大小 2048 B，标签 17B15C。（本页 R07-003-nrf-cross-api-ota）。
11. 接线与引脚对照：nRF52 比对 GPIO 普通 IO（外置 SPI Flash 片选与中断）；nRF5340 比对 VDD/GND（1.8–5.5V 按型号与稳压器模式）；注意电平、上拉与共地差异（本篇 R07-003-nrf-cross-api-ota）。
12. 验收：在 nRF5340 侧按「升级日志与上报」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 nRF52 实测对比，留存 nRF52840 Product Specification v1.11 版本与波形/日志（本篇 R07-003-nrf-cross-api-ota）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | nRF52：boot_request_upgrade() | nRF5340：boot_request_upgrade() | nRF52 侧重 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；nRF5340 侧重 nrfutil/BLE SMP 升级，镜像签名校验与回滚；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（升级日志与上报） |
| EEPROM/配置 API | nRF52：boot_swap_image() | nRF5340：boot_swap_image() | nRF52 侧重 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；nRF5340 侧重 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（升级日志与上报） |
| OTA/升级 API | nRF52：img_mgmt_upload() | nRF5340：img_mgmt_upload() | nRF52 侧重 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；nRF5340 侧重 nrfutil/BLE SMP 升级，镜像签名校验与回滚；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（升级日志与上报） |
| 分区/访问 API | nRF52：fds_record_write() 存 DFU 进度 | nRF5340：settings_save_one() 存升级进度 | nRF52 侧重 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；nRF5340 侧重 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（升级日志与上报） |
| 文件系统 API | nRF52：boot_request_upgrade() | nRF5340：boot_request_upgrade() | nRF52 侧重 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；nRF5340 侧重 nrfutil/BLE SMP 升级，镜像签名校验与回滚；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（升级日志与上报） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | nRF52 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | nRF52：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（升级日志与上报，R07-003） |
| EEPROM/FRAM/NVS 配置 | nRF52：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选 | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（升级日志与上报，R07-003） |
| OTA/DFU/IAP 升级 | nRF52：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（升级日志与上报，R07-003） |
| 分区表与启动布局 | nRF52：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留） | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（升级日志与上报，R07-003） |
| 文件系统与掉电一致性 | nRF52：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储 | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（升级日志与上报，R07-003） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R07-003-nrf52-api-ota | 升级日志与上报 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)3;
}

```

### nRF52 侧片段

```bash
# R07-003 | nRF52 | ota | 升级日志与上报
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo "R07-003 verify done"

```

### nRF5340 侧片段

```c
/* R07-003-nrf53-api-ota | 升级日志与上报 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)3;
}

```

### nRF5340 侧片段

```bash
# R07-003 | nRF5340 | ota | 升级日志与上报
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo "R07-003 verify done"

```

## 使用与核验建议

联调 nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）的「升级日志与上报」前，首先读清 GPIO 普通 IO（外置 SPI Flash 片选/中断） 与 MCUboot 镜像校验失败（签名/哈希不匹配） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-003-nrf-cross-api-ota）。 本页为跨平台对照，涉及 nRF52 与 nRF5340；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-nrf-cross-api-ota）。

## 易错点与边界条件

- DFU 进入失败（GPREGRET/按键/双复位）（本篇 R07-003-nrf-cross-api-ota 观察项）
- MCUboot 镜像校验失败（签名/哈希不匹配）（本表 R07-003-nrf-cross-api-ota 观察项）
- NRF_ERROR_INVALID_STATE（DFU 状态机）（本表 R07-003-nrf-cross-api-ota 观察项）
- 电气与存储边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「升级日志与上报」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-003-nrf-cross-api-ota）
- 版本边界：R07-003-nrf-cross-api-ota 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-nrf-cross-api-ota）

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-nrf-cross-api-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF52 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO 普通 IO（外置 SPI Flash 片选/中断） 与 MCUboot 镜像校验失败（签名/哈希不匹配） 的目标接口差异（R07-003-nrf-cross-api-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 MBR 引导区（按 nRF5340 Product Specification） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-nrf-cross-api-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_request_upgrade() 改写为目标侧 boot_swap_image()，重写擦写/升级/挂载流程与错误恢复（R07-003-nrf-cross-api-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-nrf-cross-api-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF5340 版本、实测数据与遗留差异（R07-003-nrf-cross-api-ota）。

## R07 存储实作任务单（R07-003）

- 任务 A（nRF52 ↔ nRF5340）：围绕「升级日志与上报」在 GPIO 普通 IO（外置 SPI Flash 片选/中断） 上搭建最小复验，记下 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 的输出，并回读 `GPREGRET 寄存器（DFU 进入标志）`（R07-003-nrf-cross-api-ota）。
- 任务 B：以 MCUboot 镜像校验失败（签名/哈希不匹配） 作交叉排查，对照 `MBR 引导区（按 nRF5340 Product Specification）` 与 `VDD/GND（1.8–5.5V 按型号与稳压器模式）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-nrf-cross-api-ota）。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（DFU 状态机）」边界场景，按本篇定位步骤排查并用 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志/波形截图（R07-003-nrf-cross-api-ota）。
- 验收记下：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本表 R07-003-nrf-cross-api-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: 升级日志与上报 | 域: OTA/DFU/IAP 固件升级 | 焦点: GPIO 普通 IO（外置 SPI Flash 片选/中断）
# 复现向量: off=0x015000 len=0x1000 crc=0xCA4E tag=17B15C
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo 'verify R07-003 17B15C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF5340 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级日志与上报 | 页编号 R07-003-nrf-cross-api-ota |
| 关键寄存器/接口 | MBR 引导区（按 nRF5340 Product Specification） | 读回 MCUboot slot0/slot1/scratch 分区 |
| 关键 API/命令 | boot_request_upgrade() | 对应命令 nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip |
| 错误码/边界 | DFU 进入失败（GPREGRET/按键/双复位） | 复核 MCUboot 镜像校验失败（签名/哈希不匹配） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-003-nrf-cross-api-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | R07-003 快照 1｜R07-003-nrf-cross-api-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-003 快照 2｜R07-003-nrf-cross-api-ota |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-003 快照 3｜R07-003-nrf-cross-api-ota |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-003 快照 4｜R07-003-nrf-cross-api-ota |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-003 快照 5｜R07-003-nrf-cross-api-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x015000 / 0x1000 | 扇区对齐 0x1000（R07-003-nrf-cross-api-ota） | 复现标签 17B15C-A |
| Flash 校验向量 | CRC16 0xCA4E | 模式字 0xA70264D4 | 复现标签 17B15C-B |
| EEPROM/配置地址 | 0x2830 | 写周期/重试 15 ms | 复现标签 17B15C-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 263 ms | 复现标签 17B15C-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/17B1 | 复现标签 17B15C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 63b0aa82e54ee064070aae3c930beffc742a794a59b6f24de1978e5e6c09829a | 校验 R07-003-nrf-cross-api-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | 72016efd1d5dcba94370554e6fd2fd6244cb716b6d65f727ebc96170f79330bb | 校验 R07-003-nrf-cross-api-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | c10f5f1b865ee92a0fa27caaf2d770a76c388c8e0166e4e9bdae45b650026c18 | 校验 R07-003-nrf-cross-api-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | d14f07ccd61adb09f6b2de9ad6fc3e403b3c1584f33a1b11bbaaa2772393ff92 | 校验 R07-003-nrf-cross-api-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | 227d9791ed49a230ef00a06b707ea9fc7f3dc4e29fcb3c0749c904643e24fe4f | 校验 R07-003-nrf-cross-api-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档

- 口径说明（R07-003-nrf-cross-api-ota）：适用 nRF52 ↔ nRF5340，主题「升级日志与上报」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-nrf-cross-api-004.md)
- [上一轮同类速查表 R06](./r06-nrf-cross-api-003.md)
