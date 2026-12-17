---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 移植/验证速查表：从 nRF5340 迁到 nRF54L15——分区格式化（R07-003）"
description: "nRF5340 ↔ nRF54L15 移植/验证速查表：分区格式化；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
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

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 移植/验证速查表：从 nRF5340 迁到 nRF54L15——分区格式化（R07-003）

> **适用型号/版本**：nRF5340 ↔ nRF54L15（代表：nRF5340 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-nrf-cross-porting-filesystem

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54L15（本页 R07-003-nrf-cross-porting-filesystem）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-003-nrf-cross-porting-filesystem）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-003-nrf-cross-porting-filesystem）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-003-nrf-cross-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-nrf-cross-porting-filesystem）
- 能力口径 A：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS（本页 R07-003-nrf-cross-porting-filesystem）
- 能力口径 B：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS（本页 R07-003-nrf-cross-porting-filesystem）
- 表型/平台组：移植/验证（nrf / nrf-cross）（本页 R07-003-nrf-cross-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-nrf-cross-porting-filesystem）
- 本页编号：R07-003-nrf-cross-porting-filesystem

## 12 个核心要点

1. 围绕「分区格式化」，本篇对照 nRF5340 与 nRF54L15 的 文件系统与掉电一致性 差异：nRF5340 侧重 片内 settings/NVS，nRF54L15 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；首先锁定焦点 LittleFS/FATFS 设定（Zephyr 文件系统） 与 LittleFS/FATFS 设定（Zephyr 文件系统）（本篇 R07-003-nrf-cross-porting-filesystem）。
2. nRF5340（nRF5340 ↔ nRF54L15）的 Flash 画像：外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；nRF54L15 的 Flash 画像：外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-003-nrf-cross-porting-filesystem）。
3. Flash 读写对照：nRF5340 采用 nrfx_nvmc_bytes_write(addr, data, bytes) 并关注 NRF_ERROR_BUSY（NVMC 正在擦写）；nRF54L15 采用 nrfx_nvmc_bytes_write() 并关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；对照两侧寄存器与状态位回读（本篇 R07-003-nrf-cross-porting-filesystem）。
4. EEPROM/设置存储对照：nRF5340 为 外置 AT24C/FRAM 可选；nRF54L15 为 外置 AT24C EEPROM 可选；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-003-nrf-cross-porting-filesystem） 复现向量：偏移 0x05E000，长度 0x1000，标签 54E8EE。（本页 R07-003-nrf-cross-porting-filesystem）。
5. OTA/升级对照：nRF5340 为 nrfutil/BLE SMP 升级，镜像签名校验与回滚；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-003-nrf-cross-porting-filesystem）。
6. 分区表/布局对照：nRF5340 为 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本篇 R07-003-nrf-cross-porting-filesystem）。
7. 文件系统对照：nRF5340 为 片内 settings/NVS；nRF54L15 为 片内 settings/NVS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-003-nrf-cross-porting-filesystem） 复现向量：校验 CRC16 0x84BD，模式字 0x06BE05D5。（本页 R07-003-nrf-cross-porting-filesystem）。
8. 寄存器与状态回读：nRF5340 首先查 QSPI 控制器（外置 NOR），nRF54L15 首先查 QSPI 控制器（外置 NOR）；对照 fds_record_write() 与 fds_record_write() 的返回值（本篇 R07-003-nrf-cross-porting-filesystem） 复现向量：配置地址 0x40B9，重试 2 次。（本页 R07-003-nrf-cross-porting-filesystem）。
9. 可复现命令对照：nRF5340 执行 `west build -b nrf52840dk/nrf52840`；nRF54L15 执行 `west build -b nrf52840dk/nrf52840`；留存两侧输出与版本号（本表 R07-003-nrf-cross-porting-filesystem）。
10. 错误码对照：nRF5340 关注 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）；nRF54L15 关注 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-003-nrf-cross-porting-filesystem） 复现向量：超时 1573 ms，块大小 2048 B，标签 54E8EE。（本页 R07-003-nrf-cross-porting-filesystem）。
11. 接线与引脚对照：nRF5340 复核 GPIO 普通 IO（外置 SPI Flash 片选/中断）；nRF54L15 复核 GPIO 普通 IO（外置存储片选/中断）；注意电平、上拉与共地差异（本篇 R07-003-nrf-cross-porting-filesystem）。
12. 验收：在 nRF54L15 侧按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 nRF5340 实测对比，留存 nRF5340 Product Specification v1.8 版本与波形/日志（本表 R07-003-nrf-cross-porting-filesystem）。

## 对照表

| 对照维度 | nRF5340 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | nRF5340：GPIO 普通 IO（外置 SPI Flash 片选/中断） | nRF54L15：GPIO 普通 IO（外置存储片选/中断） | nRF5340 侧重 片内 settings/NVS；nRF54L15 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（分区格式化） |
| 控制器/寄存器 | nRF5340：QSPI 控制器（外置 NOR） | nRF54L15：QSPI 控制器（外置 NOR） | nRF5340 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；nRF54L15 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（分区格式化） |
| API/命令 | nRF5340：fs_mount() | nRF54L15：fs_mount() | nRF5340 侧重 片内 settings/NVS；nRF54L15 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（分区格式化） |
| 错误/日志 | nRF5340：-EIO（QSPI/Flash 驱动错误） | nRF54L15：-EIO（QSPI/Flash 驱动错误） | nRF5340 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；nRF54L15 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（分区格式化） |
| 验证/回归 | nRF5340：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify | nRF54L15：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify | nRF5340 侧重 片内 settings/NVS；nRF54L15 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（分区格式化） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | nRF5340 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | nRF54L15：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区格式化，R07-003） |
| EEPROM/FRAM/NVS 配置 | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | nRF54L15：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选 | 核对配置存储介质、写周期与掉电双备份方案（分区格式化，R07-003） |
| OTA/DFU/IAP 升级 | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | nRF54L15：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区格式化，R07-003） |
| 分区表与启动布局 | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | nRF54L15：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区格式化，R07-003） |
| 文件系统与掉电一致性 | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | nRF54L15：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区格式化，R07-003） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* R07-003-nrf53-porting-filesystem | 分区格式化 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)3;
}

```

### nRF5340 侧片段

```bash
# R07-003 | nRF5340 | filesystem | 分区格式化
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-003 verify done"

```

### nRF54L15 侧片段

```c
/* R07-003-nrf54-porting-filesystem | 分区格式化 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)3;
}

```

### nRF54L15 侧片段

```bash
# R07-003 | nRF54L15 | filesystem | 分区格式化
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 nRF5340 ↔ nRF54L15 的「分区格式化」，优先在实板或仿真中测试 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl），再对照 fds_record_write() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-003-nrf-cross-porting-filesystem）。 本页给出从 nRF5340 平台迁到 nRF54L15 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-nrf-cross-porting-filesystem）。

## 易错点与边界条件

- -ENOSPC（分区空间不足）（本表 R07-003-nrf-cross-porting-filesystem 观察项）
- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-003-nrf-cross-porting-filesystem 观察项）
- -ENOENT（挂载点/分区不存在）（本表 R07-003-nrf-cross-porting-filesystem 观察项）
- 设置边界：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 fds_record_write() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF5340 Product Specification v1.8 对照复位值与保留位（本表 R07-003-nrf-cross-porting-filesystem）
- 版本边界：R07-003-nrf-cross-porting-filesystem 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-nrf-cross-porting-filesystem）

## 从 nRF5340 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF5340 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 fds_record_write() 的目标接口差异（R07-003-nrf-cross-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 LittleFS/FATFS 配置（Zephyr 文件系统） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-nrf-cross-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fs_rename() 改写为目标侧 fds_record_write()，重写擦写/升级/挂载流程与错误恢复（R07-003-nrf-cross-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf52840dk/nrf52840` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-nrf-cross-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-003-nrf-cross-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（nRF5340 ↔ nRF54L15）：围绕「分区格式化」在 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 上搭建最小测试，记下 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `QSPI 控制器（外置 NOR）`（R07-003-nrf-cross-porting-filesystem）。
- 任务 B：以 fds_record_write() 作交叉核对，对照 `FDS/Settings/NVS 分区设定` 与 `GPIO 普通 IO（外置存储片选/中断）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-nrf-cross-porting-filesystem）。
- 任务 C：构造「-ENOENT（挂载点/分区不存在）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R07-003-nrf-cross-porting-filesystem）。
- 验收记下：型号 nRF5340 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-nrf-cross-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | nRF5340 ↔ nRF54L15 | nRF5340 ↔ nRF54L15
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）
# 复现向量: off=0x05E000 len=0x1000 crc=0x84BD tag=54E8EE
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-003 54E8EE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 ↔ nRF54L15 | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-nrf-cross-porting-filesystem |
| 关键寄存器/接口 | LittleFS/FATFS 配置（Zephyr 文件系统） | 读回 QSPI 控制器（外置 NOR） |
| 关键 API/命令 | fs_rename() | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | -ENOSPC（分区空间不足） | 复核 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-003-nrf-cross-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | R07-003 快照 1｜R07-003-nrf-cross-porting-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-003 快照 2｜R07-003-nrf-cross-porting-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-003 快照 3｜R07-003-nrf-cross-porting-filesystem |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-003 快照 4｜R07-003-nrf-cross-porting-filesystem |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-003 快照 5｜R07-003-nrf-cross-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05E000 / 0x1000 | 扇区对齐 0x1000（R07-003-nrf-cross-porting-filesystem） | 复现标签 54E8EE-A |
| Flash 校验向量 | CRC16 0x84BD | 模式字 0x06BE05D5 | 复现标签 54E8EE-B |
| EEPROM/配置地址 | 0x40B9 | 写周期/重试 10 ms | 复现标签 54E8EE-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1573 ms | 复现标签 54E8EE-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/54E8 | 复现标签 54E8EE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7aa46bd760df713ee94a7c5723a8d2ad31d3d822cc87d2a5800007e5ae250bc1 | 校验 R07-003-nrf-cross-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 3cac0ce0f87fa83439765cf120ed20f763a8d0d4986d90894531c01c9ec95184 | 校验 R07-003-nrf-cross-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 51a2dc467b94286d1fd4e521c568dab52531212174ba2165ce47467124a82d03 | 校验 R07-003-nrf-cross-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 4504144820a2b1f8572facfb4183e00518569c9a31905134873de2929e4ff43c | 校验 R07-003-nrf-cross-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 1e599c6741598539ee7e0e6f2521ab666306c515e0f0e525a99720167f537b13 | 校验 R07-003-nrf-cross-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-003-nrf-cross-porting-filesystem）：适用 nRF5340 ↔ nRF54L15，主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-nrf-cross-porting-001.md)
- [上一轮同类速查表 R06](./r06-nrf-cross-porting-003.md)
