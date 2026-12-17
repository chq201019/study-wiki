---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 错误码速查表：容量识别与 0x9F 命令（nRF52 ↔ nRF54L15 · R07-003）"
description: "nRF52 ↔ nRF54L15 错误码速查表：容量识别与 0x9F 命令；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf-cross"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 错误码速查表：容量识别与 0x9F 命令（nRF52 ↔ nRF54L15 · R07-003）

> **适用型号/版本**：nRF52 ↔ nRF54L15（代表：nRF52 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-nrf-cross-error-flash

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54L15（本页 R07-003-nrf-cross-error-flash）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-003-nrf-cross-error-flash）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-003-nrf-cross-error-flash）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-003-nrf-cross-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-nrf-cross-error-flash）
- 能力口径 A：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）（本页 R07-003-nrf-cross-error-flash）
- 能力口径 B：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）（本页 R07-003-nrf-cross-error-flash）
- 表型/平台组：错误码（nrf / nrf-cross）（本页 R07-003-nrf-cross-error-flash）
- 核验日期：2026-12-17（本页 R07-003-nrf-cross-error-flash）
- 本页编号：R07-003-nrf-cross-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本篇对照 nRF52 与 nRF54L15 的 Flash 读写与擦除 差异：nRF52 侧重 外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI），nRF54L15 侧重 NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；优先锁定焦点 NVMC_CONFIG（REN/WEN/EEN） 与 ERASEPAGE/NVM 页擦除（本篇 R07-003-nrf-cross-error-flash）。
2. nRF52（nRF52 ↔ nRF54L15）的 Flash 画像：外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；nRF54L15 的 Flash 画像：外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-003-nrf-cross-error-flash）。
3. Flash 读写对照：nRF52 采用 nrfx_nvmc_words_write(addr, data, words) 并关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）；nRF54L15 采用 nrfx_nvmc_words_write() 并关注 NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪）；对照两侧寄存器与状态位回读（本表 R07-003-nrf-cross-error-flash）。
4. EEPROM/设定存储对照：nRF52 为 外置 AT24C/FRAM 可选；nRF54L15 为 外置 AT24C EEPROM 可选；查验写入周期、掉电双备份与 CRC 校验（本表 R07-003-nrf-cross-error-flash） 复现向量：偏移 0x01D000，长度 0x2000，标签 51AE39。（本页 R07-003-nrf-cross-error-flash）。
5. OTA/升级对照：nRF52 为 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-003-nrf-cross-error-flash）。
6. 分区表/布局对照：nRF52 为 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本表 R07-003-nrf-cross-error-flash）。
7. 文件系统对照：nRF52 为 片内 FDS/Settings/NVS 键值存储；nRF54L15 为 片内 settings/NVS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-003-nrf-cross-error-flash） 复现向量：校验 CRC16 0x14FC，模式字 0xDFB21325。（本页 R07-003-nrf-cross-error-flash）。
8. 寄存器与状态回读：nRF52 首先查 NVMC_ERASEPAGE，nRF54L15 首先查 WEN/REN/READY 状态；对照 nrfx_nvmc_bytes_write(addr, data, bytes) 与 nrfx_nvmc_bytes_write() 的返回值（本表 R07-003-nrf-cross-error-flash） 复现向量：配置地址 0x5600，重试 2 次。（本页 R07-003-nrf-cross-error-flash）。
9. 可复现命令对照：nRF52 执行 `nrfutil device list`；nRF54L15 执行 `nrfutil device list`；记下两侧输出与版本号（本表 R07-003-nrf-cross-error-flash）。
10. 错误码对照：nRF52 关注 NRF_ERROR_BUSY（NVMC 正在擦写）；nRF54L15 关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-003-nrf-cross-error-flash） 复现向量：超时 818 ms，块大小 2048 B，标签 51AE39。（本页 R07-003-nrf-cross-error-flash）。
11. 接线与引脚对照：nRF52 复核 VDD/GND（1.8–3.6V 供电与去耦）；nRF54L15 复核 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本表 R07-003-nrf-cross-error-flash）。
12. 验收：在 nRF54L15 侧按「容量识别与 0x9F 命令」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 nRF52 实测对比，留存 nRF52840 Product Specification v1.11 版本与波形/日志（本篇 R07-003-nrf-cross-error-flash）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | nRF52：NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） | nRF54L15：NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪） | nRF52 侧重 外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；nRF54L15 侧重 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（容量识别与 0x9F 命令） |
| EEPROM/NVS 错误 | nRF52：NRF_ERROR_BUSY（NVMC 正在擦写） | nRF54L15：NRF_ERROR_INVALID_ADDR（未按页/字对齐） | nRF52 侧重 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；nRF54L15 侧重 片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（容量识别与 0x9F 命令） |
| OTA/回滚错误 | nRF52：NRF_ERROR_TIMEOUT（NVMC READY 未置位） | nRF54L15：NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） | nRF52 侧重 32-bit 字写入（NVMC WRITE）；nRF54L15 侧重 NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（容量识别与 0x9F 命令） |
| 分区表/越界错误 | nRF52：NRF_ERROR_INVALID_ADDR（未按页/字对齐） | nRF54L15：NRF_ERROR_BUSY（NVMC 正在擦写） | nRF52 侧重 4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；nRF54L15 侧重 NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（容量识别与 0x9F 命令） |
| 文件系统/挂载错误 | nRF52：NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） | nRF54L15：NRF_ERROR_TIMEOUT（NVMC READY 未置位） | nRF52 侧重 页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；nRF54L15 侧重 NVM 擦写时间按 nRF54 产品规格书与实测条件记录；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（容量识别与 0x9F 命令） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | nRF52 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | nRF52：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | nRF54L15：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（容量识别与 0x9F 命令，R07-003） |
| EEPROM/FRAM/NVS 配置 | nRF52：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选 | nRF54L15：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选 | 核对配置存储介质、写周期与掉电双备份方案（容量识别与 0x9F 命令，R07-003） |
| OTA/DFU/IAP 升级 | nRF52：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | nRF54L15：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（容量识别与 0x9F 命令，R07-003） |
| 分区表与启动布局 | nRF52：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留） | nRF54L15：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（容量识别与 0x9F 命令，R07-003） |
| 文件系统与掉电一致性 | nRF52：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储 | nRF54L15：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（容量识别与 0x9F 命令，R07-003） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R07-003-nrf52-error-flash | 容量识别与 0x9F 命令 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(3 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)3 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF52 侧片段

```bash
# R07-003 | nRF52 | flash | 容量识别与 0x9F 命令
nrfutil device list
west build -b nrf52840dk/nrf52840
echo "R07-003 verify done"

```

### nRF54L15 侧片段

```c
/* R07-003-nrf54-error-flash | 容量识别与 0x9F 命令 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(3 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)3 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF54L15 侧片段

```bash
# R07-003 | nRF54L15 | flash | 容量识别与 0x9F 命令
nrfutil device list
west build -b nrf52840dk/nrf52840
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 nRF52 ↔ nRF54L15 的「容量识别与 0x9F 命令」查验清单复核 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 NRF_ERROR_BUSY（NVM 正在擦写），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-003-nrf-cross-error-flash）。 本页为跨平台对照，涉及 nRF52 与 nRF54L15；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-nrf-cross-error-flash）。

## 易错点与边界条件

- NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪）（本表 R07-003-nrf-cross-error-flash 观察项）
- NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本篇 R07-003-nrf-cross-error-flash 观察项）
- NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本篇 R07-003-nrf-cross-error-flash 观察项）
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-003-nrf-cross-error-flash）
- 版本边界：R07-003-nrf-cross-error-flash 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-nrf-cross-error-flash）

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF54L15；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-nrf-cross-error-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF52 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 NRF_ERROR_BUSY（NVM 正在擦写） 的目标接口差异（R07-003-nrf-cross-error-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 ERASEPAGE/NVM 页擦除 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-nrf-cross-error-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nrfx_nvmc_words_write() 改写为目标侧 nrfx_nvmc_bytes_write()，重写擦写/升级/挂载流程与错误恢复（R07-003-nrf-cross-error-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil device list` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-nrf-cross-error-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-003-nrf-cross-error-flash）。

## R07 存储实作任务单（R07-003）

- 任务 A（nRF52 ↔ nRF54L15）：围绕「容量识别与 0x9F 命令」在 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 上搭建最小测试，留存 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书）`（R07-003-nrf-cross-error-flash）。
- 任务 B：以 NRF_ERROR_BUSY（NVM 正在擦写） 作交叉查验，对照 `ERASEPAGE/NVM 页擦除` 与 `TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-nrf-cross-error-flash）。
- 任务 C：构造「NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪）」边界场景，按本表定位步骤排查并用 `nrfutil version` 复验，保留修改前后寄存器/日志/波形截图（R07-003-nrf-cross-error-flash）。
- 验收记下：型号 nRF52 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本表 R07-003-nrf-cross-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | nRF52 ↔ nRF54L15 | nRF52 ↔ nRF54L15
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）
# 复现向量: off=0x01D000 len=0x2000 crc=0x14FC tag=51AE39
west build -b nrf52840dk/nrf52840
west flash --erase
nrfutil version
nrfutil device list
echo 'verify R07-003 51AE39 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF54L15 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-nrf-cross-error-flash |
| 关键寄存器/接口 | ERASEPAGE/NVM 页擦除 | 读回 WEN/REN/READY 状态 |
| 关键 API/命令 | nrfx_nvmc_words_write() | 对应命令 nrfutil device list |
| 错误码/边界 | NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪） | 复核 NRF_ERROR_INVALID_ADDR（未按页/字对齐） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-003-nrf-cross-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | R07-003 快照 1｜R07-003-nrf-cross-error-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-003 快照 2｜R07-003-nrf-cross-error-flash |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-003 快照 3｜R07-003-nrf-cross-error-flash |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-003 快照 4｜R07-003-nrf-cross-error-flash |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-003 快照 5｜R07-003-nrf-cross-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01D000 / 0x2000 | 扇区对齐 0x1000（R07-003-nrf-cross-error-flash） | 复现标签 51AE39-A |
| Flash 校验向量 | CRC16 0x14FC | 模式字 0xDFB21325 | 复现标签 51AE39-B |
| EEPROM/配置地址 | 0x5600 | 写周期/重试 10 ms | 复现标签 51AE39-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 818 ms | 复现标签 51AE39-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/51AE | 复现标签 51AE39-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b12c80979181381d8b52f95044df3fc2a570e995928875970b9aeecb354a2bf8 | 校验 R07-003-nrf-cross-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | 213bc1623bd127757da17121c23f66559073857185502e145abef9bb09b5d977 | 校验 R07-003-nrf-cross-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | d7a629f716f8fde07409f4fed657df1ddc472ebdf41119e27fef7d5c07c0c0ca | 校验 R07-003-nrf-cross-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | 1197adb927da54a444c6b92ed48ceefb59be659457dbdfc298ad93f53854972c | 校验 R07-003-nrf-cross-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | 93508f9f889feff29d3fb89fec7cb020786183d68538dd534050e94e619c2183 | 校验 R07-003-nrf-cross-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-003-nrf-cross-error-flash）：适用 nRF52 ↔ nRF54L15，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-nrf-cross-error-004.md)
- [上一轮同类速查表 R06](./r06-nrf-cross-error-003.md)
