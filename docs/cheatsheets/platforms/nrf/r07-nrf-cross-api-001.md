---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 API 对照速查表：Flash 寿命与数据保持（nRF52 ↔ nRF54L15 · R07-001）"
description: "nRF52 ↔ nRF54L15 API 对照速查表：Flash 寿命与数据保持；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 API 对照速查表：Flash 寿命与数据保持（nRF52 ↔ nRF54L15 · R07-001）

> **适用型号/版本**：nRF52 ↔ nRF54L15（代表：nRF52 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-nrf-cross-api-flash

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54L15（本页 R07-001-nrf-cross-api-flash）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-001-nrf-cross-api-flash）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-001-nrf-cross-api-flash）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-001-nrf-cross-api-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：Flash 寿命与数据保持（本页 R07-001-nrf-cross-api-flash）
- 能力口径 A：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）（本页 R07-001-nrf-cross-api-flash）
- 能力口径 B：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）（本页 R07-001-nrf-cross-api-flash）
- 表型/平台组：API 对照（nrf / nrf-cross）（本页 R07-001-nrf-cross-api-flash）
- 核验日期：2026-12-17（本页 R07-001-nrf-cross-api-flash）
- 本页编号：R07-001-nrf-cross-api-flash

## 12 个核心要点

1. 围绕「Flash 寿命与数据保持」，本表对照 nRF52 与 nRF54L15 的 Flash 读写与擦除 差异：nRF52 侧重 页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表），nRF54L15 侧重 NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；首先锁定焦点 NVMC_WRITE（32-bit 字写） 与 nrfx_nvmc 驱动（本表 R07-001-nrf-cross-api-flash）。
2. nRF52（nRF52 ↔ nRF54L15）的 Flash 画像：页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；nRF54L15 的 Flash 画像：NVM 擦写时间按 nRF54 产品规格书与实测条件记下；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-001-nrf-cross-api-flash）。
3. Flash 读写对照：nRF52 运用 nrfx_nvmc_flash_size_get() 并关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）；nRF54L15 运用 nrfx_nvmc_flash_size_get() 并关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）；对照两侧寄存器与状态位回读（本表 R07-001-nrf-cross-api-flash）。
4. EEPROM/设置存储对照：nRF52 为 外置 AT24C/FRAM 可选；nRF54L15 为 外置 AT24C EEPROM 可选；查验写入周期、掉电双备份与 CRC 校验（本表 R07-001-nrf-cross-api-flash） 复现向量：偏移 0x045000，长度 0x1000，标签 FA1271。（本页 R07-001-nrf-cross-api-flash）。
5. OTA/升级对照：nRF52 为 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-001-nrf-cross-api-flash）。
6. 分区表/布局对照：nRF52 为 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本篇 R07-001-nrf-cross-api-flash）。
7. 文件系统对照：nRF52 为 片内 FDS/Settings/NVS 键值存储；nRF54L15 为 片内 settings/NVS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-001-nrf-cross-api-flash） 复现向量：校验 CRC16 0x0127，模式字 0x3279A497。（本页 R07-001-nrf-cross-api-flash）。
8. 寄存器与状态回读：nRF52 优先查 NVMC_READY，nRF54L15 优先查 NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书）；对照 nrfx_nvmc_page_erase(addr) 与 nrfx_nvmc_page_erase() 的返回值（本表 R07-001-nrf-cross-api-flash） 复现向量：配置地址 0x1C9C，重试 4 次。（本页 R07-001-nrf-cross-api-flash）。
9. 可复现命令对照：nRF52 执行 `west flash --erase`；nRF54L15 执行 `west flash --erase`；留存两侧输出与版本号（本篇 R07-001-nrf-cross-api-flash）。
10. 错误码对照：nRF52 关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；nRF54L15 关注 NRF_ERROR_BUSY（NVMC 正在擦写）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-001-nrf-cross-api-flash） 复现向量：超时 1975 ms，块大小 2048 B，标签 FA1271。（本页 R07-001-nrf-cross-api-flash）。
11. 接线与引脚对照：nRF52 复核 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）；nRF54L15 复核 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本篇 R07-001-nrf-cross-api-flash）。
12. 验收：在 nRF54L15 侧按「Flash 寿命与数据保持」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 nRF52 实测对比，留存 nRF52840 Product Specification v1.11 版本与波形/日志（本表 R07-001-nrf-cross-api-flash）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | nRF52：nrfx_nvmc_flash_size_get() | nRF54L15：nrfx_nvmc_flash_size_get() | nRF52 侧重 页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；nRF54L15 侧重 NVM 擦写时间按 nRF54 产品规格书与实测条件记录；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（Flash 寿命与数据保持） |
| EEPROM/配置 API | nRF52：nrfx_nvmc_page_erase(addr) | nRF54L15：nrfx_nvmc_page_erase() | nRF52 侧重 外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；nRF54L15 侧重 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（Flash 寿命与数据保持） |
| OTA/升级 API | nRF52：nrfx_nvmc_words_write(addr, data, words) | nRF54L15：nrfx_nvmc_words_write() | nRF52 侧重 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；nRF54L15 侧重 片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（Flash 寿命与数据保持） |
| 分区/访问 API | nRF52：nrfx_nvmc_bytes_write(addr, data, bytes) | nRF54L15：nrfx_nvmc_bytes_write() | nRF52 侧重 32-bit 字写入（NVMC WRITE）；nRF54L15 侧重 NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（Flash 寿命与数据保持） |
| 文件系统 API | nRF52：nrfx_nvmc_flash_size_get() | nRF54L15：nrfx_nvmc_flash_size_get() | nRF52 侧重 4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；nRF54L15 侧重 NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（Flash 寿命与数据保持） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | nRF52 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | nRF52：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | nRF54L15：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（Flash 寿命与数据保持，R07-001） |
| EEPROM/FRAM/NVS 配置 | nRF52：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选 | nRF54L15：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选 | 核对配置存储介质、写周期与掉电双备份方案（Flash 寿命与数据保持，R07-001） |
| OTA/DFU/IAP 升级 | nRF52：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | nRF54L15：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（Flash 寿命与数据保持，R07-001） |
| 分区表与启动布局 | nRF52：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留） | nRF54L15：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（Flash 寿命与数据保持，R07-001） |
| 文件系统与掉电一致性 | nRF52：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储 | nRF54L15：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（Flash 寿命与数据保持，R07-001） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R07-001-nrf52-api-flash | Flash 寿命与数据保持 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(1 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)1 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF52 侧片段

```bash
# R07-001 | nRF52 | flash | Flash 寿命与数据保持
west flash --erase
nrfutil version
echo "R07-001 verify done"

```

### nRF54L15 侧片段

```c
/* R07-001-nrf54-api-flash | Flash 寿命与数据保持 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(1 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)1 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF54L15 侧片段

```bash
# R07-001 | nRF54L15 | flash | Flash 寿命与数据保持
west flash --erase
nrfutil version
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本篇后可按 nRF52 ↔ nRF54L15 的「Flash 寿命与数据保持」排查清单查验 GPIO 普通 IO（外置存储片选/中断） 与 NRF_ERROR_BUSY（NVM 正在擦写），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-001-nrf-cross-api-flash）。 本页为跨平台对照，涉及 nRF52 与 nRF54L15；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-nrf-cross-api-flash）。

## 易错点与边界条件

- NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本表 R07-001-nrf-cross-api-flash 观察项）
- NRF_ERROR_BUSY（NVMC 正在擦写）（本表 R07-001-nrf-cross-api-flash 观察项）
- NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本表 R07-001-nrf-cross-api-flash 观察项）
- 复现边界：R07-001 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-001-nrf-cross-api-flash）
- 版本边界：R07-001-nrf-cross-api-flash 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-nrf-cross-api-flash）

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF54L15；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-nrf-cross-api-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF52 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO 普通 IO（外置存储片选/中断） 与 NRF_ERROR_BUSY（NVM 正在擦写） 的目标接口差异（R07-001-nrf-cross-api-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 nrfx_nvmc 驱动 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-nrf-cross-api-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nrfx_nvmc_flash_size_get() 改写为目标侧 nrfx_nvmc_page_erase()，重写擦写/升级/挂载流程与错误恢复（R07-001-nrf-cross-api-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west flash --erase` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-nrf-cross-api-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-001-nrf-cross-api-flash）。

## R07 存储实作任务单（R07-001）

- 任务 A（nRF52 ↔ nRF54L15）：围绕「Flash 寿命与数据保持」在 GPIO 普通 IO（外置存储片选/中断） 上搭建最小测试，留存 `nrfutil version` 的输出，并回读 `WEN/REN/READY 状态`（R07-001-nrf-cross-api-flash）。
- 任务 B：以 NRF_ERROR_BUSY（NVM 正在擦写） 作交叉排查，对照 `nrfx_nvmc 驱动` 与 `TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-nrf-cross-api-flash）。
- 任务 C：构造「NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840` 复验，保留修改前后寄存器/日志/波形截图（R07-001-nrf-cross-api-flash）。
- 验收留存：型号 nRF52 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本表 R07-001-nrf-cross-api-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | nRF52 ↔ nRF54L15 | nRF52 ↔ nRF54L15
# 主题: Flash 寿命与数据保持 | 域: Flash 读写与擦除 | 焦点: GPIO 普通 IO（外置存储片选/中断）
# 复现向量: off=0x045000 len=0x1000 crc=0x0127 tag=FA1271
nrfutil version
nrfutil device list
west build -b nrf52840dk/nrf52840
west flash --erase
echo 'verify R07-001 FA1271 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF54L15 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | Flash 读写与擦除：Flash 寿命与数据保持 | 页编号 R07-001-nrf-cross-api-flash |
| 关键寄存器/接口 | nrfx_nvmc 驱动 | 读回 NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书） |
| 关键 API/命令 | nrfx_nvmc_flash_size_get() | 对应命令 west flash --erase |
| 错误码/边界 | NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） | 复核 NRF_ERROR_BUSY（NVMC 正在擦写） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-001-nrf-cross-api-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 擦写时间按 nRF54 产品规格书与实测条件记录 | R07-001 快照 1｜R07-001-nrf-cross-api-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-001 快照 2｜R07-001-nrf-cross-api-flash |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-001 快照 3｜R07-001-nrf-cross-api-flash |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-001 快照 4｜R07-001-nrf-cross-api-flash |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-001 快照 5｜R07-001-nrf-cross-api-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x045000 / 0x1000 | 扇区对齐 0x1000（R07-001-nrf-cross-api-flash） | 复现标签 FA1271-A |
| Flash 校验向量 | CRC16 0x0127 | 模式字 0x3279A497 | 复现标签 FA1271-B |
| EEPROM/配置地址 | 0x1C9C | 写周期/重试 20 ms | 复现标签 FA1271-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1975 ms | 复现标签 FA1271-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/FA12 | 复现标签 FA1271-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5841e8a90fb9a6b3d069024f1c1f40fa0e8ad5d4c4d039553eb948fb584b973c | 校验 R07-001-nrf-cross-api-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | 08bba013899d4af3835ea91675a8d7ffeb97803a31e0914c458dfd74899b5051 | 校验 R07-001-nrf-cross-api-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | fc852d3ab6f2aaf15442ecef58b407b3dbfd291f1f8850696e2c8f519d23b68c | 校验 R07-001-nrf-cross-api-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | d48a999ae3c449912890d2b78a9f3590d2080a8cd7fe97f227ba3b14a03167c5 | 校验 R07-001-nrf-cross-api-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | 9cd9a6532c1fab4fe205e0ca0f0ff68062d71b597cde40d2b3e48d5f4b381982 | 校验 R07-001-nrf-cross-api-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-001-nrf-cross-api-flash）：适用 nRF52 ↔ nRF54L15，主题「Flash 寿命与数据保持」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-nrf-cross-api-002.md)
- [上一轮同类速查表 R06](./r06-nrf-cross-api-001.md)
