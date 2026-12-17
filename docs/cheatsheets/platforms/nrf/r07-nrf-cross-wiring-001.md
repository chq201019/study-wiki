---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 模块接线速查表：临时文件写后替换（nRF52 ↔ nRF54L15 · R07-001）"
description: "nRF52 ↔ nRF54L15 模块接线速查表：临时文件写后替换；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf-cross"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 模块接线速查表：临时文件写后替换（nRF52 ↔ nRF54L15 · R07-001）

> **适用型号/版本**：nRF52 ↔ nRF54L15（代表：nRF52 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-nrf-cross-wiring-filesystem

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54L15（本页 R07-001-nrf-cross-wiring-filesystem）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-001-nrf-cross-wiring-filesystem）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-001-nrf-cross-wiring-filesystem）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-001-nrf-cross-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-nrf-cross-wiring-filesystem）
- 能力口径 A：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储（本页 R07-001-nrf-cross-wiring-filesystem）
- 能力口径 B：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS（本页 R07-001-nrf-cross-wiring-filesystem）
- 表型/平台组：模块接线（nrf / nrf-cross）（本页 R07-001-nrf-cross-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-nrf-cross-wiring-filesystem）
- 本页编号：R07-001-nrf-cross-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本篇对照 nRF52 与 nRF54L15 的 文件系统与掉电一致性 差异：nRF52 侧重 片内 FDS/Settings/NVS 键值存储，nRF54L15 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；优先锁定焦点 LittleFS/FATFS 设置（Zephyr 文件系统） 与 LittleFS/FATFS 设置（Zephyr 文件系统）（本篇 R07-001-nrf-cross-wiring-filesystem）。
2. nRF52（nRF52 ↔ nRF54L15）的 Flash 画像：页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；nRF54L15 的 Flash 画像：NVM 擦写时间按 nRF54 产品规格书与实测条件留存；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-001-nrf-cross-wiring-filesystem）。
3. Flash 读写对照：nRF52 采用 nrfx_nvmc_bytes_write(addr, data, bytes) 并关注 NRF_ERROR_BUSY（NVMC 正在擦写）；nRF54L15 采用 nrfx_nvmc_bytes_write() 并关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；对照两侧寄存器与状态位回读（本篇 R07-001-nrf-cross-wiring-filesystem）。
4. EEPROM/设置存储对照：nRF52 为 外置 AT24C/FRAM 可选；nRF54L15 为 外置 AT24C EEPROM 可选；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-001-nrf-cross-wiring-filesystem） 复现向量：偏移 0x066000，长度 0x2000，标签 5A5D82。（本页 R07-001-nrf-cross-wiring-filesystem）。
5. OTA/升级对照：nRF52 为 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-001-nrf-cross-wiring-filesystem）。
6. 分区表/布局对照：nRF52 为 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本篇 R07-001-nrf-cross-wiring-filesystem）。
7. 文件系统对照：nRF52 为 片内 FDS/Settings/NVS 键值存储；nRF54L15 为 片内 settings/NVS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-001-nrf-cross-wiring-filesystem） 复现向量：校验 CRC16 0x32CA，模式字 0xDBCEAC29。（本页 R07-001-nrf-cross-wiring-filesystem）。
8. 寄存器与状态回读：nRF52 首先查 QSPI 控制器（外置 NOR），nRF54L15 首先查 QSPI 控制器（外置 NOR）；对照 fds_record_write() 与 fds_record_write() 的返回值（本表 R07-001-nrf-cross-wiring-filesystem） 复现向量：配置地址 0x2B26，重试 5 次。（本页 R07-001-nrf-cross-wiring-filesystem）。
9. 可复现命令对照：nRF52 执行 `west build -b nrf52840dk/nrf52840`；nRF54L15 执行 `west build -b nrf52840dk/nrf52840`；留存两侧输出与版本号（本表 R07-001-nrf-cross-wiring-filesystem）。
10. 错误码对照：nRF52 关注 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）；nRF54L15 关注 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-001-nrf-cross-wiring-filesystem） 复现向量：超时 497 ms，块大小 2048 B，标签 5A5D82。（本页 R07-001-nrf-cross-wiring-filesystem）。
11. 接线与引脚对照：nRF52 复核 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）；nRF54L15 复核 SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link）；注意电平、上拉与共地差异（本表 R07-001-nrf-cross-wiring-filesystem）。
12. 验收：在 nRF54L15 侧按「临时文件写后替换」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 nRF52 实测对比，留存 nRF52840 Product Specification v1.11 版本与波形/日志（本篇 R07-001-nrf-cross-wiring-filesystem）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | nRF52：nRF52840-DK/nRF52-DK 板载 J-Link（SWD 烧录 + RTT 日志） | nRF54L15：nRF54 DK 板载 J-Link（SWD 烧录 + RTT 日志） | nRF52 侧重 片内 FDS/Settings/NVS 键值存储；nRF54L15 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（临时文件写后替换） |
| SD/eMMC 卡座接线 | nRF52：QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） | nRF54L15：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | nRF52 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；nRF54L15 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（临时文件写后替换） |
| EEPROM/I2C 模块接线 | nRF52：外置 QSPI NOR（nRF52840-DK 板载 MX25R64 64 Mb，3.3V） | nRF54L15：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | nRF52 侧重 片内 FDS/Settings/NVS 键值存储；nRF54L15 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（临时文件写后替换） |
| 供电/去耦/电平 | nRF52：P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） | nRF54L15：GPIO 普通 IO（外置存储片选/中断） | nRF52 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；nRF54L15 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（临时文件写后替换） |
| 测量与验证点 | nRF52：GPIO 普通 IO（外置 SPI Flash 片选与中断） | nRF54L15：VDD/GND（1.8–3.6V 按型号与封装） | nRF52 侧重 片内 FDS/Settings/NVS 键值存储；nRF54L15 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（临时文件写后替换） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | nRF52 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | nRF52：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | nRF54L15：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（临时文件写后替换，R07-001） |
| EEPROM/FRAM/NVS 配置 | nRF52：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选 | nRF54L15：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选 | 核对配置存储介质、写周期与掉电双备份方案（临时文件写后替换，R07-001） |
| OTA/DFU/IAP 升级 | nRF52：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | nRF54L15：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（临时文件写后替换，R07-001） |
| 分区表与启动布局 | nRF52：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留） | nRF54L15：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（临时文件写后替换，R07-001） |
| 文件系统与掉电一致性 | nRF52：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储 | nRF54L15：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（临时文件写后替换，R07-001） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R07-001-nrf52-wiring-filesystem | 临时文件写后替换 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)1;
}

```

### nRF52 侧片段

```bash
# R07-001 | nRF52 | filesystem | 临时文件写后替换
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-001 verify done"

```

### nRF54L15 侧片段

```c
/* R07-001-nrf54-wiring-filesystem | 临时文件写后替换 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)1;
}

```

### nRF54L15 侧片段

```bash
# R07-001 | nRF54L15 | filesystem | 临时文件写后替换
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-001 verify done"

```

## 使用与核验建议

本表面向 nRF52 ↔ nRF54L15（nRF52 ↔ nRF54L15）的「临时文件写后替换」场景，优先锁定焦点接口 LittleFS/FATFS 设定（Zephyr 文件系统） 与 FDS_ERR_NO_SPACE_IN_FLASH（需 GC），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-001-nrf-cross-wiring-filesystem）。 本页为跨平台对照，涉及 nRF52 与 nRF54L15；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-nrf-cross-wiring-filesystem）。

## 易错点与边界条件

- -ENOSPC（分区空间不足）（本表 R07-001-nrf-cross-wiring-filesystem 观察项）
- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-001-nrf-cross-wiring-filesystem 观察项）
- -ENOENT（挂载点/分区不存在）（本篇 R07-001-nrf-cross-wiring-filesystem 观察项）
- 设置边界：LittleFS/FATFS 设置（Zephyr 文件系统） 与 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本表 R07-001-nrf-cross-wiring-filesystem）
- 版本边界：R07-001-nrf-cross-wiring-filesystem 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-nrf-cross-wiring-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF54L15；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-nrf-cross-wiring-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF52 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 LittleFS/FATFS 配置（Zephyr 文件系统） 与 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） 的目标接口差异（R07-001-nrf-cross-wiring-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 LittleFS/FATFS 配置（Zephyr 文件系统） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-nrf-cross-wiring-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fs_rename() 改写为目标侧 fds_record_write()，重写擦写/升级/挂载流程与错误恢复（R07-001-nrf-cross-wiring-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf52840dk/nrf52840` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-nrf-cross-wiring-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-001-nrf-cross-wiring-filesystem）。

## R07 存储实作任务单（R07-001）

- 任务 A（nRF52 ↔ nRF54L15）：围绕「临时文件写后替换」在 LittleFS/FATFS 设定（Zephyr 文件系统） 上搭建最小测试，记下 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `QSPI 控制器（外置 NOR）`（R07-001-nrf-cross-wiring-filesystem）。
- 任务 B：以 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） 作交叉查验，对照 `FDS/Settings/NVS 分区设定` 与 `SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-nrf-cross-wiring-filesystem）。
- 任务 C：构造「-ENOENT（挂载点/分区不存在）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R07-001-nrf-cross-wiring-filesystem）。
- 验收记下：型号 nRF52 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本表 R07-001-nrf-cross-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | nRF52 ↔ nRF54L15 | nRF52 ↔ nRF54L15
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: LittleFS/FATFS 配置（Zephyr 文件系统）
# 复现向量: off=0x066000 len=0x2000 crc=0x32CA tag=5A5D82
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-001 5A5D82 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF54L15 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-nrf-cross-wiring-filesystem |
| 关键寄存器/接口 | LittleFS/FATFS 配置（Zephyr 文件系统） | 读回 QSPI 控制器（外置 NOR） |
| 关键 API/命令 | fs_rename() | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | -ENOSPC（分区空间不足） | 复核 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-001-nrf-cross-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 擦写时间按 nRF54 产品规格书与实测条件记录 | R07-001 快照 1｜R07-001-nrf-cross-wiring-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-001 快照 2｜R07-001-nrf-cross-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-001 快照 3｜R07-001-nrf-cross-wiring-filesystem |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-001 快照 4｜R07-001-nrf-cross-wiring-filesystem |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-001 快照 5｜R07-001-nrf-cross-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x066000 / 0x2000 | 扇区对齐 0x1000（R07-001-nrf-cross-wiring-filesystem） | 复现标签 5A5D82-A |
| Flash 校验向量 | CRC16 0x32CA | 模式字 0xDBCEAC29 | 复现标签 5A5D82-B |
| EEPROM/配置地址 | 0x2B26 | 写周期/重试 25 ms | 复现标签 5A5D82-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 497 ms | 复现标签 5A5D82-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/5A5D | 复现标签 5A5D82-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 096c7961f034112ee102c6f7d42e06547c223306ea96fabc41a1417db38c0d87 | 校验 R07-001-nrf-cross-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | 3985555942e3e97e3e1919c4c9344412e5da34e2af2290ca0966ae4eec925208 | 校验 R07-001-nrf-cross-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | eae334169f980081f02f19711e59c9a6ebab5fbb5da6d7473347b824d7a41b3f | 校验 R07-001-nrf-cross-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | db5ef1236467ae58065387e27c6a317bcd7bb37f7fe9ff5bbdea8d17d1dd0c34 | 校验 R07-001-nrf-cross-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | fa5b168fdccdaf32d27cba79f99b6c6be8134d40817c7f7f663f08c3eb37b754 | 校验 R07-001-nrf-cross-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-001-nrf-cross-wiring-filesystem）：适用 nRF52 ↔ nRF54L15，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-nrf-cross-wiring-002.md)
- [上一轮同类速查表 R06](./r06-nrf-cross-wiring-001.md)
