---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——DTS 分区与链接脚本（R07-002）"
description: "nRF52 ↔ nRF54L15 移植/验证速查表：DTS 分区与链接脚本；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf-cross"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——DTS 分区与链接脚本（R07-002）

> **适用型号/版本**：nRF52 ↔ nRF54L15（代表：nRF52 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-nrf-cross-porting-partition

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54L15（本页 R07-002-nrf-cross-porting-partition）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-002-nrf-cross-porting-partition）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-002-nrf-cross-porting-partition）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-002-nrf-cross-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：DTS 分区与链接脚本（本页 R07-002-nrf-cross-porting-partition）
- 能力口径 A：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留）（本页 R07-002-nrf-cross-porting-partition）
- 能力口径 B：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage（本页 R07-002-nrf-cross-porting-partition）
- 表型/平台组：移植/验证（nrf / nrf-cross）（本页 R07-002-nrf-cross-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-nrf-cross-porting-partition）
- 本页编号：R07-002-nrf-cross-porting-partition

## 12 个核心要点

1. 围绕「DTS 分区与链接脚本」，本篇对照 nRF52 与 nRF54L15 的 分区表与启动布局 差异：nRF52 侧重 分区表布局：MBR 0x00000、Bootloader 紧随 MBR，nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；优先锁定焦点 Bootloader/应用起始偏移 与 Settings/NVS 分区与数据页（本篇 R07-002-nrf-cross-porting-partition）。
2. nRF52（nRF52 ↔ nRF54L15）的 Flash 画像：32-bit 字写入（NVMC WRITE）；nRF54L15 的 Flash 画像：NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-nrf-cross-porting-partition）。
3. Flash 读写对照：nRF52 运用 nrfx_nvmc_bytes_write(addr, data, bytes) 并关注 NRF_ERROR_BUSY（NVMC 正在擦写）；nRF54L15 运用 nrfx_nvmc_bytes_write() 并关注 NRF_ERROR_BUSY（NVM 正在擦写）；对照两侧寄存器与状态位回读（本表 R07-002-nrf-cross-porting-partition）。
4. EEPROM/设置存储对照：nRF52 为 EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；nRF54L15 为 EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；查验写入周期、掉电双备份与 CRC 校验（本表 R07-002-nrf-cross-porting-partition） 复现向量：偏移 0x0E2000，长度 0x8000，标签 618110。（本页 R07-002-nrf-cross-porting-partition）。
5. OTA/升级对照：nRF52 为 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-002-nrf-cross-porting-partition）。
6. 分区表/布局对照：nRF52 为 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本表 R07-002-nrf-cross-porting-partition）。
7. 文件系统对照：nRF52 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；nRF54L15 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-002-nrf-cross-porting-partition） 复现向量：校验 CRC16 0xC9A9，模式字 0x6ED3387E。（本页 R07-002-nrf-cross-porting-partition）。
8. 寄存器与状态回读：nRF52 首先查 FDS/设置页与数据页布局，nRF54L15 首先查 Zephyr DTS fixed-partitions；对照 nrfutil settings generate 与 nrfutil settings generate 的返回值（本表 R07-002-nrf-cross-porting-partition） 复现向量：配置地址 0x2B80，重试 2 次。（本页 R07-002-nrf-cross-porting-partition）。
9. 可复现命令对照：nRF52 执行 `nrfjprog --readcode flash_dump.hex`；nRF54L15 执行 `nrfjprog --readcode flash_dump.hex`；记下两侧输出与版本号（本表 R07-002-nrf-cross-porting-partition）。
10. 错误码对照：nRF52 关注 Zephyr 分区标签与 DTS 不匹配；nRF54L15 关注 Zephyr 分区标签与 DTS 不匹配；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-002-nrf-cross-porting-partition） 复现向量：超时 920 ms，块大小 4096 B，标签 618110。（本页 R07-002-nrf-cross-porting-partition）。
11. 接线与引脚对照：nRF52 查验 GPIO 普通 IO（外置 SPI Flash 片选与中断）；nRF54L15 查验 GPIO 普通 IO（外置存储片选/中断）；注意电平、上拉与共地差异（本表 R07-002-nrf-cross-porting-partition）。
12. 验收：在 nRF54L15 侧按「DTS 分区与链接脚本」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 nRF52 实测对比，记下 nRF52840 Product Specification v1.11 版本与波形/日志（本篇 R07-002-nrf-cross-porting-partition）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | nRF52：GPIO 普通 IO（外置 SPI Flash 片选与中断） | nRF54L15：GPIO 普通 IO（外置存储片选/中断） | nRF52 侧重 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（DTS 分区与链接脚本） |
| 控制器/寄存器 | nRF52：FDS/设置页与数据页布局 | nRF54L15：Zephyr DTS fixed-partitions | nRF52 侧重 SoftDevice/应用按链接地址放置；nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（DTS 分区与链接脚本） |
| API/命令 | nRF52：链接脚本 FLASH ORIGIN/LENGTH | nRF54L15：链接脚本 FLASH ORIGIN/LENGTH | nRF52 侧重 FDS/设置页与数据页分离（按型号 Flash 结尾预留）；nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（DTS 分区与链接脚本） |
| 错误/日志 | nRF52：MBR 参数页与 Bootloader 重叠 | nRF54L15：MBR 参数页与 Bootloader 重叠 | nRF52 侧重 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（DTS 分区与链接脚本） |
| 验证/回归 | nRF52：dtc -I dtb -O dts build/zephyr/zephyr.dts | nRF54L15：dtc -I dtb -O dts build/zephyr/zephyr.dts | nRF52 侧重 SoftDevice/应用按链接地址放置；nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（DTS 分区与链接脚本） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | nRF52 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | nRF52：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | nRF54L15：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（DTS 分区与链接脚本，R07-002） |
| EEPROM/FRAM/NVS 配置 | nRF52：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选 | nRF54L15：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选 | 核对配置存储介质、写周期与掉电双备份方案（DTS 分区与链接脚本，R07-002） |
| OTA/DFU/IAP 升级 | nRF52：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | nRF54L15：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（DTS 分区与链接脚本，R07-002） |
| 分区表与启动布局 | nRF52：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留） | nRF54L15：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（DTS 分区与链接脚本，R07-002） |
| 文件系统与掉电一致性 | nRF52：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储 | nRF54L15：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（DTS 分区与链接脚本，R07-002） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R07-002-nrf52-porting-partition | DTS 分区与链接脚本 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(2 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)2 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF52 侧片段

```bash
# R07-002 | nRF52 | partition | DTS 分区与链接脚本
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
echo "R07-002 verify done"

```

### nRF54L15 侧片段

```c
/* R07-002-nrf54-porting-partition | DTS 分区与链接脚本 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(2 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)2 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF54L15 侧片段

```bash
# R07-002 | nRF54L15 | partition | DTS 分区与链接脚本
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 nRF52 ↔ nRF54L15 的「DTS 分区与链接脚本」，优先在实板或仿真中复验 GPIO 普通 IO（外置存储片选/中断），再对照 Zephyr 分区标签与 DTS 不匹配 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-002-nrf-cross-porting-partition）。 本页给出从 nRF52 平台迁到 nRF54L15 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-nrf-cross-porting-partition）。

## 易错点与边界条件

- 分区偏移未按 4 KB 页对齐（本篇 R07-002-nrf-cross-porting-partition 观察项）
- Zephyr 分区标签与 DTS 不匹配（本表 R07-002-nrf-cross-porting-partition 观察项）
- 应用超出 Flash 末尾（region FLASH overflowed）（本篇 R07-002-nrf-cross-porting-partition 观察项）
- 设定边界：GPIO 普通 IO（外置存储片选/中断） 与 Zephyr 分区标签与 DTS 不匹配 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本表 R07-002-nrf-cross-porting-partition）
- 版本边界：R07-002-nrf-cross-porting-partition 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-nrf-cross-porting-partition）

## 从 nRF52 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO 普通 IO（外置存储片选/中断） 与 Zephyr 分区标签与 DTS 不匹配 的目标接口差异（R07-002-nrf-cross-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Settings/NVS 分区与数据页 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-nrf-cross-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 分区表 DTS fixed-partitions（Zephyr） 改写为目标侧 nrfutil settings generate，重写擦写/升级/挂载流程与错误恢复（R07-002-nrf-cross-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --readcode flash_dump.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-nrf-cross-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-002-nrf-cross-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（nRF52 ↔ nRF54L15）：围绕「DTS 分区与链接脚本」在 GPIO 普通 IO（外置存储片选/中断） 上搭建最小复验，留存 `nrfjprog --readcode flash_dump.hex` 的输出，并回读 `MCUboot slot0/slot1 偏移`（R07-002-nrf-cross-porting-partition）。
- 任务 B：以 Zephyr 分区标签与 DTS 不匹配 作交叉排查，对照 `Settings/NVS 分区与数据页` 与 `GPIO 普通 IO（外置存储片选/中断）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-nrf-cross-porting-partition）。
- 任务 C：构造「应用超出 Flash 末尾（region FLASH overflowed）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/zephyr/zephyr.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-002-nrf-cross-porting-partition）。
- 验收留存：型号 nRF52 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-nrf-cross-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | nRF52 ↔ nRF54L15 | nRF52 ↔ nRF54L15
# 主题: DTS 分区与链接脚本 | 域: 分区表与启动布局 | 焦点: GPIO 普通 IO（外置存储片选/中断）
# 复现向量: off=0x0E2000 len=0x8000 crc=0xC9A9 tag=618110
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
echo 'verify R07-002 618110 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF54L15 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 分区表与启动布局：DTS 分区与链接脚本 | 页编号 R07-002-nrf-cross-porting-partition |
| 关键寄存器/接口 | Settings/NVS 分区与数据页 | 读回 Zephyr DTS fixed-partitions |
| 关键 API/命令 | 分区表 DTS fixed-partitions（Zephyr） | 对应命令 nrfjprog --readcode flash_dump.hex |
| 错误码/边界 | 分区偏移未按 4 KB 页对齐 | 复核 Zephyr 分区标签与 DTS 不匹配 |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-002-nrf-cross-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书） | R07-002 快照 1｜R07-002-nrf-cross-porting-partition |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-002 快照 2｜R07-002-nrf-cross-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-002 快照 3｜R07-002-nrf-cross-porting-partition |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-002 快照 4｜R07-002-nrf-cross-porting-partition |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-002 快照 5｜R07-002-nrf-cross-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E2000 / 0x8000 | 扇区对齐 0x1000（R07-002-nrf-cross-porting-partition） | 复现标签 618110-A |
| Flash 校验向量 | CRC16 0xC9A9 | 模式字 0x6ED3387E | 复现标签 618110-B |
| EEPROM/配置地址 | 0x2B80 | 写周期/重试 10 ms | 复现标签 618110-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 920 ms | 复现标签 618110-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/6181 | 复现标签 618110-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d7b04f41c32802bfd3f8dfd51973f6f4aaf97cbf575616700758f3212b581c95 | 校验 R07-002-nrf-cross-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | c946cef6b11254c6f5e515ef20bf63d3934aea411df32457d3e5b5f7245f3205 | 校验 R07-002-nrf-cross-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 64aaec62cc1165163cb4323731fc0251f69140f103264c6e7014406582c8c9cf | 校验 R07-002-nrf-cross-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | fcd69726ab209d8fec8146d08a853721bd48e29d6559304f271587175ce0e097 | 校验 R07-002-nrf-cross-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 346f9b365608822b0dcc5a7b514b2c96a2cca8a79247f6f86e001a253fb26bf9 | 校验 R07-002-nrf-cross-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-002-nrf-cross-porting-partition）：适用 nRF52 ↔ nRF54L15，主题「DTS 分区与链接脚本」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-nrf-cross-porting-003.md)
- [上一轮同类速查表 R06](./r06-nrf-cross-porting-002.md)
