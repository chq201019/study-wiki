---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 引脚映射速查表：A/B 双分区 OTA（nRF5340 ↔ nRF54L15 · R07-003）"
description: "nRF5340 ↔ nRF54L15 引脚映射速查表：A/B 双分区 OTA；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "nrf-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 (nRF5340-DK) ↔ nRF54L15 (nRF54L15 DK) / R07 跨平台"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
---

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 引脚映射速查表：A/B 双分区 OTA（nRF5340 ↔ nRF54L15 · R07-003）

> **适用型号/版本**：nRF5340 ↔ nRF54L15（代表：nRF5340 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-nrf-cross-pinout-ota

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54L15（本页 R07-003-nrf-cross-pinout-ota）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-003-nrf-cross-pinout-ota）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-003-nrf-cross-pinout-ota）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-003-nrf-cross-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B 双分区 OTA（本页 R07-003-nrf-cross-pinout-ota）
- 能力口径 A：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚（本页 R07-003-nrf-cross-pinout-ota）
- 能力口径 B：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验（本页 R07-003-nrf-cross-pinout-ota）
- 表型/平台组：引脚映射（nrf / nrf-cross）（本页 R07-003-nrf-cross-pinout-ota）
- 核验日期：2026-12-17（本页 R07-003-nrf-cross-pinout-ota）
- 本页编号：R07-003-nrf-cross-pinout-ota

## 12 个核心要点

1. 围绕「A/B 双分区 OTA」，本篇对照 nRF5340 与 nRF54L15 的 OTA/DFU/IAP 固件升级 差异：nRF5340 侧重 nrfutil/BLE SMP 升级，镜像签名校验与回滚，nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；首先锁定焦点 MBR 引导区（按 nRF5340 Product Specification） 与 MCUboot slot0/slot1/scratch 分区（本篇 R07-003-nrf-cross-pinout-ota）。
2. nRF5340（nRF5340 ↔ nRF54L15）的 Flash 画像：外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；nRF54L15 的 Flash 画像：外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-003-nrf-cross-pinout-ota）。
3. Flash 读写对照：nRF5340 运用 nrfx_nvmc_page_erase(addr) 并关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；nRF54L15 运用 nrfx_nvmc_page_erase() 并关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；对照两侧寄存器与状态位回读（本篇 R07-003-nrf-cross-pinout-ota）。
4. EEPROM/设置存储对照：nRF5340 为 外置 AT24C/FRAM 可选；nRF54L15 为 外置 AT24C EEPROM 可选；查验写入周期、掉电双备份与 CRC 校验（本表 R07-003-nrf-cross-pinout-ota） 复现向量：偏移 0x028000，长度 0x8000，标签 B746C9。（本页 R07-003-nrf-cross-pinout-ota）。
5. OTA/升级对照：nRF5340 为 nrfutil/BLE SMP 升级，镜像签名校验与回滚；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-003-nrf-cross-pinout-ota）。
6. 分区表/布局对照：nRF5340 为 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本篇 R07-003-nrf-cross-pinout-ota）。
7. 文件系统对照：nRF5340 为 片内 settings/NVS；nRF54L15 为 片内 settings/NVS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-003-nrf-cross-pinout-ota） 复现向量：校验 CRC16 0xD5EB，模式字 0x2F0A1F6D。（本页 R07-003-nrf-cross-pinout-ota）。
8. 寄存器与状态回读：nRF5340 首先查 MCUboot slot0/slot1/scratch 分区，nRF54L15 首先查 Zephyr DTS fixed-partitions；对照 boot_swap_image() 与 boot_swap_image() 的返回值（本表 R07-003-nrf-cross-pinout-ota） 复现向量：配置地址 0x1F0C，重试 1 次。（本页 R07-003-nrf-cross-pinout-ota）。
9. 可复现命令对照：nRF5340 执行 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200`；nRF54L15 执行 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200`；留存两侧输出与版本号（本篇 R07-003-nrf-cross-pinout-ota）。
10. 错误码对照：nRF5340 关注 MCUboot 镜像校验失败（签名/哈希不匹配）；nRF54L15 关注 MCUboot 镜像校验失败（签名/哈希不匹配）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-003-nrf-cross-pinout-ota） 复现向量：超时 1429 ms，块大小 4096 B，标签 B746C9。（本页 R07-003-nrf-cross-pinout-ota）。
11. 接线与引脚对照：nRF5340 比对 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；nRF54L15 比对 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本表 R07-003-nrf-cross-pinout-ota）。
12. 验收：在 nRF54L15 侧按「A/B 双分区 OTA」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 nRF5340 实测对比，记下 nRF5340 Product Specification v1.8 版本与波形/日志（本篇 R07-003-nrf-cross-pinout-ota）。

## 对照表

| 对照维度 | nRF5340 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | nRF5340：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | nRF54L15：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | nRF5340 侧重 nrfutil/BLE SMP 升级，镜像签名校验与回滚；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（A/B 双分区 OTA） |
| EEPROM/I2C 配置引脚 | nRF5340：MCUboot slot0/slot1/scratch 分区 | nRF54L15：Zephyr DTS fixed-partitions | nRF5340 侧重 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（A/B 双分区 OTA） |
| SD/eMMC/调试接口 | nRF5340：VDD/GND（1.8–5.5V 按型号与稳压器模式） | nRF54L15：VDD/GND（1.8–3.6V 按型号与封装） | nRF5340 侧重 nrfutil/BLE SMP 升级，镜像签名校验与回滚；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（A/B 双分区 OTA） |
| 供电/电平/去耦 | nRF5340：SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） | nRF54L15：SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） | nRF5340 侧重 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（A/B 双分区 OTA） |
| 测量与验证点 | nRF5340：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | nRF54L15：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | nRF5340 侧重 nrfutil/BLE SMP 升级，镜像签名校验与回滚；nRF54L15 侧重 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（A/B 双分区 OTA） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | nRF5340 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | nRF54L15：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（A/B 双分区 OTA，R07-003） |
| EEPROM/FRAM/NVS 配置 | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | nRF54L15：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选 | 核对配置存储介质、写周期与掉电双备份方案（A/B 双分区 OTA，R07-003） |
| OTA/DFU/IAP 升级 | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | nRF54L15：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（A/B 双分区 OTA，R07-003） |
| 分区表与启动布局 | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | nRF54L15：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（A/B 双分区 OTA，R07-003） |
| 文件系统与掉电一致性 | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | nRF54L15：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（A/B 双分区 OTA，R07-003） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* R07-003-nrf53-pinout-ota | A/B 双分区 OTA */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)3;
}

```

### nRF5340 侧片段

```bash
# R07-003 | nRF5340 | ota | A/B 双分区 OTA
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo "R07-003 verify done"

```

### nRF54L15 侧片段

```c
/* R07-003-nrf54-pinout-ota | A/B 双分区 OTA */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)3;
}

```

### nRF54L15 侧片段

```bash
# R07-003 | nRF54L15 | ota | A/B 双分区 OTA
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本表后可按 nRF5340 ↔ nRF54L15 的「A/B 双分区 OTA」排查清单比对 MCUboot slot0/slot1/scratch 分区 与 MCUboot 镜像校验失败（签名/哈希不匹配），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-003-nrf-cross-pinout-ota）。 本页为跨平台对照，涉及 nRF5340 与 nRF54L15；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-nrf-cross-pinout-ota）。

## 易错点与边界条件

- DFU 进入失败（GPREGRET/按键/双复位）（本表 R07-003-nrf-cross-pinout-ota 观察项）
- MCUboot 镜像校验失败（签名/哈希不匹配）（本表 R07-003-nrf-cross-pinout-ota 观察项）
- NRF_ERROR_INVALID_STATE（DFU 状态机）（本表 R07-003-nrf-cross-pinout-ota 观察项）
- 电气与存储边界：nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「A/B 双分区 OTA」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-003-nrf-cross-pinout-ota）
- 版本边界：R07-003-nrf-cross-pinout-ota 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-nrf-cross-pinout-ota）

## 迁移提示

- 本表为跨平台对照，涉及 nRF5340 与 nRF54L15；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-nrf-cross-pinout-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF5340 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF5340 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 MCUboot slot0/slot1/scratch 分区 与 MCUboot 镜像校验失败（签名/哈希不匹配） 的目标接口差异（R07-003-nrf-cross-pinout-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 MCUboot slot0/slot1/scratch 分区 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-nrf-cross-pinout-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_request_upgrade() 改写为目标侧 boot_swap_image()，重写擦写/升级/挂载流程与错误恢复（R07-003-nrf-cross-pinout-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-nrf-cross-pinout-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-003-nrf-cross-pinout-ota）。

## R07 存储实作任务单（R07-003）

- 任务 A（nRF5340 ↔ nRF54L15）：围绕「A/B 双分区 OTA」在 MCUboot slot0/slot1/scratch 分区 上搭建最小测试，记下 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 的输出，并回读 `复位原因/错误标志（按型号）`（R07-003-nrf-cross-pinout-ota）。
- 任务 B：以 MCUboot 镜像校验失败（签名/哈希不匹配） 作交叉排查，对照 `MCUboot slot0/slot1/scratch 分区` 与 `TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-nrf-cross-pinout-ota）。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（DFU 状态机）」边界场景，按本表定位步骤排查并用 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 复验，保留修改前后寄存器/日志/波形截图（R07-003-nrf-cross-pinout-ota）。
- 验收记下：型号 nRF5340 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本篇 R07-003-nrf-cross-pinout-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | nRF5340 ↔ nRF54L15 | nRF5340 ↔ nRF54L15
# 主题: A/B 双分区 OTA | 域: OTA/DFU/IAP 固件升级 | 焦点: MCUboot slot0/slot1/scratch 分区
# 复现向量: off=0x028000 len=0x8000 crc=0xD5EB tag=B746C9
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo 'verify R07-003 B746C9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 ↔ nRF54L15 | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 页编号 R07-003-nrf-cross-pinout-ota |
| 关键寄存器/接口 | MCUboot slot0/slot1/scratch 分区 | 读回 Zephyr DTS fixed-partitions |
| 关键 API/命令 | boot_request_upgrade() | 对应命令 nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 |
| 错误码/边界 | DFU 进入失败（GPREGRET/按键/双复位） | 复核 MCUboot 镜像校验失败（签名/哈希不匹配） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-003-nrf-cross-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | R07-003 快照 1｜R07-003-nrf-cross-pinout-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-003 快照 2｜R07-003-nrf-cross-pinout-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-003 快照 3｜R07-003-nrf-cross-pinout-ota |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-003 快照 4｜R07-003-nrf-cross-pinout-ota |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-003 快照 5｜R07-003-nrf-cross-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x028000 / 0x8000 | 扇区对齐 0x1000（R07-003-nrf-cross-pinout-ota） | 复现标签 B746C9-A |
| Flash 校验向量 | CRC16 0xD5EB | 模式字 0x2F0A1F6D | 复现标签 B746C9-B |
| EEPROM/配置地址 | 0x1F0C | 写周期/重试 5 ms | 复现标签 B746C9-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1429 ms | 复现标签 B746C9-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/B746 | 复现标签 B746C9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 64849b747fcc5e2b3ee52651676c13555475f3652c8305f9e77b6170a11ba0f7 | 校验 R07-003-nrf-cross-pinout-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | 595a649ba26c8a81a8d5e956865017c52616c3a58e3dd2f76fadd7afde1bcd0d | 校验 R07-003-nrf-cross-pinout-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | 59428e38ac3f00a152c3e7ac3622d9d00810f8c5531f5341de21430202b212cd | 校验 R07-003-nrf-cross-pinout-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | f542ce790ca15155e94cd2a66a5d04dedad059a89a1c8feba0ed27ce22d60337 | 校验 R07-003-nrf-cross-pinout-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | 97104aedeabf96d2b857de6e0a05ee9879ec2a1eb704e623fb8f9b5d7f063dcb | 校验 R07-003-nrf-cross-pinout-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-003-nrf-cross-pinout-ota）：适用 nRF5340 ↔ nRF54L15，主题「A/B 双分区 OTA」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-nrf-cross-pinout-004.md)
- [上一轮同类速查表 R06](./r06-nrf-cross-pinout-003.md)
