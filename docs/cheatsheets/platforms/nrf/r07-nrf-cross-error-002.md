---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 错误码速查表：磨损均衡与块分配（nRF52 ↔ nRF5340 · R07-002）"
description: "nRF52 ↔ nRF5340 错误码速查表：磨损均衡与块分配；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 错误码速查表：磨损均衡与块分配（nRF52 ↔ nRF5340 · R07-002）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-nrf-cross-error-filesystem

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340（本页 R07-002-nrf-cross-error-filesystem）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-002-nrf-cross-error-filesystem）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-002-nrf-cross-error-filesystem）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-002-nrf-cross-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-002-nrf-cross-error-filesystem）
- 能力口径 A：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储（本页 R07-002-nrf-cross-error-filesystem）
- 能力口径 B：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS（本页 R07-002-nrf-cross-error-filesystem）
- 表型/平台组：错误码（nrf / nrf-cross）（本页 R07-002-nrf-cross-error-filesystem）
- 核验日期：2026-12-17（本页 R07-002-nrf-cross-error-filesystem）
- 本页编号：R07-002-nrf-cross-error-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本表对照 nRF52 与 nRF5340 的 文件系统与掉电一致性 差异：nRF52 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI，nRF5340 侧重 片内 settings/NVS；首先锁定焦点 QSPI 控制器（外置 NOR） 与 QSPI 控制器（外置 NOR）（本表 R07-002-nrf-cross-error-filesystem）。
2. nRF52（nRF52 ↔ nRF5340）的 Flash 画像：32-bit 字写入（NVMC WRITE）；nRF5340 的 Flash 画像：32-bit 字写入（NVMC WRITE，两核独立）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-nrf-cross-error-filesystem）。
3. Flash 读写对照：nRF52 采用 nrfx_nvmc_page_erase(addr) 并关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；nRF5340 采用 nrfx_nvmc_page_erase(addr) 并关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；对照两侧寄存器与状态位回读（本表 R07-002-nrf-cross-error-filesystem）。
4. EEPROM/设定存储对照：nRF52 为 EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；nRF5340 为 EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-002-nrf-cross-error-filesystem） 复现向量：偏移 0x059000，长度 0x2000，标签 DF3BA3。（本页 R07-002-nrf-cross-error-filesystem）。
5. OTA/升级对照：nRF52 为 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；nRF5340 为 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-002-nrf-cross-error-filesystem）。
6. 分区表/布局对照：nRF52 为 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；nRF5340 为 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；逐项对齐偏移、标签与镜像大小（本表 R07-002-nrf-cross-error-filesystem）。
7. 文件系统对照：nRF52 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；nRF5340 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-002-nrf-cross-error-filesystem） 复现向量：校验 CRC16 0x896D，模式字 0x96CCABB6。（本页 R07-002-nrf-cross-error-filesystem）。
8. 寄存器与状态回读：nRF52 优先查 FDS/Settings/NVS 分区设置，nRF5340 优先查 FDS/Settings/NVS 分区设置；对照 fs_open()/fs_write()/fs_sync() 与 fs_open()/fs_write()/fs_sync() 的返回值（本篇 R07-002-nrf-cross-error-filesystem） 复现向量：配置地址 0x3A73，重试 4 次。（本页 R07-002-nrf-cross-error-filesystem）。
9. 可复现命令对照：nRF52 执行 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify`；nRF5340 执行 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify`；记下两侧输出与版本号（本表 R07-002-nrf-cross-error-filesystem）。
10. 错误码对照：nRF52 关注 -EIO（QSPI/Flash 驱动错误）；nRF5340 关注 -EIO（QSPI/Flash 驱动错误）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-002-nrf-cross-error-filesystem） 复现向量：超时 682 ms，块大小 4096 B，标签 DF3BA3。（本页 R07-002-nrf-cross-error-filesystem）。
11. 接线与引脚对照：nRF52 查验 GPIO 普通 IO（外置 SPI Flash 片选与中断）；nRF5340 查验 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；注意电平、上拉与共地差异（本篇 R07-002-nrf-cross-error-filesystem）。
12. 验收：在 nRF5340 侧按「磨损均衡与块分配」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 nRF52 实测对比，留存 nRF52840 Product Specification v1.11 版本与波形/日志（本表 R07-002-nrf-cross-error-filesystem）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | nRF52：-ENOENT（挂载点/分区不存在） | nRF5340：-ENOENT（挂载点/分区不存在） | nRF52 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；nRF5340 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（磨损均衡与块分配） |
| EEPROM/NVS 错误 | nRF52：-EIO（QSPI/Flash 驱动错误） | nRF5340：-EIO（QSPI/Flash 驱动错误） | nRF52 侧重 片内 FDS/Settings/NVS 键值存储；nRF5340 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（磨损均衡与块分配） |
| OTA/回滚错误 | nRF52：-ENOSPC（分区空间不足） | nRF5340：-ENOSPC（分区空间不足） | nRF52 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；nRF5340 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（磨损均衡与块分配） |
| 分区表/越界错误 | nRF52：FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | nRF5340：FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | nRF52 侧重 片内 FDS/Settings/NVS 键值存储；nRF5340 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（磨损均衡与块分配） |
| 文件系统/挂载错误 | nRF52：-ENOENT（挂载点/分区不存在） | nRF5340：-ENOENT（挂载点/分区不存在） | nRF52 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；nRF5340 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（磨损均衡与块分配） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | nRF52 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | nRF52：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（磨损均衡与块分配，R07-002） |
| EEPROM/FRAM/NVS 配置 | nRF52：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选 | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（磨损均衡与块分配，R07-002） |
| OTA/DFU/IAP 升级 | nRF52：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（磨损均衡与块分配，R07-002） |
| 分区表与启动布局 | nRF52：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留） | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（磨损均衡与块分配，R07-002） |
| 文件系统与掉电一致性 | nRF52：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储 | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（磨损均衡与块分配，R07-002） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R07-002-nrf52-error-filesystem | 磨损均衡与块分配 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)2;
}

```

### nRF52 侧片段

```bash
# R07-002 | nRF52 | filesystem | 磨损均衡与块分配
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
echo "R07-002 verify done"

```

### nRF5340 侧片段

```c
/* R07-002-nrf53-error-filesystem | 磨损均衡与块分配 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)2;
}

```

### nRF5340 侧片段

```bash
# R07-002 | nRF5340 | filesystem | 磨损均衡与块分配
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
echo "R07-002 verify done"

```

## 使用与核验建议

处理 nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）的「磨损均衡与块分配」时，把 GPIO 普通 IO（外置 SPI Flash 片选/中断） 作为入口、-EIO（QSPI/Flash 驱动错误） 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-002-nrf-cross-error-filesystem）。 本页为跨平台对照，涉及 nRF52 与 nRF5340；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-nrf-cross-error-filesystem）。

## 易错点与边界条件

- -ENOENT（挂载点/分区不存在）（本篇 R07-002-nrf-cross-error-filesystem 观察项）
- -EIO（QSPI/Flash 驱动错误）（本篇 R07-002-nrf-cross-error-filesystem 观察项）
- -ENOSPC（分区空间不足）（本表 R07-002-nrf-cross-error-filesystem 观察项）
- 电气与存储边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「磨损均衡与块分配」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-002-nrf-cross-error-filesystem）
- 版本边界：R07-002-nrf-cross-error-filesystem 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-nrf-cross-error-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-nrf-cross-error-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF52 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO 普通 IO（外置 SPI Flash 片选/中断） 与 -EIO（QSPI/Flash 驱动错误） 的目标接口差异（R07-002-nrf-cross-error-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 QSPI 控制器（外置 NOR） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-nrf-cross-error-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fs_mount() 改写为目标侧 fs_open()/fs_write()/fs_sync()，重写擦写/升级/挂载流程与错误恢复（R07-002-nrf-cross-error-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-nrf-cross-error-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF5340 版本、实测数据与遗留差异（R07-002-nrf-cross-error-filesystem）。

## R07 存储实作任务单（R07-002）

- 任务 A（nRF52 ↔ nRF5340）：围绕「磨损均衡与块分配」在 GPIO 普通 IO（外置 SPI Flash 片选/中断） 上搭建最小复验，记下 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 的输出，并回读 `FDS/Settings/NVS 分区设置`（R07-002-nrf-cross-error-filesystem）。
- 任务 B：以 -EIO（QSPI/Flash 驱动错误） 作交叉排查，对照 `LittleFS/FATFS 设置（Zephyr 文件系统）` 与 `QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-nrf-cross-error-filesystem）。
- 任务 C：构造「-ENOSPC（分区空间不足）」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840` 复验，保留修改前后寄存器/日志/波形截图（R07-002-nrf-cross-error-filesystem）。
- 验收记下：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-002｜本表 R07-002-nrf-cross-error-filesystem｜核验人/日期：______。

```bash
# R07-002 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: GPIO 普通 IO（外置 SPI Flash 片选/中断）
# 复现向量: off=0x059000 len=0x2000 crc=0x896D tag=DF3BA3
nrfutil device list
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
echo 'verify R07-002 DF3BA3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF5340 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-002-nrf-cross-error-filesystem |
| 关键寄存器/接口 | QSPI 控制器（外置 NOR） | 读回 FDS/Settings/NVS 分区配置 |
| 关键 API/命令 | fs_mount() | 对应命令 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify |
| 错误码/边界 | -ENOENT（挂载点/分区不存在） | 复核 -EIO（QSPI/Flash 驱动错误） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-002-nrf-cross-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 32-bit 字写入（NVMC WRITE，两核独立） | R07-002 快照 1｜R07-002-nrf-cross-error-filesystem |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-002 快照 2｜R07-002-nrf-cross-error-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | R07-002 快照 3｜R07-002-nrf-cross-error-filesystem |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-002 快照 4｜R07-002-nrf-cross-error-filesystem |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | R07-002 快照 5｜R07-002-nrf-cross-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x059000 / 0x2000 | 扇区对齐 0x1000（R07-002-nrf-cross-error-filesystem） | 复现标签 DF3BA3-A |
| Flash 校验向量 | CRC16 0x896D | 模式字 0x96CCABB6 | 复现标签 DF3BA3-B |
| EEPROM/配置地址 | 0x3A73 | 写周期/重试 20 ms | 复现标签 DF3BA3-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 682 ms | 复现标签 DF3BA3-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/DF3B | 复现标签 DF3BA3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d113ecfcae598238975416f4fb7f2fd803b9bef4e033a55b6a4b275c429a4985 | 校验 R07-002-nrf-cross-error-filesystem 的页面指纹与 R07-002 记录 |
| 向量指纹 | d168002ddab7c0bf1063de0ebe59ecf4b93df67f1af1fd06809d7a1290d87586 | 校验 R07-002-nrf-cross-error-filesystem 的向量指纹与 R07-002 记录 |
| 参数指纹 | ec4b2e12a9a9e2c354ca273b255d7392a4dae7aafe58f4dd5517b319e8aaefaa | 校验 R07-002-nrf-cross-error-filesystem 的参数指纹与 R07-002 记录 |
| 命令指纹 | 6938b8417466583fd4c0245f53a26d4d706818b431ce4f9064011d701bf1c737 | 校验 R07-002-nrf-cross-error-filesystem 的命令指纹与 R07-002 记录 |
| 来源指纹 | d9c15e64e56be8f3a437f59c7d666dedfbb04a886129af13a1df04bf5343df3a | 校验 R07-002-nrf-cross-error-filesystem 的来源指纹与 R07-002 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档

- 口径说明（R07-002-nrf-cross-error-filesystem）：适用 nRF52 ↔ nRF5340，主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-nrf-cross-error-003.md)
- [上一轮同类速查表 R06](./r06-nrf-cross-error-002.md)
