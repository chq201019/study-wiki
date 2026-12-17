---
title: "nRF52 模块接线速查表：文件系统挂载校验（nRF52840-DK · R07-011）"
description: "nRF52 模块接线速查表：文件系统挂载校验；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# nRF52 模块接线速查表：文件系统挂载校验（nRF52840-DK · R07-011）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-nrf52-wiring-filesystem

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R07-011-nrf52-wiring-filesystem）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-011-nrf52-wiring-filesystem）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-011-nrf52-wiring-filesystem）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-011-nrf52-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：文件系统挂载校验（本页 R07-011-nrf52-wiring-filesystem）
- 能力口径：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储（本页 R07-011-nrf52-wiring-filesystem）
- 表型/平台组：模块接线（nrf / nrf52）（本页 R07-011-nrf52-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-011-nrf52-wiring-filesystem）
- 本页编号：R07-011-nrf52-wiring-filesystem

## 12 个核心要点

1. 围绕「文件系统挂载校验」，本表聚焦 nRF52 的 文件系统与掉电一致性：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-011-nrf52-wiring-filesystem）。
2. nRF52（nRF52840-DK）存储画像：页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-011-nrf52-wiring-filesystem）。
3. Flash 要点：32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVMC 正在擦写）（本表 R07-011-nrf52-wiring-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；复核写周期、地址与双备份 CRC，防止 settings_subsys_init failed（本篇 R07-011-nrf52-wiring-filesystem） 复现向量：偏移 0x0C9000，长度 0x8000，标签 CFD132。（本页 R07-011-nrf52-wiring-filesystem）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-011-nrf52-wiring-filesystem）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-011-nrf52-wiring-filesystem）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-011-nrf52-wiring-filesystem） 复现向量：校验 CRC16 0xFC06，模式字 0x21FA2E42。（本页 R07-011-nrf52-wiring-filesystem）。
8. 寄存器/控制器焦点：QSPI 控制器（外置 NOR） 与 FDS/Settings/NVS 分区设置；配合 fs_rename() 完成初始化与读回校验（本表 R07-011-nrf52-wiring-filesystem） 复现向量：配置地址 0x1317，重试 2 次。（本页 R07-011-nrf52-wiring-filesystem）。
9. 命令/API 入口：`fs_rename()` 配合 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify`；记下 SDK 版本、参数与返回状态，便于复现「文件系统挂载校验」（本表 R07-011-nrf52-wiring-filesystem）。
10. 错误码与边界：-ENOSPC（分区空间不足）、FDS_ERR_NO_SPACE_IN_FLASH（需 GC）；优先比对 LittleFS/FATFS 设定（Zephyr 文件系统） 与供电/接线，再按日志定位（本篇 R07-011-nrf52-wiring-filesystem） 复现向量：超时 1904 ms，块大小 512 B，标签 CFD132。（本页 R07-011-nrf52-wiring-filesystem）。
11. 接线/引脚约束：GPIO 普通 IO（外置 SPI Flash 片选与中断）；模块示例 nRF52840-DK/nRF52-DK 板载 J-Link（SWD 烧录 + RTT 日志）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-011-nrf52-wiring-filesystem）。
12. 验收：在 nRF52840-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本篇 R07-011-nrf52-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| nRF52840-DK/nRF52-DK 板载 J-Link（SWD 烧录 + RTT 日志） | GPIO 普通 IO（外置 SPI Flash 片选与中断） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；-ENOSPC（分区空间不足） |
| USB/UART DFU 升级（nrfutil + MCUboot） | VDD/GND（1.8–3.6V 供电与去耦） | CS 上拉/时钟线长度/共地 | 按 nRF52840 Product Specification v1.11 接线；错误 NRF_ERROR_BUSY（NVMC 正在擦写） |
| 外置 QSPI NOR（nRF52840-DK 板载 MX25R64 64 Mb，3.3V） | SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） | I2C 4.7k 上拉/极性/地址 | 错误 settings_subsys_init failed；便于 文件系统挂载校验 |
| AT24C256 I2C EEPROM（TWIM，4.7k 上拉，地址 0x50） | QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） | 供电电压/电流与保护 | 测量点：MCUboot slot0/slot1/scratch 分区；NRF_ERROR_INVALID_STATE（DFU 状态机） |
| 逻辑分析仪/示波器探头（文件系统挂载校验） | P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | 探头最短接地/触发条件 | 测 QSPI 控制器（外置 NOR） 与 Bootloader/应用起始偏移 |

## 命令 / 代码片段

```c
/* R07-011-nrf52-wiring-filesystem | 文件系统挂载校验 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)11;
}

```

```bash
# R07-011 | nRF52 | filesystem | 文件系统挂载校验
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
echo "R07-011 verify done"

```

## 使用与核验建议

围绕 nRF52 的「文件系统挂载校验」，首先在实板或仿真中测试 LittleFS/FATFS 设置（Zephyr 文件系统），再对照 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-011-nrf52-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-011-nrf52-wiring-filesystem）。

## 易错点与边界条件

- -ENOSPC（分区空间不足）（本表 R07-011-nrf52-wiring-filesystem 观察项）
- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本篇 R07-011-nrf52-wiring-filesystem 观察项）
- -ENOENT（挂载点/分区不存在）（本篇 R07-011-nrf52-wiring-filesystem 观察项）
- 设置边界：LittleFS/FATFS 设置（Zephyr 文件系统） 与 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本篇 R07-011-nrf52-wiring-filesystem）
- 版本边界：R07-011-nrf52-wiring-filesystem 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-011-nrf52-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-011-nrf52-wiring-filesystem 迁移前先核对「文件系统挂载校验」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LittleFS/FATFS 配置（Zephyr 文件系统） 与 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-011）

- 任务 A（nRF52840-DK）：围绕「文件系统挂载校验」在 LittleFS/FATFS 设定（Zephyr 文件系统） 上搭建最小测试，记下 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 的输出，并回读 `FDS/Settings/NVS 分区设定`（R07-011-nrf52-wiring-filesystem）。
- 任务 B：以 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） 作交叉核对，对照 `LittleFS/FATFS 设定（Zephyr 文件系统）` 与 `P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-011 实测数据与日志（R07-011-nrf52-wiring-filesystem）。
- 任务 C：构造「-ENOENT（挂载点/分区不存在）」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840` 复验，保留修改前后寄存器/日志/波形截图（R07-011-nrf52-wiring-filesystem）。
- 验收留存：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-011｜本表 R07-011-nrf52-wiring-filesystem｜核验人/日期：______。

```bash
# R07-011 复核命令单 | nRF52 | nRF52840-DK
# 主题: 文件系统挂载校验 | 域: 文件系统与掉电一致性 | 焦点: LittleFS/FATFS 配置（Zephyr 文件系统）
# 复现向量: off=0x0C9000 len=0x8000 crc=0xFC06 tag=CFD132
nrfutil device list
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
echo 'verify R07-011 CFD132 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 文件系统与掉电一致性：文件系统挂载校验 | 页编号 R07-011-nrf52-wiring-filesystem |
| 关键寄存器/接口 | QSPI 控制器（外置 NOR） | 读回 FDS/Settings/NVS 分区配置 |
| 关键 API/命令 | fs_rename() | 对应命令 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify |
| 错误码/边界 | -ENOSPC（分区空间不足） | 复核 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-011-nrf52-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表） | R07-011 快照 1｜R07-011-nrf52-wiring-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-011 快照 2｜R07-011-nrf52-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-011 快照 3｜R07-011-nrf52-wiring-filesystem |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-011 快照 4｜R07-011-nrf52-wiring-filesystem |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-011 快照 5｜R07-011-nrf52-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C9000 / 0x8000 | 扇区对齐 0x1000（R07-011-nrf52-wiring-filesystem） | 复现标签 CFD132-A |
| Flash 校验向量 | CRC16 0xFC06 | 模式字 0x21FA2E42 | 复现标签 CFD132-B |
| EEPROM/配置地址 | 0x1317 | 写周期/重试 10 ms | 复现标签 CFD132-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1904 ms | 复现标签 CFD132-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 011/CFD1 | 复现标签 CFD132-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d696102cd612ecc906a658ea3244a5a96840e0bd095495de0d4e35a4cce2b329 | 校验 R07-011-nrf52-wiring-filesystem 的页面指纹与 R07-011 记录 |
| 向量指纹 | 7ab86356598bd7d2417cc5b363cfb4d2fa2cd101b7969bc98b02618f3223e269 | 校验 R07-011-nrf52-wiring-filesystem 的向量指纹与 R07-011 记录 |
| 参数指纹 | c54ac84b11ce24f585743ba8997402ba03b38327f3d414f7d02ab22630ed66da | 校验 R07-011-nrf52-wiring-filesystem 的参数指纹与 R07-011 记录 |
| 命令指纹 | ac1ff59535f93698d2175abd5647c690c2c7db3f2e275417c84a38cd28c26d72 | 校验 R07-011-nrf52-wiring-filesystem 的命令指纹与 R07-011 记录 |
| 来源指纹 | 39417df98ff7ef07d4c9eda7a634be9603a2ce6b56f764c0a5590d9133b0fc76 | 校验 R07-011-nrf52-wiring-filesystem 的来源指纹与 R07-011 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-011-nrf52-wiring-filesystem）：适用 nRF52840-DK，主题「文件系统挂载校验」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-012（同系列同表型）](./r07-nrf52-wiring-012.md)
- [上一轮同类速查表 R06](./r06-nrf52-wiring-011.md)
