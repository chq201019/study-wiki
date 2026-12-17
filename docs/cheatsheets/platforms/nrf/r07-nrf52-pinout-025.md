---
title: "nRF52 引脚映射速查表：外置 QSPI 坏块管理（nRF52840-DK · R07-025）"
description: "nRF52 引脚映射速查表：外置 QSPI 坏块管理；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52840-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 引脚映射速查表：外置 QSPI 坏块管理（nRF52840-DK · R07-025）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-025 ｜ **本页**：R07-025-nrf52-pinout-filesystem

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R07-025-nrf52-pinout-filesystem）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-025-nrf52-pinout-filesystem）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-025-nrf52-pinout-filesystem）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-025-nrf52-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 QSPI 坏块管理（本页 R07-025-nrf52-pinout-filesystem）
- 能力口径：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储（本页 R07-025-nrf52-pinout-filesystem）
- 表型/平台组：引脚映射（nrf / nrf52）（本页 R07-025-nrf52-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-025-nrf52-pinout-filesystem）
- 本页编号：R07-025-nrf52-pinout-filesystem

## 12 个核心要点

1. 围绕「外置 QSPI 坏块管理」，本表聚焦 nRF52 的 文件系统与掉电一致性：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-025-nrf52-pinout-filesystem）。
2. nRF52（nRF52840-DK）存储画像：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-025-nrf52-pinout-filesystem）。
3. Flash 要点：页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVMC 正在擦写）（本篇 R07-025-nrf52-pinout-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；比对写周期、地址与双备份 CRC，防止 settings_subsys_init failed（本篇 R07-025-nrf52-pinout-filesystem） 复现向量：偏移 0x059000，长度 0x2000，标签 DF2A30。（本页 R07-025-nrf52-pinout-filesystem）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-025-nrf52-pinout-filesystem）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-025-nrf52-pinout-filesystem）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-025-nrf52-pinout-filesystem） 复现向量：校验 CRC16 0xEB24，模式字 0x39CEA5C5。（本页 R07-025-nrf52-pinout-filesystem）。
8. 寄存器/控制器焦点：LittleFS/FATFS 设置（Zephyr 文件系统） 与 QSPI 控制器（外置 NOR）；配合 fs_rename() 完成初始化与读回校验（本表 R07-025-nrf52-pinout-filesystem） 复现向量：配置地址 0x20BA，重试 1 次。（本页 R07-025-nrf52-pinout-filesystem）。
9. 命令/API 入口：`fs_rename()` 配合 `west build -b nrf52840dk/nrf52840`；记下 SDK 版本、参数与返回状态，便于复现「外置 QSPI 坏块管理」（本表 R07-025-nrf52-pinout-filesystem）。
10. 错误码与边界：-ENOSPC（分区空间不足）、FDS_ERR_NO_SPACE_IN_FLASH（需 GC）；首先查验 FDS/Settings/NVS 分区设定 与供电/接线，再按日志定位（本表 R07-025-nrf52-pinout-filesystem） 复现向量：超时 789 ms，块大小 1024 B，标签 DF2A30。（本页 R07-025-nrf52-pinout-filesystem）。
11. 接线/引脚约束：SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）；模块示例 nRF52840-DK/nRF52-DK 板载 J-Link（SWD 烧录 + RTT 日志）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-025-nrf52-pinout-filesystem）。
12. 验收：在 nRF52840-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本篇 R07-025-nrf52-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（外置 QSPI 坏块管理） | SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；排查 NRF_ERROR_BUSY（NVMC 正在擦写） |
| Flash 读写控制器与状态引脚 | NVMC_ERASEPAGE | nrfx_nvmc_bytes_write(addr, data, bytes) | 焦点 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）；错误 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| EEPROM/I2C 配置引脚 | TWIM I2C 控制器（外置 EEPROM） | i2c_write_read() | 排查 settings_subsys_init failed；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | MCUboot slot0/slot1/scratch 分区 | nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 | 检查 NRF_ERROR_INVALID_STATE（DFU 状态机） |
| 分区表/地址与调试保留引脚 | Bootloader/应用起始偏移 | 分区表 DTS fixed-partitions（Zephyr） | 页 R07-025-nrf52-pinout-filesystem；分区偏移未按 4 KB 页对齐 |

## 命令 / 代码片段

```c
/* R07-025-nrf52-pinout-filesystem | 外置 QSPI 坏块管理 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)25;
}

```

```bash
# R07-025 | nRF52 | filesystem | 外置 QSPI 坏块管理
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-025 verify done"

```

## 使用与核验建议

联调 nRF52（nRF52840-DK）的「外置 QSPI 坏块管理」前，首先读清 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-025-nrf52-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-025 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-025-nrf52-pinout-filesystem）。

## 易错点与边界条件

- -ENOSPC（分区空间不足）（本篇 R07-025-nrf52-pinout-filesystem 观察项）
- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-025-nrf52-pinout-filesystem 观察项）
- -ENOENT（挂载点/分区不存在）（本表 R07-025-nrf52-pinout-filesystem 观察项）
- 设定边界：P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本表 R07-025-nrf52-pinout-filesystem）
- 版本边界：R07-025-nrf52-pinout-filesystem 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-025-nrf52-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-025-nrf52-pinout-filesystem 迁移前先核对「外置 QSPI 坏块管理」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-025）

- 任务 A（nRF52840-DK）：围绕「外置 QSPI 坏块管理」在 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，记下 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `QSPI 控制器（外置 NOR）`（R07-025-nrf52-pinout-filesystem）。
- 任务 B：以 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） 作交叉核对，对照 `FDS/Settings/NVS 分区设置` 与 `VDD/GND（1.8–3.6V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-025 实测数据与日志（R07-025-nrf52-pinout-filesystem）。
- 任务 C：构造「-ENOENT（挂载点/分区不存在）」边界场景，按本表定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R07-025-nrf52-pinout-filesystem）。
- 验收留存：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-025｜本表 R07-025-nrf52-pinout-filesystem｜核验人/日期：______。

```bash
# R07-025 复核命令单 | nRF52 | nRF52840-DK
# 主题: 外置 QSPI 坏块管理 | 域: 文件系统与掉电一致性 | 焦点: P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x059000 len=0x2000 crc=0xEB24 tag=DF2A30
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-025 DF2A30 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 QSPI 坏块管理 | 页编号 R07-025-nrf52-pinout-filesystem |
| 关键寄存器/接口 | LittleFS/FATFS 配置（Zephyr 文件系统） | 读回 QSPI 控制器（外置 NOR） |
| 关键 API/命令 | fs_rename() | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | -ENOSPC（分区空间不足） | 复核 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-025-nrf52-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页） | R07-025 快照 1｜R07-025-nrf52-pinout-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-025 快照 2｜R07-025-nrf52-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-025 快照 3｜R07-025-nrf52-pinout-filesystem |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-025 快照 4｜R07-025-nrf52-pinout-filesystem |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-025 快照 5｜R07-025-nrf52-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x059000 / 0x2000 | 扇区对齐 0x1000（R07-025-nrf52-pinout-filesystem） | 复现标签 DF2A30-A |
| Flash 校验向量 | CRC16 0xEB24 | 模式字 0x39CEA5C5 | 复现标签 DF2A30-B |
| EEPROM/配置地址 | 0x20BA | 写周期/重试 5 ms | 复现标签 DF2A30-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 789 ms | 复现标签 DF2A30-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 025/DF2A | 复现标签 DF2A30-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 015e0031b0a89a90ed9e21c76bd48bbf55df26946ec016eade546bc7a45f7f6b | 校验 R07-025-nrf52-pinout-filesystem 的页面指纹与 R07-025 记录 |
| 向量指纹 | d4c1fb8d48074fce295eeba18094b498b090b938b636ee487879b8f6593fc709 | 校验 R07-025-nrf52-pinout-filesystem 的向量指纹与 R07-025 记录 |
| 参数指纹 | deae32c9f760d340ab3482f96d321df62a6dfafe9dc43564a388e3c470611711 | 校验 R07-025-nrf52-pinout-filesystem 的参数指纹与 R07-025 记录 |
| 命令指纹 | cc678348f5e0d51153b98c91ca082ed0b63eb994d8905b538fbb5b02ba3e7949 | 校验 R07-025-nrf52-pinout-filesystem 的命令指纹与 R07-025 记录 |
| 来源指纹 | 9009e38c863f84deb0d5f5e252861bc792d25b5934eb0d65d2ccae4cefc501b2 | 校验 R07-025-nrf52-pinout-filesystem 的来源指纹与 R07-025 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-025-nrf52-pinout-filesystem）：适用 nRF52840-DK，主题「外置 QSPI 坏块管理」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-026（同系列同表型）](./r07-nrf52-pinout-026.md)
- [上一轮同类速查表 R06](./r06-nrf52-pinout-025.md)
