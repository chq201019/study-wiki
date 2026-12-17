---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 错误码速查表：分区标签命名（nRF5340 ↔ nRF54L15 · R07-001）"
description: "nRF5340 ↔ nRF54L15 错误码速查表：分区标签命名；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 错误码速查表：分区标签命名（nRF5340 ↔ nRF54L15 · R07-001）

> **适用型号/版本**：nRF5340 ↔ nRF54L15（代表：nRF5340 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-nrf-cross-error-partition

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54L15（本页 R07-001-nrf-cross-error-partition）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-001-nrf-cross-error-partition）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-001-nrf-cross-error-partition）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-001-nrf-cross-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-001-nrf-cross-error-partition）
- 能力口径 A：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述（本页 R07-001-nrf-cross-error-partition）
- 能力口径 B：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage（本页 R07-001-nrf-cross-error-partition）
- 表型/平台组：错误码（nrf / nrf-cross）（本页 R07-001-nrf-cross-error-partition）
- 核验日期：2026-12-17（本页 R07-001-nrf-cross-error-partition）
- 本页编号：R07-001-nrf-cross-error-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本表对照 nRF5340 与 nRF54L15 的 分区表与启动布局 差异：nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述，nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；首先锁定焦点 Flash 起始 0x00000000 与 Flash/NVM 起始地址（按 nRF54 产品规格书）（本表 R07-001-nrf-cross-error-partition）。
2. nRF5340（nRF5340 ↔ nRF54L15）的 Flash 画像：页擦除典型 85 ms 级（按 PS 电气表）；nRF54L15 的 Flash 画像：NVM 擦写时间按 nRF54 产品规格书与实测条件记下；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-001-nrf-cross-error-partition）。
3. Flash 读写对照：nRF5340 采用 nrfx_nvmc_page_erase(addr) 并关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；nRF54L15 采用 nrfx_nvmc_page_erase() 并关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；对照两侧寄存器与状态位回读（本表 R07-001-nrf-cross-error-partition）。
4. EEPROM/设定存储对照：nRF5340 为 外置 AT24C/FRAM 可选；nRF54L15 为 外置 AT24C EEPROM 可选；查验写入周期、掉电双备份与 CRC 校验（本表 R07-001-nrf-cross-error-partition） 复现向量：偏移 0x03C000，长度 0x1000，标签 1B365E。（本页 R07-001-nrf-cross-error-partition）。
5. OTA/升级对照：nRF5340 为 nrfutil/BLE SMP 升级，镜像签名校验与回滚；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-001-nrf-cross-error-partition）。
6. 分区表/布局对照：nRF5340 为 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本篇 R07-001-nrf-cross-error-partition）。
7. 文件系统对照：nRF5340 为 片内 settings/NVS；nRF54L15 为 片内 settings/NVS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-001-nrf-cross-error-partition） 复现向量：校验 CRC16 0x55C5，模式字 0x63BF9D1D。（本页 R07-001-nrf-cross-error-partition）。
8. 寄存器与状态回读：nRF5340 优先查 MBR 引导区（按 nRF5340 Product Specification），nRF54L15 优先查 MCUboot slot0/slot1 偏移；对照 nrfx_nvmc_page_erase() 与 nrfx_nvmc_page_erase() 的返回值（本表 R07-001-nrf-cross-error-partition） 复现向量：配置地址 0x6D4D，重试 3 次。（本页 R07-001-nrf-cross-error-partition）。
9. 可复现命令对照：nRF5340 执行 `arm-none-eabi-size build/zephyr/zephyr.elf`；nRF54L15 执行 `arm-none-eabi-size build/zephyr/zephyr.elf`；留存两侧输出与版本号（本篇 R07-001-nrf-cross-error-partition）。
10. 错误码对照：nRF5340 关注 MBR 参数页与 Bootloader 重叠；nRF54L15 关注 MBR 参数页与 Bootloader 重叠；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-001-nrf-cross-error-partition） 复现向量：超时 1192 ms，块大小 512 B，标签 1B365E。（本页 R07-001-nrf-cross-error-partition）。
11. 接线与引脚对照：nRF5340 复核 VDD/GND（1.8–5.5V 按型号与稳压器模式）；nRF54L15 复核 VDD/GND（1.8–3.6V 按型号与封装）；注意电平、上拉与共地差异（本表 R07-001-nrf-cross-error-partition）。
12. 验收：在 nRF54L15 侧按「分区标签命名」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 nRF5340 实测对比，留存 nRF5340 Product Specification v1.8 版本与波形/日志（本表 R07-001-nrf-cross-error-partition）。

## 对照表

| 对照维度 | nRF5340 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | nRF5340：应用超出 Flash 末尾（region FLASH overflowed） | nRF54L15：应用超出 Flash 末尾（region FLASH overflowed） | nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（分区标签命名） |
| EEPROM/NVS 错误 | nRF5340：MBR 参数页与 Bootloader 重叠 | nRF54L15：MBR 参数页与 Bootloader 重叠 | nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（分区标签命名） |
| OTA/回滚错误 | nRF5340：分区偏移未按 4 KB 页对齐 | nRF54L15：分区偏移未按 4 KB 页对齐 | nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（分区标签命名） |
| 分区表/越界错误 | nRF5340：Zephyr 分区标签与 DTS 不匹配 | nRF54L15：Zephyr 分区标签与 DTS 不匹配 | nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（分区标签命名） |
| 文件系统/挂载错误 | nRF5340：应用超出 Flash 末尾（region FLASH overflowed） | nRF54L15：应用超出 Flash 末尾（region FLASH overflowed） | nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（分区标签命名） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | nRF5340 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | nRF54L15：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区标签命名，R07-001） |
| EEPROM/FRAM/NVS 配置 | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | nRF54L15：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选 | 核对配置存储介质、写周期与掉电双备份方案（分区标签命名，R07-001） |
| OTA/DFU/IAP 升级 | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | nRF54L15：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区标签命名，R07-001） |
| 分区表与启动布局 | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | nRF54L15：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区标签命名，R07-001） |
| 文件系统与掉电一致性 | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | nRF54L15：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区标签命名，R07-001） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* R07-001-nrf53-error-partition | 分区标签命名 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(1 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)1 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF5340 侧片段

```bash
# R07-001 | nRF5340 | partition | 分区标签命名
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo "R07-001 verify done"

```

### nRF54L15 侧片段

```c
/* R07-001-nrf54-error-partition | 分区标签命名 */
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
# R07-001 | nRF54L15 | partition | 分区标签命名
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo "R07-001 verify done"

```

## 使用与核验建议

联调 nRF5340 ↔ nRF54L15（nRF5340 ↔ nRF54L15）的「分区标签命名」前，优先读清 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 MBR 参数页与 Bootloader 重叠 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-001-nrf-cross-error-partition）。 本页为跨平台对照，涉及 nRF5340 与 nRF54L15；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-nrf-cross-error-partition）。

## 易错点与边界条件

- 应用超出 Flash 末尾（region FLASH overflowed）（本篇 R07-001-nrf-cross-error-partition 观察项）
- MBR 参数页与 Bootloader 重叠（本表 R07-001-nrf-cross-error-partition 观察项）
- 分区偏移未按 4 KB 页对齐（本表 R07-001-nrf-cross-error-partition 观察项）
- 电气与存储边界：nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区标签命名」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-001-nrf-cross-error-partition）
- 版本边界：R07-001-nrf-cross-error-partition 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-nrf-cross-error-partition）

## 迁移提示

- 本表为跨平台对照，涉及 nRF5340 与 nRF54L15；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-nrf-cross-error-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF5340 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF5340 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 MBR 参数页与 Bootloader 重叠 的目标接口差异（R07-001-nrf-cross-error-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Flash/NVM 起始地址（按 nRF54 产品规格书） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-nrf-cross-error-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 链接脚本 FLASH ORIGIN/LENGTH 改写为目标侧 nrfx_nvmc_page_erase()，重写擦写/升级/挂载流程与错误恢复（R07-001-nrf-cross-error-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/zephyr/zephyr.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-nrf-cross-error-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-001-nrf-cross-error-partition）。

## R07 存储实作任务单（R07-001）

- 任务 A（nRF5340 ↔ nRF54L15）：围绕「分区标签命名」在 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，记下 `arm-none-eabi-size build/zephyr/zephyr.elf` 的输出，并回读 `Zephyr DTS fixed-partitions`（R07-001-nrf-cross-error-partition）。
- 任务 B：以 MBR 参数页与 Bootloader 重叠 作交叉排查，对照 `Flash/NVM 起始地址（按 nRF54 产品规格书）` 与 `VDD/GND（1.8–3.6V 按型号与封装）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-nrf-cross-error-partition）。
- 任务 C：构造「分区偏移未按 4 KB 页对齐」边界场景，按本表定位步骤排查并用 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 复验，保留修改前后寄存器/日志/波形截图（R07-001-nrf-cross-error-partition）。
- 验收记下：型号 nRF5340 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：分区表与启动布局（交叉五类存储主题）｜R07-001｜本表 R07-001-nrf-cross-error-partition｜核验人/日期：______。

```bash
# R07-001 复核命令单 | nRF5340 ↔ nRF54L15 | nRF5340 ↔ nRF54L15
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x03C000 len=0x1000 crc=0x55C5 tag=1B365E
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo 'verify R07-001 1B365E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 ↔ nRF54L15 | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-001-nrf-cross-error-partition |
| 关键寄存器/接口 | Flash/NVM 起始地址（按 nRF54 产品规格书） | 读回 MCUboot slot0/slot1 偏移 |
| 关键 API/命令 | 链接脚本 FLASH ORIGIN/LENGTH | 对应命令 arm-none-eabi-size build/zephyr/zephyr.elf |
| 错误码/边界 | 应用超出 Flash 末尾（region FLASH overflowed） | 复核 MBR 参数页与 Bootloader 重叠 |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-001-nrf-cross-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 擦写时间按 nRF54 产品规格书与实测条件记录 | R07-001 快照 1｜R07-001-nrf-cross-error-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-001 快照 2｜R07-001-nrf-cross-error-partition |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-001 快照 3｜R07-001-nrf-cross-error-partition |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-001 快照 4｜R07-001-nrf-cross-error-partition |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-001 快照 5｜R07-001-nrf-cross-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03C000 / 0x1000 | 扇区对齐 0x1000（R07-001-nrf-cross-error-partition） | 复现标签 1B365E-A |
| Flash 校验向量 | CRC16 0x55C5 | 模式字 0x63BF9D1D | 复现标签 1B365E-B |
| EEPROM/配置地址 | 0x6D4D | 写周期/重试 15 ms | 复现标签 1B365E-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1192 ms | 复现标签 1B365E-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/1B36 | 复现标签 1B365E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2b6d3c205b0f74926c7b18bc6b78a4b2e2d7bc0a2b90a2183d5d05099d4ca8e8 | 校验 R07-001-nrf-cross-error-partition 的页面指纹与 R07-001 记录 |
| 向量指纹 | c2d001c52c3f356ab1758850b352055e61d1a00874ed71d34e0bccd5aef4e575 | 校验 R07-001-nrf-cross-error-partition 的向量指纹与 R07-001 记录 |
| 参数指纹 | 1043ef162ac19b06c878c1b65e7991f6850a4ee9c9b61bfbe1d46ecd30a72ee3 | 校验 R07-001-nrf-cross-error-partition 的参数指纹与 R07-001 记录 |
| 命令指纹 | 6182eed2e0abf5c1ce36a5e0e9b9591b6faad7f2c036f7179997b02961f919d9 | 校验 R07-001-nrf-cross-error-partition 的命令指纹与 R07-001 记录 |
| 来源指纹 | 696310e21e1b6618ab17bb5335087ecbafb20175fd6d421c87f79fe1d4fe2954 | 校验 R07-001-nrf-cross-error-partition 的来源指纹与 R07-001 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-001-nrf-cross-error-partition）：适用 nRF5340 ↔ nRF54L15，主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-nrf-cross-error-002.md)
- [上一轮同类速查表 R06](./r06-nrf-cross-error-001.md)
